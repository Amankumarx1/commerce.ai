import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base Configuration for Accounts.AI"""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'super-secret-accounting-key-2026')
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    DATABASE_URI = os.environ.get('DATABASE_URI', os.path.join(BASE_DIR, 'database.db'))
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = False
    TESTING = False
    
    # AI Engine Configuration
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '')
    AI_FALLBACK_MODE = True
    
    # ERP Ecosystem Settings
    DEFAULT_CURRENCY = '₹'
    FINANCIAL_YEAR_START = '04-01'
    MULTI_COMPANY_ENABLED = True

class DevelopmentConfig(Config):
    """Development Configuration"""
    DEBUG = True
    ENV = 'development'

class ProductionConfig(Config):
    """Production Configuration"""
    DEBUG = False
    ENV = 'production'
    # In production, use Redis & PostgreSQL
    REDIS_URL = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')

class TestingConfig(Config):
    """Testing Configuration"""
    TESTING = True
    DATABASE_URI = ':memory:'

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
