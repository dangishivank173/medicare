from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from extensions import db
from models.models import User, Appointment, DoctorProfile, ContactMessage
from sqlalchemy import func

admin = Blueprint('admin', __name__)

@admin.route('/dashboard')
@login_required
def dashboard():
    if current_user.role != 'admin':
        flash('Access denied.', 'danger')
        return redirect(url_for('main.home'))
        
    total_patients = User.query.filter_by(role='patient').count()
    total_doctors = User.query.filter_by(role='doctor').count()
    total_appointments = Appointment.query.count()
    upcoming_appointments = Appointment.query.filter(Appointment.status == 'Approved').count()
    
    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    recent_appointments = Appointment.query.order_by(Appointment.created_at.desc()).limit(5).all()
    contact_messages = ContactMessage.query.order_by(ContactMessage.created_at.desc()).all()
    
    return render_template('dashboard_admin.html', 
                           total_patients=total_patients, 
                           total_doctors=total_doctors,
                           total_appointments=total_appointments,
                           upcoming_appointments=upcoming_appointments,
                           recent_users=recent_users,
                           recent_appointments=recent_appointments,
                           contact_messages=contact_messages)

@admin.route('/delete_user/<int:user_id>', methods=['POST'])
@login_required
def delete_user(user_id):
    if current_user.role != 'admin':
        return redirect(url_for('main.home'))
        
    user = User.query.get_or_404(user_id)
    if user.role == 'admin':
         flash('Cannot delete admin account.', 'warning')
         return redirect(url_for('admin.dashboard'))
         
    # Logic to handle related data would go here (cascade delete is better handled at DB model level)
    # For now, we assume simple deletion
    if user.role == 'doctor':
         if user.doctor_profile:
             db.session.delete(user.doctor_profile)
             
    db.session.delete(user)
    db.session.commit()
    flash('User deleted successfully.', 'success')
    return redirect(url_for('admin.dashboard'))
