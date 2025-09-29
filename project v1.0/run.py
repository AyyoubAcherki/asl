#!/usr/bin/env python3
"""
Startup script for the ASL Learning Application.
This script initializes the database and starts the Flask development server.
"""

import os
import sys
from app import app, db
from ml_model import asl_predictor

def initialize_database():
    """Initialize the database with required tables."""
    print("🔧 Initializing database...")
    with app.app_context():
        db.create_all()
    print("✅ Database initialized successfully!")

def main():
    """Main startup function."""
    print("🚀 Starting ASL Learning Application...")
    print("=" * 50)
    
    # Initialize database
    initialize_database()
    
    # Initialize ML model
    print("🤖 Initializing ML model...")
    if asl_predictor.model is not None:
        print("✅ ML model loaded successfully!")
    else:
        print("⚠️  Warning: ML model could not be loaded. Predictions will not work.")
    
    # Check if placeholder images exist
    images_dir = 'static/images'
    if not os.path.exists(os.path.join(images_dir, 'asl_a.jpg')):
        print("📸 Generating placeholder ASL images...")
        try:
            from generate_placeholder_images import main as generate_images
            generate_images()
        except Exception as e:
            print(f"⚠️  Warning: Could not generate placeholder images: {e}")
    
    print("=" * 50)
    print("🌐 Application is ready!")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    print("=" * 50)
    
    # Start the Flask development server
    app.run(debug=True, host='0.0.0.0', port=5000)

if __name__ == '__main__':
    main()
