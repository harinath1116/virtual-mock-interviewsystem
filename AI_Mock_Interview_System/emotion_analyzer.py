import random

def analyze_emotion(video_path):
    """Analyze emotion from video and return score and feedback"""
    try:
        # For now, return a simulated emotion analysis
        # In a real implementation, this would use computer vision and emotion detection
        
        # Simulate different confidence levels
        confidence_levels = [
            (8.5, "Excellent confidence and positive engagement"),
            (7.8, "Good confidence with positive emotional expression"),
            (7.2, "Confident demeanor with room for improvement"),
            (6.8, "Moderate confidence, could be more engaging"),
            (6.2, "Some confidence, focus on building presence")
        ]
        
        # Return a random confidence level
        score, feedback = random.choice(confidence_levels)
        
        # Add some variation based on "interview context"
        variation = random.uniform(-0.5, 0.5)
        final_score = max(5.0, min(10.0, score + variation))
        
        return round(final_score, 2), feedback
        
    except Exception as e:
        print(f"Error in emotion analysis: {e}")
        return 7.0, "Emotion analysis not available"

def analyze_emotion_deepface(video_path):
    """Legacy function for backward compatibility"""
    return analyze_emotion(video_path)

def analyze_emotion_simple(video_path):
    """Legacy function for backward compatibility"""
    return analyze_emotion(video_path)
