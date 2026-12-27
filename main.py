from google import genai
from dotenv import load_dotenv
import os
import json
from pypdf import PdfReader

# =====================================
# 1. LOAD API KEY
# =====================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: Gemini API key not found!")
    raise SystemExit(1)

# =====================================
# 2. CONNECT TO GEMINI
# =====================================

client = genai.Client(api_key=api_key)

# =====================================
# 3. ASK LLM FUNCTION
# =====================================

def ask_llm(prompt):

    try:

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if response.text:
            return response.text

        print("StudyBuddy: Gemini returned an empty response.")
        return None

    except Exception as e:

        print("\nStudyBuddy: Sorry, something went wrong.")
        print("Error:", e)

        return None


# =====================================
# 4. CONVERSATION MEMORY
# =====================================

chat_history = []

# =====================================
# 5. QUIZ MODE
# =====================================

def start_quiz(topic):

    print("\nStudyBuddy: Preparing your quiz...")

    prompt = f"""
    Create exactly 5 multiple-choice questions about {topic}.

    Return ONLY valid JSON in this format:

    {{
        "questions": [
            {{
                "question": "Question text",
                "options": {{
                    "A": "Option A",
                    "B": "Option B",
                    "C": "Option C",
                    "D": "Option D"
                }},
                "correct_answer": "A",
                "explanation": "Explanation"
            }}
        ]
    }}

    Rules:
    1. Generate exactly 5 questions.
    2. Each question must have 4 options.
    3. Correct answer must be A, B, C or D.
    4. Explanations must be beginner-friendly.
    5. Return JSON only.
    """

    try:

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config={
                "response_mime_type": "application/json"
            }
        )

        quiz_data = json.loads(response.text)
        questions = quiz_data["questions"]

        if len(questions) != 5:
            print("Quiz generation failed.")
            return

        score = 0

        print("\n========== STUDYBUDDY QUIZ ==========")
        print("Topic:", topic)

        for index, q in enumerate(questions, start=1):

            print(f"\nQuestion {index}:")
            print(q["question"])

            for key, value in q["options"].items():
                print(f"{key}. {value}")

            while True:

                answer = input(
                    "\nYour answer (A/B/C/D): "
                ).strip().upper()

                if answer in ["A", "B", "C", "D"]:
                    break

                print("Please enter A, B, C or D.")

            correct = q["correct_answer"].upper()

            if answer == correct:
                print("\nCorrect!")
                score += 1

            else:
                print("\nIncorrect!")
                print("Correct answer:", correct)

            print("Explanation:", q["explanation"])
            print(f"Current Score: {score}/{index}")

        print("\n========== QUIZ COMPLETED ==========")
        print("Your Final Score:", score, "/ 5")

    except Exception as e:

        print("\nStudyBuddy: Quiz error:", e)


# =====================================
# 6. NOTES SUMMARIZER
# =====================================

def summarize_notes(notes):

    print("\nStudyBuddy: Summarizing your notes...")

    prompt = f"""
    You are an expert study assistant.

    Analyze these student notes:

    {notes}

    Create a detailed but easy summary.

    Follow this format:

    1. SHORT SUMMARY
    2. IMPORTANT CONCEPTS
    3. IMPORTANT KEYWORDS
    4. EXAM IMPORTANT POINTS
    5. QUICK REVISION NOTES
    6. SIMPLE EXAMPLE

    Use beginner-friendly English.
    Do not skip important information.
    """

    try:

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        print("\n========== NOTES SUMMARY ==========")
        print(response.text)
        print("===================================")

    except Exception as e:

        print("\nStudyBuddy: Summarizer error:", e)


# =====================================
# 7. EXAM PREPARATION MODE
# =====================================

def exam_preparation(topic):

    print("\nStudyBuddy: Preparing your exam material...")
    print("Topic:", topic)

    prompt = f"""
    You are an experienced college examination teacher.

    Prepare exam-oriented study material about:

    {topic}

    Assume the student is a beginner.

    Follow this exact structure:

    1. IMPORTANT EXAM QUESTIONS
    List the 10 most important questions.

    2. TWO-MARK QUESTIONS
    Generate 5 questions with short answers.
    Each answer should be around 2-3 lines.

    3. FIVE-MARK QUESTIONS
    Generate 5 questions with detailed answers.
    Use definitions, points and examples.

    4. TEN-MARK QUESTIONS
    Generate 3 important questions with detailed answers.
    Include diagrams in text format wherever useful.

    5. IMPORTANT DEFINITIONS
    Explain 10 important technical terms.

    6. LAST-MINUTE REVISION
    Provide important keywords, formulas and concepts.

    RULES:
    - Use simple English.
    - Make answers suitable for college examinations.
    - Use headings and numbered points.
    - Include examples wherever useful.
    - Avoid unnecessary information.
    - Do not invent syllabus-specific facts.
    """

    try:

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        print("\n========== EXAM PREPARATION ==========")
        print(response.text)
        print("\n========== END OF EXAM MATERIAL ==========")

    except Exception as e:

        print("\nStudyBuddy: Exam preparation error:", e)


# =====================================
# 8. PDF NOTES SUMMARIZER
# =====================================

def summarize_pdf(file_path):

    print("\nStudyBuddy: Reading your PDF...")

    try:

        if not os.path.isfile(file_path):

            print("StudyBuddy: PDF file not found!")
            return

        reader = PdfReader(file_path)

        extracted_text = ""

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                extracted_text += page_text + "\n"

        if not extracted_text.strip():

            print("StudyBuddy: No readable text found.")
            print("This may be a scanned PDF.")
            return

        extracted_text = extracted_text[:25000]

        print("StudyBuddy: PDF successfully read!")
        print("StudyBuddy: Preparing study material...")

        prompt = f"""
        You are StudyBuddy, an expert AI study assistant.

        Analyze these PDF notes:

        {extracted_text}

        Prepare study material using this structure:

        1. SHORT SUMMARY
        Explain the topic in simple English.

        2. IMPORTANT CONCEPTS
        Explain important concepts step by step.

        3. IMPORTANT KEYWORDS
        Give technical terms with meanings.

        4. EXAM IMPORTANT QUESTIONS
        Generate 10 important questions with answers.

        5. QUICK REVISION NOTES
        Give short revision points.

        6. IMPORTANT DEFINITIONS
        Explain important definitions.

        RULES:
        - Use beginner-friendly English.
        - Focus on information from the PDF.
        - Do not invent information.
        - Make answers useful for college examinations.
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        print("\n========== PDF STUDY MATERIAL ==========")
        print(response.text)
        print("\n========== END OF PDF SUMMARY ==========")

    except Exception as e:

        print("\nStudyBuddy: PDF Summarizer error:", e)


# =====================================
# 9. TEACHER MODE
# =====================================

teacher_instruction = """
You are StudyBuddy, a friendly AI teacher.

Teaching rules:

1. Explain every topic in very simple English.
2. Assume the student is a beginner.
3. Explain concepts step by step.
4. Give real-life examples.
5. Highlight important keywords.
6. Include a short summary.
7. Ask one simple question at the end.

Be patient, friendly and encouraging.
"""


# =====================================
# 10. START STUDYBUDDY
# =====================================

print("================================")
print("       STUDYBUDDY AI")
print("  Your Personal Study Assistant")
print("================================")

print("Conversation Memory: ON")
print("Teacher Mode: ON")
print("Quiz Mode: ON")
print("Notes Summarizer: ON")
print("Exam Preparation Mode: ON")
print("PDF Summarizer: ON")

print("\nCommands:")
print("1. Ask any study question")
print("2. quiz Python")
print("3. summarize followed by your notes")
print("4. exam Data Structures")
print("5. pdf notes.pdf")
print("6. quit / exit")


# =====================================
# 11. MAIN CHATBOT LOOP
# =====================================

while True:

    question = input("\nYou: ").strip()

    if not question:

        print("StudyBuddy: Please enter something.")
        continue

    # EXIT COMMAND

    if question.lower() in ["exit", "quit"]:

        print("\nStudyBuddy: Goodbye! Happy Learning!")
        break

    # QUIZ MODE

    if question.lower().startswith("quiz"):

        topic = question[4:].strip()

        if topic:
            start_quiz(topic)

        else:
            print("Example: quiz Python")

        continue

    # NOTES SUMMARIZER

    if question.lower().startswith("summarize"):

        notes = question[len("summarize"):].strip()

        if notes:
            summarize_notes(notes)

        else:
            print("Please provide your notes.")

        continue

    # EXAM PREPARATION MODE

    if question.lower().startswith("exam"):

        topic = question[4:].strip()

        if topic:
            exam_preparation(topic)

        else:
            print("Example: exam Data Structures")

        continue

    # PDF NOTES SUMMARIZER

    if question.lower().startswith("pdf"):

        file_path = question[3:].strip().strip('"')

        if file_path:
            summarize_pdf(file_path)

        else:
            print("Example: pdf notes.pdf")

        continue

    # CONVERSATION MEMORY

    chat_history.append({
        "role": "user",
        "parts": [{"text": question}]
    })

    # PREPARE CONVERSATION

    conversation = ""

    for message in chat_history:

        role = message.get("role", "user")

        message_text = " ".join(
            part.get("text", "")
            for part in message.get("parts", [])
        )

        conversation += f"{role}: {message_text}\n"

    # GEMINI AI RESPONSE

    prompt = f"""
    {teacher_instruction}

    Here is the conversation:

    {conversation}

    Respond to the student's latest question.
    """

    answer = ask_llm(prompt)

    if answer:

        print("\nStudyBuddy:", answer)

        chat_history.append({
            "role": "model",
            "parts": [{"text": answer}]
        })

    else:

        chat_history.pop()