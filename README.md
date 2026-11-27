
# AI-Based Resume Screening and Intelligent Job Recommendation System

## Project Overview

The AI-Based Resume Screening and Intelligent Job Recommendation System is a Python-based web application that analyzes resumes and recommends suitable job roles based on the candidate's skills and job description.

The system uses Natural Language Processing (NLP), Sentence Transformers, and Machine Learning techniques to calculate semantic similarity between a resume and a job description.

## Features

- Upload resumes in PDF format.
- Extract text from PDF resumes.
- Automatically identify technical skills.
- Calculate semantic similarity between resumes and job descriptions.
- Recommend suitable job roles.
- Display matched and missing skills.
- Show job-role match percentages.
- Handle invalid file uploads and processing errors.
- User-friendly web interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application |
| NLP | Text processing |
| Sentence Transformers | Semantic similarity |
| Scikit-learn | Cosine similarity |
| PyPDF2 | PDF text extraction |
| HTML | Web page structure |
| CSS | Website styling |

## Project Structure

```text
AI_Resume_Screening_System/
│
├── app.py
├── resume_parser.py
├── skill_extractor.py
├── semantic_matcher.py
├── job_matcher.py
├── job_recommender.py
├── test_skills.py
├── test_recommendation.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── uploads/
│
└── README.md
```

## How It Works

1. The user uploads a PDF resume.
2. The system extracts text using PyPDF2.
3. Technical skills are identified using Python and regular expressions.
4. Sentence Transformers converts the resume and job description into numerical embeddings.
5. Cosine similarity calculates semantic similarity.
6. The recommendation system compares extracted skills with predefined job-role requirements.
7. The website displays match scores, matched skills, missing skills, and recommended job roles.

## Recommended Job Roles

The system currently supports:

- Python Developer
- Java Developer
- Data Analyst
- AI/ML Engineer
- Web Developer
- Database Developer
- Power BI Developer

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Pathmapriyaa02/AI-Resume-Screening-System.git
```

### 2. Open the project folder

```bash
cd AI_Resume_Screening_System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000
```

## Limitations

- Skill extraction currently uses a predefined keyword list.
- Job recommendations use predefined skill requirements.
- Semantic similarity is not a hiring probability.
- Results depend on the information available in the uploaded resume and job description.
- The current application is a prototype and has not been validated using a large labelled hiring dataset.

## Future Enhancements

- Improve skill extraction using advanced NLP.
- Add more job roles and skill categories.
- Integrate real-time job listings.
- Add user accounts and resume history.
- Improve recommendation accuracy using labelled datasets.

## Author

Pathma Priyaa E.

B.E. Computer Science and Engineering
