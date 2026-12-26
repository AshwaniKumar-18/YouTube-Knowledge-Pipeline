# YouTube to Knowledge Pipeline

A Python-based AI-powered application that converts YouTube videos into structured learning materials using Gemini AI and automatically saves the generated content to Google Docs.

## Project Overview

The YouTube to Knowledge Pipeline automates the process of converting long-form YouTube videos into organized and useful educational content.

It extracts video transcripts, processes them using Gemini AI, generates summaries and quiz questions, and stores the results in Google Docs for future reference.

## Features

- **YouTube Transcript Extraction:** Extracts transcripts from YouTube video URLs.
- **Text Cleaning:** Removes unnecessary whitespace and combines transcript text into a continuous block.
- **AI-Powered Summarization:** Generates professional summaries using Google Gemini.
- **Key Takeaways:** Extracts important learning points in a structured format.
- **MCQ Generation:** Generates exactly 5 multiple-choice questions with 4 options each.
- **Answer and Rationale:** Provides the correct answer and an explanation for every question.
- **Structured Output:** Uses Pydantic for validating AI-generated responses.
- **Google Docs Integration:** Automatically creates a Google Doc containing the generated learning content.

## Technology Stack

- Python 3.11
- Google Gemini API
- YouTube Transcript API
- Pydantic
- Google Docs API
- Google Drive API
- Google Authentication (OAuth 2.0)
- python-dotenv

## Project Structure

```text
YouTube-Knowledge-Pipeline/
│
├── main.py
├── transcript.py
├── ai_processor.py
├── google_docs.py
├── models.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AshwaniKumar-18/YouTube-Knowledge-Pipeline.git
```

```bash
cd YouTube-Knowledge-Pipeline
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

### 5. Configure Google APIs

- Create a project in Google Cloud Console.
- Enable Google Docs API and Google Drive API.
- Configure the OAuth consent screen.
- Add your Google account as a test user if the application is in Testing mode.
- Create OAuth 2.0 Desktop credentials.
- Download the credentials JSON file.
- Place it inside the `credentials` folder as `credentials.json`.

Expected structure:

```text
credentials/
└── credentials.json
```

The application will ask for Google authorization when it runs for the first time.

## How to Run

Execute the following command:

```bash
python main.py
```

Enter a valid YouTube video URL when prompted.

The application will:

1. Extract the video transcript.
2. Clean and process the transcript.
3. Generate a summary, key takeaways, and 5 MCQs using Gemini AI.
4. Validate the generated content.
5. Create a Google Doc and print its URL.

## Output

The generated Google Doc contains:

- Professional video summary
- Important key takeaways
- Five multiple-choice questions
- Four options for each question
- Correct answers
- Explanations (rationales)

## Security

- API keys are stored in the local `.env` file.
- Google OAuth credentials are stored locally.
- Sensitive files such as `.env`, `credentials/`, and `token.json` are excluded through `.gitignore`.
- Never upload API keys or private credentials to GitHub.

## Author

**Ashwani Kumar**

B.Tech – Computer Science and Engineering

## Project

Developed as part of the NoQs Digital Final Capstone Project.