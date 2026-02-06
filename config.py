import os

class Config:
    """Flask application configuration"""
    
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = True
    
    # Base directory
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    
    # Upload settings
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp'}
    
    # Output paths
    CHARTS_OUTPUT_PATH = os.path.join(BASE_DIR, 'outputs', 'charts')
    REPORTS_OUTPUT_PATH = os.path.join(BASE_DIR, 'outputs', 'reports')
    STEGO_OUTPUT_PATH = os.path.join(BASE_DIR, 'outputs', 'steganography')
    
    # Temporary file cleanup (in seconds)
    TEMP_FILE_LIFETIME = 3600  # 1 hour
