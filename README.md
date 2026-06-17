# AI Resume Chatbot

## Overview

AI Resume Chatbot is a web application that generates professional and ATS-friendly resumes using Generative AI. Users provide their personal information, skills, education, projects, and experience, and the chatbot creates a well-structured resume that can be downloaded as a PDF.

## Features

* AI-powered resume generation
* ATS-friendly resume formatting
* User-friendly Streamlit interface
* PDF resume download
* Groq LLM integration
* Secure API key management using `.env`

## Tech Stack

* Python
* Streamlit
* Groq LLM
* OpenAI SDK
* FPDF
* Python Dotenv

## Project Structure

```text
RESUME_GENERATOR_AI_CHATBOT/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## Installation

1. Clone the repository

```bash
git clone https://github.com/PantulaAkanksha06/resume-ai-chatbot.git
```

2. Navigate to the project folder

```bash
cd resume-ai-chatbot
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Create a `.env` file

```env
GROQ_API_KEY=your_api_key
```

5. Run the application

```bash
streamlit run app.py
```

## How It Works

1. User enters resume details.
2. The chatbot sends the information to Groq LLM.
3. AI generates a professional resume.
4. The resume is displayed on the screen.
5. Users can download the resume as a PDF.

## Future Enhancements

* Multiple resume templates
* Cover letter generation
* Resume scoring
* LinkedIn profile optimization
* Job-specific resume customization

## Author

Akanksha Pantula

Computer Science Engineering Student

Interested in Artificial Intelligence, Machine Learning, and Generative AI.
