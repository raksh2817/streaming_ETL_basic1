"""
Extract module - handles data extraction from streaming sources
"""
import time
import random
import json
from datetime import datetime
from typing import Generator, Dict, Any
from etl.api_sources import RealTimeAPIExtractor

class StreamingDataExtractor:
    """Extracts streaming data from real-time APIs or simulates data"""
    
    def __init__(self, interval: float = 1.0, use_real_apis: bool = True):
        self.interval = interval
        self.running = False
        self.use_real_apis = use_real_apis
        self.api_extractor = RealTimeAPIExtractor(use_apis=use_real_apis) if use_real_apis else None
    
    def generate_sample_data(self) -> Dict[str, Any]:
        """Generate a sample data record"""
        data_types = ['temperature', 'humidity', 'pressure', 'sales', 'traffic']
        data_type = random.choice(data_types)
        
        # Generate realistic values based on data type
        if data_type == 'temperature':
            value = round(random.uniform(15.0, 35.0), 2)
        elif data_type == 'humidity':
            value = round(random.uniform(30.0, 90.0), 2)
        elif data_type == 'pressure':
            value = round(random.uniform(980.0, 1020.0), 2)
        elif data_type == 'sales':
            value = round(random.uniform(100.0, 5000.0), 2)
        else:  # traffic
            value = round(random.uniform(10.0, 1000.0), 2)
        
        return {
            'record_id': f"{data_type}_{int(time.time() * 1000)}",
            'timestamp': datetime.now().isoformat(),
            'data_type': data_type,
            'value': value,
            'metadata': json.dumps({
                'source': 'simulated_stream',
                'quality': random.choice(['good', 'excellent', 'fair'])
            })
        }
    
    def stream_data(self) -> Generator[Dict[str, Any], None, None]:
        """Stream data continuously"""
        self.running = True
        while self.running:
            yield self.generate_sample_data()
            time.sleep(self.interval)
    
    def stop(self):
        """Stop the streaming"""
        self.running = False
    
    def get_batch(self, batch_size: int = 100) -> list:
        """Get a batch of records from real APIs or simulated data"""
        if self.use_real_apis and self.api_extractor:
            # Try to get real-time API data
            try:
                api_records = self.api_extractor.get_real_time_batch(min(batch_size, 10))
                # Fill remaining with simulated data if needed
                remaining = batch_size - len(api_records)
                if remaining > 0:
                    api_records.extend([self.generate_sample_data() for _ in range(remaining)])
                return api_records
            except Exception as e:
                # Fallback to simulated data on error
                return [self.generate_sample_data() for _ in range(batch_size)]
        else:
            # Use simulated data
            return [self.generate_sample_data() for _ in range(batch_size)]

