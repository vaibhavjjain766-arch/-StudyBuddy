# StudyBuddy AI

StudyBuddy AI is a personal AI-powered study assistant built using Python and Google's Gemini API.

## Features

- AI Chatbot
- AI Teacher Mode
- Quiz Mode
- Explain Mode
- Notes Summarizer
- Exam Preparation
- PDF Summarizer
- Conversation Memory

## Technologies Used

- Python
- Google Gemini API
- google-genai
- python-dotenv
- PyPDF

## Requirements

- Python installed
- Google Gemini API key

## Setup Instructions

1. Clone or download this repository.
2. Open the project folder in the terminal.
3. Install the required packages:

   ```bash
   pip install google-genai python-dotenv pypdf
   ```

4. Create a file named `.env` in the project folder.
5. Add your Gemini API key to `.env`:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

6. Run the application:

   ```bash
   python main.py
   ```

## API Key Security

Never share your real API key publicly. The `.env` file is excluded from Git using `.gitignore`.

## Author

StudyBuddy AI Project