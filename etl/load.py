"""
Load module - handles data loading to database
"""
from sqlalchemy import text
from datetime import datetime
from typing import List, Dict, Any
from database.db_manager import db_manager

class DataLoader:
    """Loads transformed data into the database"""
    
    @staticmethod
    def load_records(records: List[Dict[str, Any]]) -> int:
        """Load records into the database"""
        if not records:
            return 0
        
        insert_query = """
        INSERT INTO streaming_records (record_id, data_type, value, metadata, timestamp)
        VALUES (:record_id, :data_type, :value, :metadata, :timestamp)
        """
        
        with db_manager.get_session() as session:
            for record in records:
                session.execute(text(insert_query), {
                    'record_id': record['record_id'],
                    'data_type': record['data_type'],
                    'value': record['value'],
                    'metadata': record['metadata'],
                    'timestamp': record['timestamp']
                })
            session.commit()
        
        return len(records)
    
    @staticmethod
    def update_statistics(stats: Dict[str, Any], date: str = None) -> None:
        """Update aggregated statistics table"""
        if not stats:
            return
        
        if date is None:
            date = datetime.now().date().isoformat()
        
        for data_type, stat_data in stats.items():
            upsert_query = """
            INSERT INTO data_statistics (date, data_type, total_records, avg_value, min_value, max_value)
            VALUES (:date, :data_type, :total_records, :avg_value, :min_value, :max_value)
            ON CONFLICT(date, data_type) DO UPDATE SET
                total_records = total_records + :total_records,
                avg_value = (avg_value * (total_records - :total_records) + :avg_value * :total_records) / total_records,
                min_value = MIN(min_value, :min_value),
                max_value = MAX(max_value, :max_value),
                last_updated = CURRENT_TIMESTAMP
            """
            
            # SQLite doesn't support ON CONFLICT the same way, so use a different approach
            with db_manager.get_session() as session:
                # Check if record exists and get current values
                check_query = """
                SELECT id, total_records, avg_value, min_value, max_value 
                FROM data_statistics 
                WHERE date = :date AND data_type = :data_type
                """
                result = session.execute(text(check_query), {'date': date, 'data_type': data_type}).fetchone()
                
                if result:
                    # Update existing - calculate new values
                    existing_count = result[1]
                    existing_avg = result[2] or 0
                    existing_min = result[3] or float('inf')
                    existing_max = result[4] or float('-inf')
                    
                    new_count = existing_count + stat_data['count']
                    # Weighted average calculation
                    new_avg = ((existing_avg * existing_count) + (stat_data['avg'] * stat_data['count'])) / new_count
                    new_min = min(existing_min, stat_data['min'])
                    new_max = max(existing_max, stat_data['max'])
                    
                    update_query = """
                    UPDATE data_statistics 
                    SET total_records = :total_records,
                        avg_value = :avg_value,
                        min_value = :min_value,
                        max_value = :max_value,
                        last_updated = CURRENT_TIMESTAMP
                    WHERE date = :date AND data_type = :data_type
                    """
                    session.execute(text(update_query), {
                        'date': date,
                        'data_type': data_type,
                        'total_records': new_count,
                        'avg_value': new_avg,
                        'min_value': new_min,
                        'max_value': new_max
                    })
                else:
                    # Insert new
                    insert_query = """
                    INSERT INTO data_statistics (date, data_type, total_records, avg_value, min_value, max_value)
                    VALUES (:date, :data_type, :total_records, :avg_value, :min_value, :max_value)
                    """
                    session.execute(text(insert_query), {
                        'date': date,
                        'data_type': data_type,
                        'total_records': stat_data['count'],
                        'avg_value': stat_data['avg'],
                        'min_value': stat_data['min'],
                        'max_value': stat_data['max']
                    })
                session.commit()
    
    @staticmethod
    def update_pipeline_status(status: str, records_processed: int, error_message: str = None) -> None:
        """Update pipeline status"""
        insert_query = """
        INSERT INTO pipeline_status (status, records_processed, error_message)
        VALUES (:status, :records_processed, :error_message)
        """
        
        with db_manager.get_session() as session:
            session.execute(text(insert_query), {
                'status': status,
                'records_processed': records_processed,
                'error_message': error_message
            })
            session.commit()

