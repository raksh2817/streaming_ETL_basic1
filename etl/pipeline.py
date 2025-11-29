"""
Main ETL Pipeline - orchestrates extract, transform, and load operations
"""
import time
import logging
from typing import Optional
from etl.extract import StreamingDataExtractor
from etl.transform import DataTransformer
from etl.load import DataLoader
import config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class ETLPipeline:
    """Main ETL Pipeline class"""
    
    def __init__(self):
        self.extractor = StreamingDataExtractor(
            interval=config.STREAMING_INTERVAL,
            use_real_apis=config.USE_REAL_APIS
        )
        self.transformer = DataTransformer()
        self.loader = DataLoader()
        self.running = False
    
    def process_batch(self, batch_size: int = None) -> int:
        """Process a single batch of data"""
        batch_size = batch_size or config.BATCH_SIZE
        
        try:
            # Extract
            logger.info(f"Extracting batch of {batch_size} records...")
            raw_data = self.extractor.get_batch(batch_size)
            
            # Transform
            logger.info("Transforming data...")
            transformed_data = self.transformer.transform_batch(raw_data)
            stats = self.transformer.calculate_statistics(transformed_data)
            
            # Load
            logger.info("Loading data to database...")
            records_loaded = self.loader.load_records(transformed_data)
            self.loader.update_statistics(stats)
            self.loader.update_pipeline_status('success', records_loaded)
            
            logger.info(f"Successfully processed {records_loaded} records")
            return records_loaded
            
        except Exception as e:
            logger.error(f"Error processing batch: {str(e)}")
            self.loader.update_pipeline_status('error', 0, str(e))
            raise
    
    def run_continuous(self, batch_size: int = None, max_iterations: Optional[int] = None):
        """Run the pipeline continuously"""
        self.running = True
        iteration = 0
        
        logger.info("Starting continuous ETL pipeline...")
        
        try:
            while self.running:
                if max_iterations and iteration >= max_iterations:
                    break
                
                self.process_batch(batch_size)
                iteration += 1
                
                if self.running:
                    time.sleep(config.STREAMING_INTERVAL)
                    
        except KeyboardInterrupt:
            logger.info("Pipeline stopped by user")
        finally:
            self.running = False
            logger.info("ETL pipeline stopped")
    
    def stop(self):
        """Stop the pipeline"""
        self.running = False
        self.extractor.stop()

if __name__ == "__main__":
    # Run the pipeline
    pipeline = ETLPipeline()
    try:
        # Run for 10 iterations as a demo
        pipeline.run_continuous(batch_size=50, max_iterations=10)
    except KeyboardInterrupt:
        pipeline.stop()

