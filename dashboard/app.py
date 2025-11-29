"""
Flask Dashboard Application
"""
from flask import Flask, render_template, jsonify
from flask_cors import CORS
from sqlalchemy import text
from database.db_manager import db_manager
import config

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/data/recent')
def get_recent_data():
    """Get recent streaming records"""
    query = """
    SELECT id, timestamp, record_id, data_type, value, metadata
    FROM streaming_records
    ORDER BY timestamp DESC
    LIMIT 100
    """
    
    with db_manager.get_session() as session:
        result = session.execute(text(query))
        rows = result.fetchall()
        
        data = []
        for row in rows:
            data.append({
                'id': row[0],
                'timestamp': row[1],
                'record_id': row[2],
                'data_type': row[3],
                'value': row[4],
                'metadata': row[5]
            })
    
    return jsonify(data)

@app.route('/api/data/statistics')
def get_statistics():
    """Get aggregated statistics"""
    query = """
    SELECT date, data_type, total_records, avg_value, min_value, max_value, last_updated
    FROM data_statistics
    ORDER BY date DESC, data_type
    LIMIT 50
    """
    
    with db_manager.get_session() as session:
        result = session.execute(text(query))
        rows = result.fetchall()
        
        data = []
        for row in rows:
            data.append({
                'date': row[0],
                'data_type': row[1],
                'total_records': row[2],
                'avg_value': round(row[3], 2) if row[3] else 0,
                'min_value': round(row[4], 2) if row[4] else 0,
                'max_value': round(row[5], 2) if row[5] else 0,
                'last_updated': row[6]
            })
    
    return jsonify(data)

@app.route('/api/data/by-type')
def get_data_by_type():
    """Get data grouped by type for the last hour"""
    query = """
    SELECT data_type, 
           COUNT(*) as count,
           AVG(value) as avg_value,
           MIN(value) as min_value,
           MAX(value) as max_value
    FROM streaming_records
    WHERE timestamp >= datetime('now', '-1 hour')
    GROUP BY data_type
    """
    
    with db_manager.get_session() as session:
        result = session.execute(text(query))
        rows = result.fetchall()
        
        data = []
        for row in rows:
            data.append({
                'data_type': row[0],
                'count': row[1],
                'avg_value': round(row[2], 2) if row[2] else 0,
                'min_value': round(row[3], 2) if row[3] else 0,
                'max_value': round(row[4], 2) if row[4] else 0
            })
    
    return jsonify(data)

@app.route('/api/pipeline/status')
def get_pipeline_status():
    """Get current pipeline status"""
    query = """
    SELECT status, records_processed, last_run, error_message
    FROM pipeline_status
    ORDER BY last_run DESC
    LIMIT 1
    """
    
    with db_manager.get_session() as session:
        result = session.execute(text(query))
        row = result.fetchone()
        
        if row:
            return jsonify({
                'status': row[0],
                'records_processed': row[1],
                'last_run': row[2],
                'error_message': row[3]
            })
        else:
            return jsonify({
                'status': 'unknown',
                'records_processed': 0,
                'last_run': None,
                'error_message': None
            })

@app.route('/api/data/timeseries')
def get_timeseries_data():
    """Get time series data for charts"""
    query = """
    SELECT timestamp, data_type, value
    FROM streaming_records
    WHERE timestamp >= datetime('now', '-24 hours')
    ORDER BY timestamp ASC
    """
    
    with db_manager.get_session() as session:
        result = session.execute(text(query))
        rows = result.fetchall()
        
        # Group by data type
        data_by_type = {}
        for row in rows:
            data_type = row[1]
            if data_type not in data_by_type:
                data_by_type[data_type] = {
                    'timestamps': [],
                    'values': []
                }
            data_by_type[data_type]['timestamps'].append(row[0])
            data_by_type[data_type]['values'].append(row[2])
    
    return jsonify(data_by_type)

@app.route('/api/data/sources')
def get_data_sources():
    """Get data source statistics"""
    import json as json_lib
    
    query = """
    SELECT metadata, COUNT(*) as count, data_type
    FROM streaming_records
    WHERE timestamp >= datetime('now', '-24 hours')
    GROUP BY metadata, data_type
    ORDER BY count DESC
    """
    
    with db_manager.get_session() as session:
        result = session.execute(text(query))
        rows = result.fetchall()
        
        sources = {}
        for row in rows:
            try:
                metadata = json_lib.loads(row[0]) if row[0] else {}
                source = metadata.get('source', 'unknown')
            except:
                source = 'unknown'
            
            if source not in sources:
                sources[source] = {
                    'count': 0,
                    'types': []
                }
            sources[source]['count'] += row[1]
            sources[source]['types'].append({
                'type': row[2],
                'count': row[1]
            })
    
    return jsonify(sources)

if __name__ == '__main__':
    app.run(host=config.FLASK_HOST, port=config.FLASK_PORT, debug=config.FLASK_DEBUG)

