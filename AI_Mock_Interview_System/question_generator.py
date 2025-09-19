import random

def generate_questions(parsed_resume, parsed_jd, num_questions=15):
    """Generate personalized questions based on resume and job description"""
    try:
        return generate_comprehensive_questions(parsed_resume, parsed_jd, num_questions)
    except Exception as e:
        print(f"Error generating questions: {e}")
        return generate_fallback_questions(num_questions)

def generate_comprehensive_questions(parsed_resume, parsed_jd, num_questions=15):
    """Generate comprehensive questions across multiple categories"""
    
    resume_skills = parsed_resume.get('skills', [])
    resume_experience = parsed_resume.get('experience_years', 0)
    jd_skills = parsed_jd.get('required_skills', [])
    jd_experience = parsed_jd.get('experience_required', 0)
    
    questions = []
    
    # TECHNICAL QUESTIONS (6-8 questions)
    questions.extend(generate_technical_questions(resume_skills, jd_skills))
    
    # APTITUDE & REASONING QUESTIONS (3-4 questions)
    questions.extend(generate_aptitude_questions())
    
    # LOGICAL THINKING QUESTIONS (2-3 questions)
    questions.extend(generate_logical_questions())
    
    # COMMUNICATION & BEHAVIORAL QUESTIONS (3-4 questions)
    questions.extend(generate_communication_questions(resume_experience, jd_experience))
    
    # PROBLEM SOLVING QUESTIONS (2-3 questions)
    questions.extend(generate_problem_solving_questions())
    
    # Shuffle questions for better variety
    random.shuffle(questions)
    
    return questions[:num_questions]

def generate_technical_questions(resume_skills, jd_skills):
    """Generate technical questions based on skills"""
    questions = []
    
    # Questions about existing skills
    if resume_skills:
        for skill in resume_skills[:3]:  # Top 3 skills
            if skill.lower() == 'python':
                questions.extend([
                    "Can you explain the difference between lists and tuples in Python?",
                    "Describe a project where you used Python for data analysis or automation.",
                    "How would you handle memory management in a large Python application?",
                    "What are Python decorators and when would you use them?",
                    "Explain the concept of generators in Python."
                ])
            elif skill.lower() == 'java':
                questions.extend([
                    "Explain the concept of polymorphism in Java with an example.",
                    "Describe your experience with Java collections framework.",
                    "How would you implement a thread-safe singleton pattern in Java?",
                    "What is the difference between HashMap and ConcurrentHashMap?",
                    "Explain Java's garbage collection mechanism."
                ])
            elif skill.lower() == 'sql':
                questions.extend([
                    "Write a SQL query to find the second highest salary from an employee table.",
                    "Explain the difference between INNER JOIN and LEFT JOIN.",
                    "How would you optimize a slow-performing SQL query?",
                    "What are indexes and when would you use them?",
                    "Explain the concept of database normalization."
                ])
            elif skill.lower() == 'react':
                questions.extend([
                    "Explain the difference between state and props in React.",
                    "Describe how you would implement state management in a React application.",
                    "What are React hooks and when would you use them?",
                    "How does React's virtual DOM work?",
                    "Explain the concept of controlled vs uncontrolled components."
                ])
            elif skill.lower() == 'machine learning':
                questions.extend([
                    "Explain the difference between supervised and unsupervised learning.",
                    "Describe a machine learning project you worked on.",
                    "How would you handle overfitting in a machine learning model?",
                    "What is cross-validation and why is it important?",
                    "Explain the bias-variance tradeoff."
                ])
            elif skill.lower() == 'javascript':
                questions.extend([
                    "Explain the concept of closures in JavaScript.",
                    "What is the difference between var, let, and const?",
                    "How does JavaScript handle asynchronous operations?",
                    "Explain the event loop in JavaScript.",
                    "What are promises and how do they work?"
                ])
    
    # Questions about missing skills
    missing_skills = [skill for skill in jd_skills if skill not in resume_skills]
    if missing_skills:
        for skill in missing_skills[:2]:
            questions.append(f"The role requires {skill}. How would you approach learning this technology?")
    
    # General technical questions
    questions.extend([
        "Explain the difference between REST and GraphQL APIs.",
        "How would you design a scalable database architecture?",
        "Describe your experience with version control systems like Git.",
        "How would you handle a production bug that's affecting users?",
        "What is the difference between HTTP and HTTPS?",
        "Explain the concept of microservices architecture."
    ])
    
    return questions[:8]  # Return max 8 technical questions

def generate_aptitude_questions():
    """Generate aptitude and reasoning questions"""
    return [
        "If you have 12 balls, one of which is heavier, and you can use a balance scale only 3 times, how would you find the heavier ball?",
        "A train leaves station A at 2 PM traveling at 60 mph. Another train leaves station B at 3 PM traveling at 80 mph. If the stations are 300 miles apart, when will they meet?",
        "In a coding competition, you have 2 hours to solve 5 problems. If each problem takes 30 minutes on average, how would you prioritize your time?",
        "You have 3 switches outside a room and 3 light bulbs inside. You can only enter the room once. How do you determine which switch controls which bulb?"
    ]

def generate_logical_questions():
    """Generate logical thinking questions"""
    return [
        "How would you debug a problem where users report the application is slow only on Fridays?",
        "If you had to design a system to handle 1 million concurrent users, what would be your approach?",
        "How would you ensure data consistency in a distributed system?",
        "Describe how you would implement a caching strategy for a web application."
    ]

def generate_communication_questions(resume_experience, jd_experience):
    """Generate communication and behavioral questions"""
    questions = []
    
    # Experience-based questions
    if resume_experience > 0:
        questions.extend([
            f"Tell me about your {resume_experience} years of experience and your biggest achievement.",
            f"Describe a challenging project you led during your {resume_experience} years of experience.",
            f"How have you grown professionally over your {resume_experience} years?"
        ])
    else:
        questions.extend([
            "Tell me about yourself and your background.",
            "What motivates you to pursue a career in this field?",
            "Describe your educational background and how it relates to this position."
        ])
    
    # Behavioral questions
    questions.extend([
        "Describe a time when you had to work with a difficult team member. How did you handle it?",
        "Tell me about a time when you had to learn a new technology quickly for a project.",
        "Describe a situation where you had to explain a complex technical concept to a non-technical person.",
        "How do you handle tight deadlines and pressure?",
        "What would you do if you disagreed with your manager's technical decision?"
    ])
    
    # Career goals
    if jd_experience > resume_experience:
        questions.append(f"This role requires {jd_experience} years of experience. How do you plan to bridge this gap?")
    
    questions.append("Where do you see yourself in 5 years?")
    
    return questions[:5]  # Return max 5 communication questions

def generate_problem_solving_questions():
    """Generate problem-solving questions"""
    return [
        "How would you approach designing a URL shortening service like bit.ly?",
        "Describe how you would implement a real-time chat application.",
        "How would you design a recommendation system for an e-commerce platform?",
        "Explain how you would build a system to detect fraudulent transactions."
    ]

def generate_fallback_questions(num_questions=5):
    """Generate basic fallback questions if everything else fails"""
    basic_questions = [
        "Tell me about yourself.",
        "What are your key technical skills?",
        "Describe a recent project you worked on.",
        "How do you handle challenges in your work?",
        "Where do you see yourself in 5 years?",
        "What motivates you to apply for this position?",
        "How do you stay updated with the latest technologies?",
        "Describe a time when you had to solve a complex problem.",
        "How do you work in a team environment?",
        "What are your strengths and weaknesses?"
    ]
    
    return basic_questions[:num_questions]
