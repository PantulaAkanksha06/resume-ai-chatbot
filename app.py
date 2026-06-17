import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
from fpdf import FPDF
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

st.set_page_config(
    page_title="AI Resume Chatbot",
    page_icon="📄",
    layout="centered"
)

st.title("📄 AI Resume Chatbot")
st.write("Generate professional resumes using AI")

name = st.text_input("Full Name")
email = st.text_input("Email")
phone = st.text_input("Phone Number")
skills = st.text_area("Skills", placeholder="Python, Machine Learning, SQL...")
education = st.text_area("Education", placeholder="B.Tech in Computer Science...")
projects = st.text_area("Projects", placeholder="Plant Disease Detection using AI...")
experience = st.text_area("Experience", placeholder="Internships or work experience...")

if st.button("Generate Resume"):
    if not name or not email:
        st.error("Please enter at least Name and Email")
    else:
        with st.spinner("Generating Resume..."):

            # Build only the sections that have content
            sections = f"Name: {name}\nEmail: {email}\n"
            if phone.strip():
                sections += f"Phone: {phone}\n"
            if skills.strip():
                sections += f"\nSkills:\n{skills}\n"
            if education.strip():
                sections += f"\nEducation:\n{education}\n"
            if experience.strip():
                sections += f"\nExperience:\n{experience}\n"
            if projects.strip():
                sections += f"\nProjects:\n{projects}\n"

            prompt = f"""
You are a resume writer. Your ONLY job is to format the information provided below into a clean, professional, ATS-friendly resume.

STRICT RULES — you MUST follow these without exception:
1. Use ONLY the information provided. Do NOT add, invent, assume, or infer any details.
2. If a section is missing or empty, OMIT it entirely. Do NOT add placeholder text or made-up content.
3. Do NOT add any skills, experiences, education, tools, certifications, or projects that are not explicitly listed below.
4. Do NOT add an objective or summary unless one was provided.
5. Do NOT add any commentary, explanation, or notes — output only the resume text.

--- CANDIDATE INFORMATION ---
{sections}
--- END OF INFORMATION ---

Now write the resume using only the above information.
"""

            try:
                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are a strict resume formatter. "
                                "You only use information explicitly provided by the user. "
                                "You never invent, assume, or add any data not given to you."
                            )
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    temperature=0.0  # Zero temperature = no creativity / hallucination
                )

                resume = response.choices[0].message.content

                st.subheader("Generated Resume")
                st.write(resume)

                # PDF generation with unicode support
                pdf = FPDF()
                pdf.add_page()
                pdf.set_auto_page_break(auto=True, margin=15)
                pdf.set_font("Arial", size=12)

                for line in resume.split('\n'):
                    # Encode to latin-1 to avoid FPDF unicode errors
                    safe_line = line.encode('latin-1', errors='replace').decode('latin-1')
                    pdf.multi_cell(0, 10, safe_line)

                pdf.output("resume.pdf")

                with open("resume.pdf", "rb") as file:
                    st.download_button(
                        label="📥 Download Resume PDF",
                        data=file,
                        file_name="resume.pdf",
                        mime="application/pdf"
                    )

            except Exception as e:
                st.error(f"Error: {e}")