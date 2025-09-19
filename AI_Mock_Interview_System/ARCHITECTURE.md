# 🏗️ SmartMock Interview System - Working Flow Architecture

## 🔄 Complete System Workflow

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER JOURNEY                            │
└─────────────────────────────────────────────────────────────────┘

STEP 1: UPLOAD PHASE
┌─────────────────────────────────────────────────────────────────┐
│  📤 User Uploads Resume & Job Description                      │
│  ├── Drag & Drop or Click to Upload Resume                     │
│  ├── Paste Job Description in Text Area                        │
│  ├── Click "Upload & Generate Questions"                       │
│  └── System Processes Documents                                │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│  🔍 DOCUMENT PROCESSING                                        │
│  ├── Resume Parser: Extract Skills & Experience                │
│  ├── JD Parser: Extract Required Skills & Experience           │
│  ├── Question Generator: Create 15-20 Personalized Questions   │
│  └── Store Questions in Session                                │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
STEP 2: INTERVIEW PHASE
┌─────────────────────────────────────────────────────────────────┐
│  🎤 INTERVIEW SESSION                                          │
│  ├── Display Question 1 of 15                                  │
│  ├── User Clicks "Start Recording"                             │
│  ├── Camera & Microphone Activated                             │
│  ├── User Answers Question                                     │
│  ├── User Clicks "Stop & Save"                                 │
│  └── System Processes Response                                 │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│  📊 RESPONSE PROCESSING                                        │
│  ├── Speech-to-Text: Transcribe Audio to Text                  │
│  ├── NLP Scoring: Analyze Answer Quality (0-10)                │
│  ├── Emotion Analysis: Assess Confidence (0-10)                │
│  ├── Store Results in Session                                  │
│  └── Move to Next Question                                     │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│  🔄 REPEAT FOR ALL QUESTIONS                                   │
│  ├── Questions 2-15: Same Process                              │
│  ├── Progress Bar Updates                                      │
│  ├── Score Display After Each Answer                           │
│  └── Continue Until All Questions Answered                     │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
STEP 3: REPORT PHASE
┌─────────────────────────────────────────────────────────────────┐
│  📈 REPORT GENERATION                                          │
│  ├── Calculate Overall Score (NLP + Emotion Average)           │
│  ├── Analyze Performance Categories                            │
│  ├── Generate Strengths & Weaknesses                           │
│  ├── Create Improvement Suggestions                            │
│  └── Display Detailed Report                                   │
└─────────────────────────────────────────────────────────────────┘
```

## 🎯 Detailed Component Workflow

### **1. Upload & Processing Workflow**
```
User Action → File Validation → Text Extraction → Skill Detection → Question Generation
     │              │                │                │                │
     ▼              ▼                ▼                ▼                ▼
Upload Resume   Check File Type   Parse Text     Match Skills    Create Questions
     │              │                │                │                │
     ▼              ▼                ▼                ▼                ▼
Enter Job Desc   Validate Size    Extract Exp    Find Gaps       Store in Session
     │              │                │                │                │
     ▼              ▼                ▼                ▼                ▼
Click Upload     Process Files    Structure Data  Generate Qs    Show Interview
```

### **2. Interview Session Workflow**
```
Question Display → Start Recording → User Answers → Stop Recording → Process Response
       │                │                │              │                │
       ▼                ▼                ▼              ▼                ▼
Show Question 1    Activate Camera   User Speaks    Save Video      Transcribe
       │                │                │              │                │
       ▼                ▼                ▼              ▼                ▼
Update Progress    Start Recording   Record Audio   Create Blob     NLP Scoring
       │                │                │              │                │
       ▼                ▼                ▼              ▼                ▼
Enable Start Btn   Show Stop Btn    Store Audio    Upload File     Emotion Analysis
       │                │                │              │                │
       ▼                ▼                ▼              ▼                ▼
Wait for Action    Wait for Stop    Continue...    Process File    Store Results
```

### **3. Response Processing Workflow**
```
Video Upload → Transcription → Content Analysis → Scoring → Feedback → Next Question
      │              │                │                │          │          │
      ▼              ▼                ▼                ▼          ▼          ▼
Receive Video    Extract Audio    Count Words      Length Score  Generate   Display
      │              │                │                │          │          │
      ▼              ▼                ▼                ▼          ▼          ▼
Save to File     Convert Text     Find Keywords    Keyword Score Feedback   Update
      │              │                │                │          │          │
      ▼              ▼                ▼                ▼          ▼          ▼
Validate File    Clean Text       Technical Terms  Tech Score   Store Data Progress
      │              │                │                │          │          │
      ▼              ▼                ▼                ▼          ▼          ▼
Process File     Analyze Content  Question Match    Q-Score      Save Result Next Q
```

### **4. Report Generation Workflow**
```
All Questions Complete → Score Aggregation → Performance Analysis → Report Display
           │                      │                      │                      │
           ▼                      ▼                      ▼                      ▼
Check Completion          Calculate Averages      Analyze Categories      Show Report
           │                      │                      │                      │
           ▼                      ▼                      ▼                      ▼
Enable Report Btn         NLP Score Average       Answer Quality          Overall Score
           │                      │                      │                      │
           ▼                      ▼                      ▼                      ▼
User Clicks Report        Emotion Score Avg       Communication          Performance
           │                      │                      │                      │
           ▼                      ▼                      ▼                      ▼
Generate Report           Overall Score            Consistency            Strengths
           │                      │                      │                      │
           ▼                      ▼                      ▼                      ▼
Display Results           Score Categories         Improvement Areas      Suggestions
```

## 🔧 System Integration Flow

### **Data Flow Between Components**
```
Frontend (home.html)
    │
    ├── File Upload → Flask (main.py)
    │                    │
    │                    ├── Resume Parser (resume_parser.py)
    │                    │        │
    │                    │        └── Skills & Experience
    │                    │
    │                    ├── JD Parser (jd_parser.py)
    │                    │        │
    │                    │        └── Required Skills
    │                    │
    │                    ├── Question Generator (question_generator.py)
    │                    │        │
    │                    │        └── 15-20 Questions
    │                    │
    │                    └── Store in Session
    │
    ├── Interview Interface
    │        │
    │        ├── Display Questions
    │        ├── Video Recording
    │        └── Response Upload
    │
    ├── Response Processing
    │        │
    │        ├── Speech-to-Text (speech_to_text.py)
    │        │        │
    │        │        └── Transcribed Text
    │        │
    │        ├── NLP Scoring (nlp_scoring_engine.py)
    │        │        │
    │        │        └── Content Score (0-10)
    │        │
    │        ├── Emotion Analysis (emotion_analyzer.py)
    │        │        │
    │        │        └── Confidence Score (0-10)
    │        │
    │        └── Store Results
    │
    └── Report Generation
             │
             ├── Aggregate Scores
             ├── Performance Analysis
             ├── Generate Feedback
             └── Display Report
```

## 📊 State Management Flow

### **Session State Transitions**
```
Initial State
    │
    ▼
Upload Phase
    │
    ▼
Questions Generated
    │
    ▼
Interview Active
    │
    ▼
Question 1 → Process → Question 2 → Process → ... → Question 15
    │                                                      │
    ▼                                                      ▼
Response Stored                                        All Complete
    │                                                      │
    ▼                                                      ▼
Next Question                                         Report Ready
    │                                                      │
    ▼                                                      ▼
Continue...                                           View Report
```

## 🎯 User Experience Flow

### **Complete User Journey**
```
1. LANDING PAGE
   ├── Welcome Message
   ├── Upload Section
   └── Feature Overview

2. UPLOAD PROCESS
   ├── Drag & Drop Resume
   ├── Paste Job Description
   ├── Click Upload Button
   └── See Processing Progress

3. INTERVIEW SESSION
   ├── Question Display
   ├── Video Recording
   ├── Progress Tracking
   └── Score Feedback

4. COMPLETION
   ├── Final Summary
   ├── Report Button
   └── Detailed Analysis

5. REPORT VIEW
   ├── Overall Score
   ├── Performance Breakdown
   ├── Strengths & Weaknesses
   └── Improvement Suggestions
```

## 🔄 Error Handling Flow

### **Error Recovery Process**
```
Error Occurs → Error Detection → Error Classification → Recovery Action → Continue
      │              │                    │                    │              │
      ▼              ▼                    ▼                    ▼              ▼
File Upload     Validate Input      File Type Error      Show Error Msg   Retry Upload
      │              │                    │                    │              │
      ▼              ▼                    ▼                    ▼              ▼
Processing      Check Processing    Processing Error     Use Fallback     Continue
      │              │                    │                    │              │
      ▼              ▼                    ▼                    ▼              ▼
Recording       Validate Recording   Recording Error     Skip Recording    Next Question
      │              │                    │                    │              │
      ▼              ▼                    ▼                    ▼              ▼
Scoring         Check Scoring        Scoring Error       Use Default Score Continue
      │              │                    │                    │              │
      ▼              ▼                    ▼                    ▼              ▼
Report          Validate Report      Report Error        Show Basic Report Complete
```

This architecture shows exactly how the system works from start to finish, with each step clearly defined and the flow between components mapped out. 