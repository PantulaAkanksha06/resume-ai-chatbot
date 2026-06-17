# AI Resume Chatbot

An AI-powered Resume Generator built using Python, Streamlit, and Groq LLM. The application collects user information and generates professional, ATS-friendly resumes that can be downloaded as PDF documents.

---

## Features

* Generate professional resumes using AI
* ATS-friendly resume formatting
* Interactive Streamlit web interface
* PDF resume download functionality
* Groq LLM integration for content generation
* Secure API key management using environment variables

---

## Tech Stack

| Technology    | Purpose                         |
| ------------- | ------------------------------- |
| Python        | Backend Development             |
| Streamlit     | Web Interface                   |
| Groq LLM      | Resume Content Generation       |
| OpenAI SDK    | API Integration                 |
| FPDF          | PDF Creation                    |
| Python Dotenv | Environment Variable Management |

---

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

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/PantulaAkanksha06/resume-ai-chatbot.git
cd resume-ai-chatbot
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

### Run the Application

```bash
streamlit run app.py
```

---

## How It Works

1. Enter personal and professional details.
2. Submit the information through the Streamlit interface.
3. Groq LLM generates a professional resume.
4. The generated resume is displayed instantly.
5. Download the resume as a PDF file.

---

## Future Enhancements

* Multiple Resume Templates
* Cover Letter Generation
* Resume Scoring and Feedback
* LinkedIn Profile Optimization
* Job-Specific Resume Customization
* Multi-Language Support

---

## Author

**Akanksha Pantula**

Computer Science Engineering Student

Interested in Artificial Intelligence, Machine Learning, Generative AI, and Data Analytics.

---

## License

This project is open-source and available for educational and learning purposes.

