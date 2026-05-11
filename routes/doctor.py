from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from extensions import db
from models.models import Appointment

doctor = Blueprint('doctor', __name__)

@doctor.route('/dashboard')
@login_required
def dashboard():
    if current_user.role != 'doctor':
        flash('Access denied.', 'danger')
        return redirect(url_for('main.home'))
        
    appointments = Appointment.query.filter_by(doctor_id=current_user.id).order_by(Appointment.appointment_date).all()
    return render_template('dashboard_doctor.html', appointments=appointments)

@doctor.route('/update_status/<int:appt_id>', methods=['POST'])
@login_required
def update_status(appt_id):
    if current_user.role != 'doctor':
        return redirect(url_for('main.home'))
        
    appt = Appointment.query.get_or_404(appt_id)
    if appt.doctor_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('doctor.dashboard'))
        
    new_status = request.form.get('status')
    if new_status in ['Approved', 'Cancelled', 'Completed']:
        appt.status = new_status
        db.session.commit()
        flash(f'Appointment marked as {new_status}.', 'success')
    
    return redirect(url_for('doctor.dashboard'))
