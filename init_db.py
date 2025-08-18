#!/usr/bin/env python3
"""
Database initialization script for Clinical Trials application.
This script creates all tables and initializes the database.
"""

import sys
import os

# Add the backend directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app.core.database import engine, Base
from app.models import base, disease_specific

def init_database():
    """Initialize the database by creating all tables."""
    print("Creating database tables...")
    
    # Create all tables
    Base.metadata.create_all(bind=engine)
    
    print("Database tables created successfully!")
    print("Database file: backend/clinical_trials.db")

if __name__ == "__main__":
    init_database()
