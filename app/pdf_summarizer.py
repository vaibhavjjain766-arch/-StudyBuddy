from app.ai_engine import ai_engine
from pypdf import PdfReader
import os


class PDFSummarizer:
    """
    StudyBuddy AI PDF Summarizer.
    Extracts and summarizes PDF study materials.
    """

    def summarize(self, file_path):

        if not os.path.isfile(file_path):
            return "PDF file not found!"

        try:

            reader = PdfReader(file_path)

            text = ""

            for page in reader.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

            if not text.strip():
                return "No readable text found in PDF."

            prompt = f"""
            You are StudyBuddy AI PDF Summarizer.

            Summarize the following PDF content.

            Instructions:
            1. Use simple English.
            2. Create clear headings.
            3. Highlight important points.
            4. Include important definitions.
            5. Explain difficult concepts simply.
            6. Make notes exam-friendly.
            7. Do not miss important information.

            PDF CONTENT:

            {text[:30000]}
            """

            response = ai_engine.generate_response(prompt)

            return response

        except Exception as e:

            return f"PDF summarization failed: {e}"


pdf_summarizer = PDFSummarizer()