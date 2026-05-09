from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user

main_bp = Blueprint('main', __name__)

@main_bp.route('/', methods=['GET'])
def home():
    """Home page - redirect to dashboard (public access)"""
    return redirect(url_for('main.dashboard'))

@main_bp.route('/dashboard', methods=['GET'])
@login_required
def dashboard():
    """Main dashboard page showing user's personal tasks"""
    return render_template('dashboard.html')
