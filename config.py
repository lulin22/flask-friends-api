import os

class Config:
    """Application configuration"""
    CSV_FILE_PATH = os.path.join(os.path.dirname(__file__), 'data', 'friends_data.csv')
    LOG_FILE_PATH = os.path.join(os.path.dirname(__file__), 'logs', 'app.log')
    DEFAULT_PER_PAGE = 10
    MAX_PER_PAGE = 100