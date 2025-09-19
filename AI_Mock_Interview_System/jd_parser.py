import re

def extract_skills_from_jd(jd_text):
    """Extract required skills from job description"""
    jd_lower = jd_text.lower()
    skills = []
    
    # Common skill patterns in job descriptions
    skill_patterns = [
        r'(?i)(?:experience with|knowledge of|proficient in|skills?:|requirements?:)\s+([^.,;]+)',
        r'(?i)(?:must have|should have|required|preferred)\s+([^.,;]+)',
        r'(?i)(?:familiarity with|understanding of|expertise in)\s+([^.,;]+)'
    ]
    
    for pattern in skill_patterns:
        matches = re.findall(pattern, jd_text)
        for match in matches:
            # Split by common separators
            skill_list = [s.strip().lower() for s in re.split(r'[,&/]', match)]
            skills.extend(skill_list)
    
    # Remove duplicates and empty strings
    skills = list(set([s for s in skills if s and len(s) > 2]))
    
    return skills

def extract_experience_requirement(jd_text):
    """Extract experience requirement from job description"""
    experience_patterns = [
        r'(\d+)\+?\s+years?\s+experience',
        r'experience:\s*(\d+)\+?\s+years?',
        r'minimum\s+(\d+)\+?\s+years?',
        r'(\d+)\+?\s+years?\s+in\s+',
        r'at least\s+(\d+)\+?\s+years?'
    ]
    
    for pattern in experience_patterns:
        matches = re.findall(pattern, jd_text.lower())
        if matches:
            return max([int(m) for m in matches])
    
    return 0

def parse_jd(jd_text):
    """Main function to parse job description and return structured data"""
    try:
        if not jd_text or not jd_text.strip():
            return {
                'text': jd_text,
                'required_skills': [],
                'experience_required': 0
            }
        
        # Extract skills and experience requirement
        skills = extract_skills_from_jd(jd_text)
        experience_required = extract_experience_requirement(jd_text)
        
        return {
            'text': jd_text,
            'required_skills': skills,
            'experience_required': experience_required
        }
    except Exception as e:
        print(f"Error parsing job description: {e}")
        return {
            'text': jd_text,
            'required_skills': [],
            'experience_required': 0
        }
