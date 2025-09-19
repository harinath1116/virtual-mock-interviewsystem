import re
import os

# Common technical skills to look for
TECH_SKILLS = [
    # Programming Languages
    "python", "java", "javascript", "typescript", "c++", "c#", "php", "ruby", "go", "rust", "swift", "kotlin", "scala",
    
    # Web Technologies
    "html", "css", "react", "angular", "vue", "node.js", "express", "django", "flask", "spring", "laravel",
    
    # Databases
    "sql", "mysql", "postgresql", "mongodb", "redis", "oracle", "sqlite", "nosql",
    
    # Cloud & DevOps
    "aws", "azure", "google cloud", "docker", "kubernetes", "jenkins", "git", "github", "gitlab",
    
    # Data Science & ML
    "machine learning", "deep learning", "data science", "nlp", "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy",
    
    # Mobile Development
    "android", "ios", "react native", "flutter",
    
    # Other Technologies
    "linux", "unix", "bash", "rest api", "graphql", "microservices", "agile", "scrum"
]

def extract_text_from_file(file_path):
    """Extract text from file (supports .txt files for simplicity)"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return ""

def extract_skills_from_text(text):
    """Extract skills from text"""
    text_lower = text.lower()
    found_skills = []
    
    # Direct skill matching
    for skill in TECH_SKILLS:
        if skill in text_lower:
            found_skills.append(skill)
    
    # Pattern-based extraction
    skill_patterns = [
        r'(?i)(?:proficient in|experience with|skilled in|knowledge of|expertise in)\s+([^.,;]+)',
        r'(?i)(?:technologies?|tools?|languages?|frameworks?):\s*([^.,;]+)',
        r'(?i)(?:worked with|used|developed|implemented)\s+([^.,;]+)'
    ]
    
    for pattern in skill_patterns:
        matches = re.findall(pattern, text)
        for match in matches:
            skills = [s.strip().lower() for s in re.split(r'[,&/]', match)]
            for skill in skills:
                if skill and len(skill) > 2 and skill not in found_skills:
                    # Check if it's a known skill
                    for known_skill in TECH_SKILLS:
                        if skill in known_skill or known_skill in skill:
                            found_skills.append(known_skill)
                            break
    
    return list(set(found_skills))

def extract_experience_years(text):
    """Extract experience years from text"""
    experience_patterns = [
        r'(\d+)\+?\s+years?\s+(?:of\s+)?(?:experience|exp)',
        r'(?:experience|exp):\s*(\d+)\+?\s+years?',
        r'(\d+)\+?\s+years?\s+in\s+',
        r'(\d+)\+?\s+years?\s+working\s+'
    ]
    
    years = []
    for pattern in experience_patterns:
        matches = re.findall(pattern, text.lower())
        years.extend([int(m) for m in matches])
    
    return max(years) if years else 0

def parse_resume(file_path):
    """Main function to parse resume and return structured data"""
    try:
        # Extract text from file
        text = extract_text_from_file(file_path)
        if not text:
            return {
                'text': '',
                'skills': [],
                'experience_years': 0,
                'file_path': file_path
            }
        
        # Extract skills and experience
        skills = extract_skills_from_text(text)
        experience_years = extract_experience_years(text)
        
        return {
            'text': text,
            'skills': skills,
            'experience_years': experience_years,
            'file_path': file_path
        }
    except Exception as e:
        print(f"Error parsing resume {file_path}: {e}")
        return {
            'text': '',
            'skills': [],
            'experience_years': 0,
            'file_path': file_path
        }
