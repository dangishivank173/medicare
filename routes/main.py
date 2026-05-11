from flask import Blueprint, render_template, request, flash, redirect, url_for
from models.models import User, DoctorProfile, ContactMessage
from extensions import db

main = Blueprint('main', __name__)

@main.route('/')
def home():
    doctors = User.query.filter_by(role='doctor').join(DoctorProfile).all()
    return render_template('index.html', doctors=doctors)

@main.route('/about')
def about():
    return render_template('about.html')

@main.route('/services')
def services():
    return render_template('services.html')

@main.route('/doctors')
def doctors():
    doctors = User.query.filter_by(role='doctor').join(DoctorProfile).all()
    return render_template('doctors.html', doctors=doctors)

@main.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name')
    email = request.form.get('email')
    subject = request.form.get('subject')
    message = request.form.get('message')
    
    if not name or not email or not subject or not message:
        flash('Please fill in all fields.', 'warning')
        return redirect(url_for('main.home') + '#contact-section')
        
    new_message = ContactMessage(name=name, email=email, subject=subject, message=message)
    db.session.add(new_message)
    db.session.commit()
    
    flash('Your message has been sent successfully! We will get back to you soon.', 'success')
    return redirect(url_for('main.home'))
