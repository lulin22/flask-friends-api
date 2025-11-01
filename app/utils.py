import logging
import os
from config import Config

def setup_logging():
    """Configure logging with file and console handlers"""
    # Create logs directory if it doesn't exist
    os.makedirs(os.path.dirname(Config.LOG_FILE_PATH), exist_ok=True)
    
    # Configure logging format
    log_format = '%(asctime)s - %(levelname)s - %(name)s - %(message)s'
    
    # File handler
    file_handler = logging.FileHandler(Config.LOG_FILE_PATH)
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(logging.Formatter(log_format))
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(logging.Formatter(log_format))
    
    # Root logger
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger