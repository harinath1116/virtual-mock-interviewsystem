from flask import Blueprint, render_template, request
import datetime

interview_bp = Blueprint('interview', __name__, template_folder='../../templates')

@interview_bp.route('/interview')
def interview():
    # This route is not used anymore since we use the home route with personalized questions
    return render_template('interview.html')
