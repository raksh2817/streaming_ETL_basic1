#!/usr/bin/env python3
"""
Main script to run the ETL pipeline
"""
import argparse
import logging
from etl.pipeline import ETLPipeline

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    parser = argparse.ArgumentParser(description='Run ETL Pipeline')
    parser.add_argument('--batch-size', type=int, default=100, help='Batch size for processing')
    parser.add_argument('--iterations', type=int, default=None, help='Number of iterations (None for infinite)')
    parser.add_argument('--single-batch', action='store_true', help='Process a single batch and exit')
    
    args = parser.parse_args()
    
    pipeline = ETLPipeline()
    
    try:
        if args.single_batch:
            logger.info("Processing single batch...")
            pipeline.process_batch(args.batch_size)
            logger.info("Batch processing complete!")
        else:
            logger.info(f"Starting continuous pipeline (batch_size={args.batch_size}, iterations={args.iterations})...")
            pipeline.run_continuous(batch_size=args.batch_size, max_iterations=args.iterations)
    except KeyboardInterrupt:
        logger.info("Pipeline interrupted by user")
        pipeline.stop()
    except Exception as e:
        logger.error(f"Pipeline error: {str(e)}")
        raise

if __name__ == "__main__":
    main()

