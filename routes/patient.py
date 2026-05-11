from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from extensions import db
from models.models import Appointment, User, DoctorProfile
from datetime import datetime

patient = Blueprint('patient', __name__)

@patient.route('/dashboard')
@login_required
def dashboard():
    if current_user.role != 'patient':
        flash('Access denied.', 'danger')
        return redirect(url_for('main.home'))
    
    appointments = Appointment.query.filter_by(patient_id=current_user.id).order_by(Appointment.appointment_date.desc()).all()
    doctors = User.query.filter_by(role='doctor').join(DoctorProfile).all()
    return render_template('dashboard_patient.html', appointments=appointments, doctors=doctors)

@patient.route('/book_appointment', methods=['POST'])
@login_required
def book_appointment():
    if current_user.role != 'patient':
        return redirect(url_for('main.home'))
        
    doctor_id = request.form.get('doctor_id')
    date_str = request.form.get('date')
    time_str = request.form.get('time')
    reason = request.form.get('reason')
    
    try:
        # Combine date and time
        appointment_dt = datetime.strptime(f"{date_str} {time_str}", '%Y-%m-%d %H:%M')
        
        # Check for double booking (same doctor, same time)
        existing_appt = Appointment.query.filter_by(doctor_id=doctor_id, appointment_date=appointment_dt).filter(Appointment.status != 'Cancelled').first()
        if existing_appt:
            flash('This slot is already booked. Please choose another time.', 'warning')
            return redirect(url_for('patient.dashboard'))
            
        appointment = Appointment(
            patient_id=current_user.id, 
            doctor_id=doctor_id, 
            appointment_date=appointment_dt, 
            reason=reason
        )
        db.session.add(appointment)
        db.session.commit()
        flash('Appointment booked successfully!', 'success')
    except ValueError:
        flash('Invalid date or time format.', 'danger')
        
    return redirect(url_for('patient.dashboard'))

@patient.route('/cancel_appointment/<int:appt_id>', methods=['POST'])
@login_required
def cancel_appointment(appt_id):
    appt = Appointment.query.get_or_404(appt_id)
    if appt.patient_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('patient.dashboard'))
        
    appt.status = 'Cancelled'
    db.session.commit()
    flash('Appointment cancelled.', 'info')
    return redirect(url_for('patient.dashboard'))
