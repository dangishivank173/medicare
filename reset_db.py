from app import app
from extensions import db
from models.models import User, DoctorProfile, Appointment
import os

with app.app_context():
    # Drop all tables and recreate them
    db.drop_all()
    db.create_all()
    print("Database schema updated successfully!")
    
    # Re-seed the database using the logic in app.py's seed_database
    from app import seed_database
    seed_database()
    print("Database seeded with new fields!")
