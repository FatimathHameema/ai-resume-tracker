from dotenv import load_dotenv
import streamlit as st
import google.generativeai as genai
import os
import pdfplumber
load_dotenv()

import json



genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(prompt, resume_text, jd_text):
    model=genai.GenerativeModel('gemini-pro')
    response=model.generate_content([prompt.format(resume=resume_text, jd=jd_text)])
    return response.text

def input_pdf_text(uploaded_file):
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text()
    return text

# Custom CSS
st.markdown("""
    <style>
        body {
            background-color: #00000;
            font-family: times new roman, sans-serif;
        }
        .main {
            background-color: #00000;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.5);
        }
        h1, h2, h3, h4, h5, h6 {
            color: #FFFFF;
        }
        .header {
            text-align: center;
            padding: 10px 0;
        }
        st.title {
            text-align: center;
        }
        st.button {
            background-color: #694B4E;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
        st.button:hover {
            background-color: #F1EBEB;
        
        .title {
            alignment: center;
        }
    </style>
""", unsafe_allow_html=True)


## streamlit app
#st.markdown('<div class="header"><img src="R.gif" alt="Logo"></div>', unsafe_allow_html=True)
st.title("RESUME TRACKER")
st.header("Track Your Resume, Get It Enhanced")
jd=st.text_area("Job Description", key="input")
uploaded_file=st.file_uploader("Upload Your Resume",type="pdf",help="Please upload the resume in pdf format")

if uploaded_file is not None:
    st.write("PDF Uploaded Successfully!")

submit1 = st.button("Track CV")

submit2 = st.button("Improve")

submit3 = st.button("Percentage Match")

prompt1 = """
You are an experienced HR professional. Your task is to accurately review and describe the provided resume against the given job description. 
Highlight the strengths and weaknesses of the applicant in relation to the specified job requirements.
Resume: {resume}
Job Description: {jd}
"""

prompt2 = """
You are a Technical Human Resource Manager. Scrutinize the resume in light of the job description provided.
Share your insights on the candidate's suitability for the role and offer advice on enhancing the candidate's skills.
Identify areas where the candidate is potentially weak.
Resume: {resume}
Job Description: {jd}
"""

prompt3 = """
You are a skilled ATS scanner. Evaluate the resume against the provided job description.
Display an accurate percentage match, list missing keywords, and provide final thoughts.
Resume: {resume}
Job Description: {jd}
"""


if submit1:
    if uploaded_file is not None:
        pdf_content=input_pdf_text(uploaded_file)
        response= get_gemini_response(prompt1, pdf_content, jd)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please upload the resume")

if submit2:
    if uploaded_file is not None:
        pdf_content=input_pdf_text(uploaded_file)
        response= get_gemini_response(prompt2, pdf_content, jd)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please upload the resume")

elif submit3:
    if uploaded_file is not None:
        pdf_content=input_pdf_text(uploaded_file)
        response=get_gemini_response(prompt3, pdf_content, jd)
        st.subheader("The Response is")
        st.write(response)
    else:
        st.write("Please upload the resume")

import streamlit as st
import pandas as pd

# File to store feedback
FEEDBACK_FILE = "feedback.csv"

# Collect feedback
feedback = st.text_area("Share your feedback:", placeholder="Write your feedback here...")
if st.button("Submit Feedback"):
    if feedback:
        # Save to CSV
        df = pd.DataFrame([[feedback]], columns=["Feedback"])
        try:
            existing_data = pd.read_csv(FEEDBACK_FILE)
            df = pd.concat([existing_data, df], ignore_index=True)
        except FileNotFoundError:
            pass
        df.to_csv(FEEDBACK_FILE, index=False)
        
        st.success("Thank you for your feedback!")
    else:
        st.warning("Please enter some feedback before submitting.")


