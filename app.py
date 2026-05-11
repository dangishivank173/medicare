import os
from flask import Flask, render_template
from config.config import Config
from extensions import db, bcrypt, login_manager
from routes.main import main
from routes.auth import auth
from routes.patient import patient
from routes.doctor import doctor
from routes.admin import admin

# CRITICAL: Import all models before db.create_all()
from models.models import User, DoctorProfile, Appointment, ContactMessage

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)

    app.register_blueprint(main)
    app.register_blueprint(auth)
    app.register_blueprint(patient, url_prefix='/patient')
    app.register_blueprint(doctor, url_prefix='/doctor')
    app.register_blueprint(admin, url_prefix='/admin')

    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('404.html'), 404

    @app.errorhandler(500)
    def internal_server_error(e):
        return render_template('500.html'), 500

    @app.context_processor
    def inject_today_date():
        from datetime import datetime
        return {'get_today_date': datetime.now().strftime('%Y-%m-%d')}
    
    # Automatically create database tables and seed data on startup
    with app.app_context():
        db.create_all()
        
        # Auto-seed Admin if not present
        if not User.query.filter_by(email='admin@medicare.com').first():
            hashed_pw = bcrypt.generate_password_hash('admin123').decode('utf-8')
            admin_user = User(name='Super Admin', email='admin@medicare.com', phone='0000000000', password=hashed_pw, role='admin')
            db.session.add(admin_user)
            db.session.commit()

        # Auto-seed Doctors if not present
        if User.query.filter_by(role='doctor').count() == 0:
            doctors_data = [
                {'name': 'Dr. Sarah Johnson', 'email': 'sarah@medicare.com', 'spec': 'Cardiology', 'exp': 12, 'edu': 'M.D. Harvard'},
                {'name': 'Dr. Michael Lee', 'email': 'michael@medicare.com', 'spec': 'Neurology', 'exp': 15, 'edu': 'M.D. Johns Hopkins'},
                {'name': 'Dr. Emily Chen', 'email': 'emily@medicare.com', 'spec': 'Pediatrics', 'exp': 8, 'edu': 'M.D. Stanford'},
                {'name': 'Dr. Michael Thorne', 'email': 'thorne@medicare.com', 'spec': 'Surgery', 'exp': 20, 'edu': 'M.S. Yale'},
            ]
            for doc in doctors_data:
                hashed_pw = bcrypt.generate_password_hash('doctor123').decode('utf-8')
                new_user = User(name=doc['name'], email=doc['email'], phone=f"00000000{doc['exp']}", password=hashed_pw, role='doctor')
                db.session.add(new_user)
                db.session.commit()
                profile = DoctorProfile(user_id=new_user.id, specialization=doc['spec'], experience=doc['exp'], education=doc['edu'], bio='Dedicated specialist.')
                db.session.add(profile)
            db.session.commit()
            
    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
