"""
Transform module - handles data transformation
"""
from typing import Dict, Any, List
from datetime import datetime

class DataTransformer:
    """Transforms raw extracted data"""
    
    @staticmethod
    def clean_record(record: Dict[str, Any]) -> Dict[str, Any]:
        """Clean and validate a single record"""
        # Ensure required fields exist
        cleaned = {
            'record_id': record.get('record_id', ''),
            'data_type': record.get('data_type', 'unknown'),
            'value': float(record.get('value', 0)),
            'metadata': record.get('metadata', '{}'),
            'timestamp': record.get('timestamp', datetime.now().isoformat())
        }
        
        # Validate value is within reasonable range
        if cleaned['value'] < 0:
            cleaned['value'] = 0
        
        return cleaned
    
    @staticmethod
    def transform_batch(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Transform a batch of records"""
        return [DataTransformer.clean_record(record) for record in records]
    
    @staticmethod
    def calculate_statistics(records: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Calculate statistics for a batch of records"""
        if not records:
            return {}
        
        # Group by data type
        by_type = {}
        for record in records:
            data_type = record['data_type']
            if data_type not in by_type:
                by_type[data_type] = []
            by_type[data_type].append(record['value'])
        
        # Calculate stats per type
        stats = {}
        for data_type, values in by_type.items():
            stats[data_type] = {
                'count': len(values),
                'avg': sum(values) / len(values),
                'min': min(values),
                'max': max(values)
            }
        
        return stats

