# AI Resume Tracker

An AI-powered resume analysis application that helps users evaluate how well their resumes align with a specific job description. The system extracts text from PDF resumes and uses Google's Gemini API to generate personalised feedback and highlight areas for improvement.

## Overview

The AI Resume Tracker is designed to help job seekers better understand how their skills and experience align with a target role. By analysing the content of a resume against a job description, the application provides insights that can help users improve their applications.

## Features

- **PDF Resume Extraction:** Extracts text from uploaded PDF resumes using `pdfplumber`.
- **AI-Powered Resume Analysis:** Uses the Google Gemini API to analyse resume content in relation to a provided job description.
- **Job Description Matching:** Generates an estimated match percentage to indicate how closely the resume aligns with the target role.
- **Keyword Analysis:** Identifies potentially missing keywords and skills relevant to the job description.
- **Personalised Feedback:** Highlights resume strengths, areas for improvement, and suggestions to improve alignment with the target position.
- **Feedback Storage:** Uses Pandas and CSV files to store analysis feedback.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Application interface |
| Google Gemini API | AI-powered resume analysis |
| pdfplumber | PDF text extraction |
| Pandas | Data handling and processing |
| CSV | Storing feedback data |

## How It Works

1. The user uploads a resume in PDF format.
2. The application extracts the resume text.
3. The user provides a job description for the target position.
4. The extracted resume content and job description are analysed using the Google Gemini API.
5. The application generates an estimated match percentage, identifies strengths and missing keywords, and provides improvement suggestions.
6. Feedback data is stored in CSV format.

## Getting Started

### Prerequisites

- Python installed on your system
- A Google Gemini API key
- The project source files

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/AI-Resume-Tracker.git
   ```

2. Navigate to the project directory:

   ```bash
   cd AI-Resume-Tracker
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure your Google Gemini API key. Keep your API key private and do not upload it to GitHub.

5. Run the Streamlit application:

   ```bash
   streamlit run app.py
   ```

   Replace `app.py` with the actual name of your main Streamlit Python file if it is different.

## Project Structure

```text
AI-Resume-Tracker/
│
├── app.py                  # Main Streamlit application
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
└── data/                   # Feedback or CSV data, if applicable
```

*The structure above is illustrative. Update it to reflect the actual files and folders in your repository.*

## Important Notes

- The match percentage is an AI-generated estimate, not an official ATS score or a guarantee of recruitment success.
- The quality of the analysis depends on the information provided in the resume and job description, as well as the AI model's output.
- Users should review AI-generated suggestions before making changes to their resumes.
- Do not upload API keys, personal resumes, or other sensitive information to a public repository.

## Future Improvements

- Support for additional resume formats.
- More detailed skills and experience analysis.
- Resume improvement recommendations tailored to specific job roles.
- Enhanced keyword comparison and reporting.
- Improved user interface and downloadable analysis reports.

## Author

**Fatimath Hameema Sherin**

Computer Science Graduate | AI & Machine Learning Projects
