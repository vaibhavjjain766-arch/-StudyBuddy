import json

from app.chatbot import chatbot
from app.teacher import Teacher
from app.notes import notes_summarizer
from app.exam import exam_preparation
from app.pdf_summarizer import pdf_summarizer


# =====================================
# STUDYBUDDY INITIALIZATION
# =====================================

teacher = Teacher()


# =====================================
# FRIENDLY ERROR HANDLING
# =====================================

def handle_error(error):

    print("\nStudyBuddy: Something went wrong.")
    print("Error:", error)
    print("Please try again.\n")


# =====================================
# QUIZ MODE
# =====================================

def run_quiz(topic):

    try:

        print("\nStudyBuddy: Preparing your quiz...")

        result = chatbot.generate_quiz(topic)

        if isinstance(result, str):

            try:
                result = json.loads(result)

            except json.JSONDecodeError:
                print(result)
                return

        questions = result.get("questions", [])

        if not questions:
            print("No questions generated.")
            return

        score = 0

        print("\n========== STUDYBUDDY QUIZ ==========")

        for index, question in enumerate(questions, start=1):

            print(f"\nQuestion {index}:")
            print(question["question"])

            for key, value in question["options"].items():
                print(f"{key}. {value}")

            while True:

                answer = input(
                    "\nYour answer (A/B/C/D): "
                ).strip().upper()

                if answer in ["A", "B", "C", "D"]:
                    break

                print("Please enter A, B, C or D.")

            correct = question["answer"].upper()

            if answer == correct:

                print("Correct!")
                score += 1

            else:

                print("Incorrect!")
                print("Correct answer:", correct)

            print("Explanation:", question["explanation"])

        print("\n========== QUIZ COMPLETED ==========")
        print("Final Score:", score, "/", len(questions))

    except Exception as error:
        handle_error(error)


# =====================================
# MAIN APPLICATION
# =====================================

def main():

    print("================================")
    print("       STUDYBUDDY AI")
    print("  Your Personal Study Assistant")
    print("================================")

    print("\nAvailable Features:")

    print("1. AI Chatbot")
    print("2. Teacher Mode")
    print("3. Explain Mode")
    print("4. Quiz Mode")
    print("5. Notes Summarizer")
    print("6. Exam Preparation")
    print("7. PDF Summarizer")
    print("8. Clear Conversation History")
    print("9. Exit")

    print("\nCommands:")
    print("ask <question>")
    print("teach <topic>")
    print("explain <topic>")
    print("quiz <topic>")
    print("summarize <notes>")
    print("exam <subject> | <topic>")
    print('pdf "<file path>"')
    print("clear")
    print("help")
    print("exit")

    while True:

        try:

            command = input("\nYou: ").strip()

            if not command:
                print("Please enter a command.")
                continue

            lower_command = command.lower()

            # EXIT

            if lower_command in ["exit", "quit"]:

                print("\nStudyBuddy: Goodbye! Happy Learning!")
                break

            # HELP

            elif lower_command == "help":

                print("\nAvailable Commands:")
                print("ask Python loops")
                print("teach Data Structures")
                print("explain DBMS")
                print("quiz Python")
                print("summarize Your notes here")
                print("exam Data Structures | Linked List")
                print('pdf "C:\\Users\\YourName\\Desktop\\notes.pdf"')
                print("clear")
                print("exit")

            # CLEAR HISTORY

            elif lower_command == "clear":

                print("\nStudyBuddy:", chatbot.clear_history())

            # TEACHER MODE

            elif lower_command.startswith("teach "):

                topic = command[6:].strip()

                print("\nStudyBuddy: Teacher Mode Activated!")

                response = teacher.teach(topic)

                print("\n", response)

            # EXPLAIN MODE

            elif lower_command.startswith("explain "):

                topic = command[8:].strip()

                response = chatbot.explain(topic)

                print("\nStudyBuddy:", response)

            # QUIZ MODE

            elif lower_command.startswith("quiz "):

                topic = command[5:].strip()

                run_quiz(topic)

            # NOTES SUMMARIZER

            elif lower_command.startswith("summarize "):

                notes = command[10:].strip()

                print("\nStudyBuddy: Summarizing notes...")

                response = notes_summarizer.summarize(notes)

                print("\n", response)

            # EXAM PREPARATION

            elif lower_command.startswith("exam "):

                details = command[5:].split("|", 1)

                if len(details) == 2:

                    subject = details[0].strip()
                    topic = details[1].strip()

                    print("\nStudyBuddy: Exam Preparation Activated!")

                    response = exam_preparation.prepare(
                        subject, topic
                    )

                    print("\n", response)

                else:

                    print("Example: exam Data Structures | Linked List")

            # PDF SUMMARIZER

            elif lower_command.startswith("pdf "):

                file_path = command[4:].strip().strip('"')

                print("\nStudyBuddy: Reading PDF...")

                response = pdf_summarizer.summarize(file_path)

                print("\n", response)

            # AI CHATBOT

            elif lower_command.startswith("ask "):

                question = command[4:].strip()

                response = chatbot.ask(question)

                print("\nStudyBuddy:", response)

            # DEFAULT CHATBOT

            else:

                response = chatbot.ask(command)

                print("\nStudyBuddy:", response)

        except KeyboardInterrupt:

            print("\nStudyBuddy: Goodbye! Happy Learning!")
            break

        except Exception as error:

            handle_error(error)


# =====================================
# START STUDYBUDDY
# =====================================

if __name__ == "__main__":
    main()