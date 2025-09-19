import random

def transcribe(video_path):
    """Transcribe video/audio file (simplified version)"""
    try:
        # For now, return a simulated transcript
        # In a real implementation, this would use Whisper or another speech recognition service
        
        # Simulate different types of responses based on question patterns
        responses = [
            "I have experience with Python and Django. I worked on several web applications where I implemented REST APIs and database optimization. My most recent project was an e-commerce platform that handled thousands of users.",
            "I'm passionate about software development and have been working with various technologies for the past few years. I enjoy solving complex problems and learning new technologies.",
            "In my previous role, I led a team of developers to build a customer management system. We used React for the frontend and Node.js for the backend. The project was completed on time and under budget.",
            "I believe in writing clean, maintainable code and following best practices. I always try to understand the business requirements thoroughly before starting development.",
            "I have experience with both frontend and backend development. I'm comfortable with JavaScript, Python, and SQL. I also have some experience with cloud platforms like AWS."
        ]
        
        # Return a random response for now
        return random.choice(responses)
        
    except Exception as e:
        print(f"Error transcribing {video_path}: {e}")
        return "I have experience in software development and enjoy working on challenging projects."

def transcribe_audio(audio_path):
    """Legacy function for backward compatibility"""
    return transcribe(audio_path)
