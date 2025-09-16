#!/usr/bin/env python3
"""
Enhanced Educational Bot - Database Initialization Script
Run this script to set up the database before starting the application.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.database_init import init_enhanced_database, insert_initial_enhanced_data

if __name__ == "__main__":
    print("Initializing Enhanced Educational Bot Database...")

    # Initialize database
    if init_enhanced_database():
        print("✓ Database tables created successfully")

        # Insert initial data
        if insert_initial_enhanced_data():
            print("✓ Initial data inserted successfully")
            print("\nDatabase setup completed!")
            print("You can now run the application with: python app.py")
        else:
            print("✗ Error inserting initial data")
    else:
        print("✗ Error creating database tables")
