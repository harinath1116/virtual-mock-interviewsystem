import random

def score_answer(transcript, question):
    """Score an answer based on transcript and question"""
    try:
        if not transcript or transcript == "Transcription failed":
            return 5.0, "No transcript available for scoring"
        
        # Simple rule-based scoring
        return simple_score_answer(transcript, question)
        
    except Exception as e:
        print(f"Error in NLP scoring: {e}")
        return 5.0, "Scoring failed"

def simple_score_answer(transcript, question):
    """Simple rule-based scoring when advanced NLP is not available"""
    if not transcript:
        return 5.0, "No transcript available"
    
    # Basic scoring based on answer length and keywords
    words = transcript.split()
    length_score = min(len(words) / 30, 1.0)  # Good answer has 30+ words
    
    # Check for relevant keywords
    relevant_words = ['experience', 'project', 'skills', 'problem', 'solution', 'team', 'learned', 'developed', 'implemented', 'worked']
    keyword_score = sum(1 for word in relevant_words if word.lower() in transcript.lower()) / len(relevant_words)
    
    # Check for technical keywords
    technical_terms = ['python', 'java', 'sql', 'react', 'api', 'database', 'algorithm', 'framework', 'architecture', 'system']
    technical_score = sum(1 for term in technical_terms if term.lower() in transcript.lower()) / len(technical_terms)
    
    # Check for question-specific keywords
    question_lower = question.lower()
    question_score = 0.0
    
    if 'experience' in question_lower and 'experience' in transcript.lower():
        question_score += 0.2
    if 'skills' in question_lower and any(skill in transcript.lower() for skill in ['python', 'java', 'sql', 'react']):
        question_score += 0.2
    if 'project' in question_lower and 'project' in transcript.lower():
        question_score += 0.2
    if 'problem' in question_lower and any(word in transcript.lower() for word in ['problem', 'challenge', 'issue', 'solved']):
        question_score += 0.2
    
    # Calculate overall score
    overall_score = (length_score * 0.3 + keyword_score * 0.3 + technical_score * 0.2 + question_score * 0.2) * 10
    
    # Generate feedback
    feedback_parts = []
    if length_score >= 0.8:
        feedback_parts.append("Good answer length")
    elif length_score >= 0.5:
        feedback_parts.append("Adequate answer length")
    else:
        feedback_parts.append("Consider providing more detail")
    
    if keyword_score >= 0.6:
        feedback_parts.append("Good use of relevant keywords")
    else:
        feedback_parts.append("Include more relevant experience keywords")
    
    if technical_score >= 0.4:
        feedback_parts.append("Good technical content")
    else:
        feedback_parts.append("Include more technical specifics")
    
    feedback = f"Score: {overall_score:.1f}/10. {'; '.join(feedback_parts)}."
    
    return round(overall_score, 2), feedback
