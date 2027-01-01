# StudyBuddy AI

StudyBuddy AI is a personal AI-powered study assistant built using Python and Google's Gemini API. It helps students learn, understand concepts, practice quizzes, summarize notes, and retrieve answers from their own study materials.

## Features

- AI Chatbot
- AI Teacher Mode
- Quiz Mode
- Explain Mode
- Notes Summarizer
- Exam Preparation
- PDF Summarizer
- Conversation Memory
- RAG-Based Question Answering
- Text Chunking with Overlap
- Gemini Text Embeddings
- Embedding Caching
- Cosine Similarity Search
- Relevant Study Notes Retrieval
- Uncovered Topic Detection

## Technologies Used

- Python
- Google Gemini API
- google-genai
- python-dotenv
- PyPDF
- Gemini Embeddings

## Requirements

- Python installed
- Google Gemini API key
- Internet connection

## Setup Instructions

1. Clone or download this repository.
2. Open the project folder in the terminal.
3. Install the required packages:

   ```bash
   pip install google-genai python-dotenv pypdf
   ```

4. Create a file named `.env` in the project folder.
5. Add your Gemini API key:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

6. Run the application:

   ```bash
   python main.py
   ```

## RAG-Based Question Answering

StudyBuddy uses Retrieval-Augmented Generation (RAG) to answer questions using personal study notes.

The RAG pipeline includes:

1. Loading text files from the `notes` folder.
2. Splitting text into overlapping chunks.
3. Generating embeddings using Gemini.
4. Caching embeddings to avoid unnecessary API calls.
5. Calculating cosine similarity.
6. Retrieving the most relevant note chunks.
7. Generating answers using retrieved information.
8. Identifying topics that are not covered in the available notes.

### Adding Study Notes

Place your `.txt` study notes inside the `notes` folder.

You can then ask questions using the notes functionality.

Example:

```text
notes What is a stack?
```

If a topic is not covered in your notes, StudyBuddy can indicate that the topic is not covered.

## API Key Security

Never share your real API key publicly.

The `.env` file is excluded from Git using `.gitignore`.

## Author

StudyBuddy AI Project