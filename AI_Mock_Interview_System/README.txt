
# Online Mock Interview System using AI

This project simulates an AI-powered mock interview environment that evaluates candidates based on resume and job description, video responses, and multiple soft and technical skills.

## Modules Included

1. **Question Generator**: Generates technical & behavioral questions using GPT based on Resume & JD.
2. **Speech-to-Text**: Converts video/audio answers to text using OpenAI Whisper.
3. **Emotion Analyzer**: Detects candidate emotions from video using DeepFace.
4. **NLP Scoring Engine**: Scores answers based on technical relevance, communication, and tone.
5. **Report Generator**: Creates a PDF report with graphs and scores.
6. **Resume Parser**: Extracts skills and experience from resume files.
7. **JD Parser**: Extracts job requirements from job descriptions.

## Requirements

- Python >= 3.9
- transformers, torch, whisper, deepface, fpdf, matplotlib, docx2txt, opencv-python

## Usage

Each module is modular. You can integrate them in a pipeline as per your app UI.

## Sample Execution

Use test resume and JD to generate questions, upload response video, and generate report using the pipeline.
