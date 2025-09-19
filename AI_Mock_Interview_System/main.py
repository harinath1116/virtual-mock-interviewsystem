from flask import Flask, render_template, request, redirect, url_for, flash, session
from interview_ui import interview_bp
import os
from werkzeug.utils import secure_filename
import resume_parser
import jd_parser
import question_generator
import speech_to_text
import nlp_scoring_engine
import emotion_analyzer

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.register_blueprint(interview_bp)

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Allowed file extensions
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'doc', 'docx'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET'])
def home():
    """Home page - shows upload form or interview questions"""
    questions = session.get('personalized_questions')
    if not questions:
        # No personalized questions yet - show upload form only
        return render_template('home.html', questions=None)
    return render_template('home.html', questions=questions)

@app.route('/upload_resume', methods=['POST'])
def upload_resume():
    """Handle resume and job description upload"""
    try:
        if 'resume' not in request.files or 'jobdesc' not in request.form:
            flash('Resume and job description are required.')
            return redirect(url_for('home'))
        
        file = request.files['resume']
        jobdesc = request.form['jobdesc']
        
        if file.filename == '':
            flash('No selected file')
            return redirect(url_for('home'))
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            flash('Resume and job description uploaded successfully!')
            
            # Parse resume
            try:
                parsed_resume = resume_parser.parse_resume(filepath)
            except Exception as e:
                print(f"Resume parsing error: {e}")
                parsed_resume = {'text': '', 'skills': [], 'experience_years': 0}
            
            # Parse job description
            try:
                parsed_jd = jd_parser.parse_jd(jobdesc)
            except Exception as e:
                print(f"JD parsing error: {e}")
                parsed_jd = {'text': jobdesc, 'required_skills': [], 'experience_required': 0}
            
            # Store in session
            session['parsed_resume'] = parsed_resume
            session['parsed_jd'] = parsed_jd
            session['resume_filename'] = filename
            session['jobdesc'] = jobdesc
            
            # Generate questions
            try:
                personalized_questions = question_generator.generate_questions(parsed_resume, parsed_jd, 15)
                session['personalized_questions'] = personalized_questions
            except Exception as e:
                print(f"Question generation error: {e}")
                session['personalized_questions'] = [
                    "Tell me about yourself.",
                    "What are your key technical skills?",
                    "Describe a recent project you worked on.",
                    "How do you handle challenges in your work?",
                    "Where do you see yourself in 5 years?"
                ]
            
            # Initialize interview results
            session['interview_results'] = []
            
            return redirect(url_for('home'))
        else:
            flash('Invalid file type. Please upload a TXT, PDF, or DOCX file.')
            return redirect(url_for('home'))
            
    except Exception as e:
        print(f"Upload error: {e}")
        flash('Error processing upload. Please try again.')
        return redirect(url_for('home'))

@app.route('/upload_response', methods=['POST'])
def upload_response():
    """Handle video/audio response upload"""
    try:
        if 'response' not in request.files or 'question' not in request.form:
            return {'error': 'Missing response or question'}, 400
        
        file = request.files['response']
        question = request.form['question']
        
        if file.filename == '':
            return {'error': 'No file selected'}, 400
        
        if file:
            filename = secure_filename(f"response_{len(session.get('interview_results', []))}.webm")
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Transcribe the response
            try:
                transcript = speech_to_text.transcribe(filepath)
            except Exception as e:
                print(f"Transcription error: {e}")
                transcript = "Transcription failed"
            
            # Score the response
            try:
                nlp_score, nlp_feedback = nlp_scoring_engine.score_answer(transcript, question)
            except Exception as e:
                print(f"NLP scoring error: {e}")
                nlp_score, nlp_feedback = 5.0, "Scoring failed"
            
            # Analyze emotion
            try:
                emotion_score, emotion_feedback = emotion_analyzer.analyze_emotion(filepath)
            except Exception as e:
                print(f"Emotion analysis error: {e}")
                emotion_score, emotion_feedback = 7.0, "Emotion analysis failed"
            
            # Store result
            result = {
                'question': question,
                'transcript': transcript,
                'nlp_score': nlp_score,
                'nlp_feedback': nlp_feedback,
                'emotion_score': emotion_score,
                'emotion_feedback': emotion_feedback,
                'video_path': filepath
            }
            
            if 'interview_results' not in session:
                session['interview_results'] = []
            
            session['interview_results'].append(result)
            session.modified = True
            
            return {'success': True, 'message': 'Response processed successfully'}
            
    except Exception as e:
        print(f"Response upload error: {e}")
        return {'error': 'Error processing response'}, 500

@app.route('/report')
def report():
    """Display interview report"""
    results = session.get('interview_results', [])
    return render_template('report.html', results=results)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
