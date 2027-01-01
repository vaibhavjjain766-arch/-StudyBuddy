import json
import os

from app.chatbot import chatbot
from app.teacher import Teacher
from app.notes import notes_summarizer
from app.exam import exam_preparation
from app.pdf_summarizer import pdf_summarizer
from app.rag import answer_from_notes


# ==========================================
# STUDYBUDDY AI - PROFESSIONAL TERMINAL UI
# ==========================================

class Colors:

    RESET = "\033[0m"
    BOLD = "\033[1m"

    PURPLE = "\033[95m"
    CYAN = "\033[96m"
    BLUE = "\033[94m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    WHITE = "\033[97m"
    GRAY = "\033[90m"


teacher = Teacher()


# ==========================================
# DISPLAY HELPERS
# ==========================================

def line():

    print(
        Colors.PURPLE
        + "═" * 48
        + Colors.RESET
    )


def display_banner():

    os.system("")

    print("\n")

    print(Colors.PURPLE + Colors.BOLD)

    print("╔══════════════════════════════════════════════╗")
    print("║                                              ║")
    print("║             STUDYBUDDY AI                    ║")
    print("║                                              ║")
    print("║          YOUR PERSONAL AI TUTOR              ║")
    print("║                                              ║")
    print("║          Learn  •  Practice  •  Grow         ║")
    print("║                                              ║")
    print("╚══════════════════════════════════════════════╝")

    print(Colors.RESET)


def display_menu():

    print(
        Colors.CYAN + Colors.BOLD
        + "\n              MAIN MENU"
        + Colors.RESET
    )

    line()

    features = [
        "AI Chatbot",
        "Teacher Mode",
        "Explain Mode",
        "Quiz Mode",
        "Notes Summarizer",
        "Ask Questions from Study Notes (RAG)",
        "Exam Preparation",
        "PDF Summarizer",
        "Clear Conversation History",
        "Exit"
    ]

    for index, feature in enumerate(features, start=1):

        print(
            Colors.WHITE
            + f"  {index:02d}."
            + Colors.GREEN
            + f"  {feature}"
            + Colors.RESET
        )

    line()


def display_commands():

    print(
        Colors.YELLOW + Colors.BOLD
        + "\n              AVAILABLE COMMANDS"
        + Colors.RESET
    )

    commands = [
        "ask <question>",
        "teach <topic>",
        "explain <topic>",
        "quiz <topic>",
        "summarize <notes>",
        "notes <question>",
        "exam <subject> | <topic>",
        'pdf "<file path>"',
        "clear",
        "help",
        "exit"
    ]

    for command in commands:

        print(
            Colors.CYAN
            + "  > "
            + Colors.WHITE
            + command
            + Colors.RESET
        )


def display_response(response):

    print()

    line()

    print(
        Colors.GREEN + Colors.BOLD
        + "  STUDYBUDDY AI RESPONSE"
        + Colors.RESET
    )

    line()

    print(
        Colors.WHITE
        + str(response)
        + Colors.RESET
    )

    line()


def display_error(error):

    print(
        Colors.RED
        + "\n  [ERROR] Something went wrong."
        + Colors.RESET
    )

    print(
        Colors.YELLOW
        + "  Details: "
        + str(error)
        + Colors.RESET
    )

    print(
        Colors.CYAN
        + "  Please try again."
        + Colors.RESET
    )


# ==========================================
# QUIZ MODE
# ==========================================

def run_quiz(topic):

    try:

        print(
            Colors.YELLOW
            + "\n  Preparing your quiz..."
            + Colors.RESET
        )

        result = chatbot.generate_quiz(topic)

        if isinstance(result, str):

            try:

                result = json.loads(result)

            except json.JSONDecodeError:

                print(result)
                return

        questions = result.get("questions", [])

        if not questions:

            print(
                Colors.RED
                + "No questions generated."
                + Colors.RESET
            )

            return

        score = 0

        total = len(questions)

        print()

        line()

        print(
            Colors.PURPLE + Colors.BOLD
            + "             STUDYBUDDY QUIZ"
            + Colors.RESET
        )

        print(
            Colors.CYAN
            + f"             Topic: {topic}"
            + Colors.RESET
        )

        line()

        for index, question in enumerate(questions, start=1):

            print(
                Colors.YELLOW + Colors.BOLD
                + f"\n  QUESTION {index}/{total}"
                + Colors.RESET
            )

            print(
                Colors.WHITE
                + question["question"]
                + Colors.RESET
            )

            for key, value in question["options"].items():

                print(
                    Colors.CYAN
                    + f"    {key}. "
                    + Colors.WHITE
                    + value
                    + Colors.RESET
                )

            while True:

                answer = input(
                    Colors.GREEN
                    + "\n  Your Answer (A/B/C/D): "
                    + Colors.RESET
                ).strip().upper()

                if answer in ["A", "B", "C", "D"]:
                    break

                print("  Please enter A, B, C or D.")

            correct = question["answer"].upper()

            if answer == correct:

                print(
                    Colors.GREEN
                    + "  Correct Answer!"
                    + Colors.RESET
                )

                score += 1

            else:

                print(
                    Colors.RED
                    + "  Incorrect Answer!"
                    + Colors.RESET
                )

                print("  Correct Answer:", correct)

            print(
                Colors.GRAY
                + "  Explanation: "
                + question["explanation"]
                + Colors.RESET
            )

        print("\n")

        line()

        print(
            Colors.PURPLE + Colors.BOLD
            + "              QUIZ COMPLETED"
            + Colors.RESET
        )

        print(
            Colors.GREEN + Colors.BOLD
            + f"\n              FINAL SCORE: {score}/{total}"
            + Colors.RESET
        )

        percentage = (score / total) * 100

        print(
            Colors.CYAN
            + f"              RESULT: {percentage:.1f}%"
            + Colors.RESET
        )

        line()

    except Exception as error:

        display_error(error)


# ==========================================
# MAIN APPLICATION
# ==========================================

def main():

    display_banner()

    print(
        Colors.GREEN + Colors.BOLD
        + "\n  Welcome to StudyBuddy!"
        + Colors.RESET
    )

    print(
        Colors.GRAY
        + "  Your learning journey starts here."
        + Colors.RESET
    )

    display_menu()

    display_commands()

    while True:

        try:

            command = input(
                Colors.CYAN
                + "\n  You: "
                + Colors.RESET
            ).strip()

            if not command:

                print("  Please enter a command.")
                continue

            lower_command = command.lower()

            # EXIT

            if lower_command in ["exit", "quit"]:

                print(
                    Colors.PURPLE + Colors.BOLD
                    + "\n  Thank you for learning with StudyBuddy!"
                    + Colors.RESET
                )

                print(
                    Colors.GREEN
                    + "  Goodbye! Happy Learning!"
                    + Colors.RESET
                )

                break

            # HELP

            elif lower_command == "help":

                display_commands()

            # CLEAR HISTORY

            elif lower_command == "clear":

                print(
                    Colors.GREEN
                    + "\n  "
                    + str(chatbot.clear_history())
                    + Colors.RESET
                )

            # TEACHER MODE

            elif lower_command.startswith("teach "):

                topic = command[6:].strip()

                print(
                    Colors.YELLOW
                    + "\n  Teacher Mode Activated!"
                    + Colors.RESET
                )

                response = teacher.teach(topic)

                display_response(response)

            # EXPLAIN MODE

            elif lower_command.startswith("explain "):

                topic = command[8:].strip()

                print(
                    Colors.YELLOW
                    + "\n  Explain Mode Activated!"
                    + Colors.RESET
                )

                response = chatbot.explain(topic)

                display_response(response)

            # QUIZ MODE

            elif lower_command.startswith("quiz "):

                topic = command[5:].strip()

                run_quiz(topic)

            # NOTES SUMMARIZER

            elif lower_command.startswith("summarize "):

                notes = command[10:].strip()

                print(
                    Colors.YELLOW
                    + "\n  Summarizing your notes..."
                    + Colors.RESET
                )

                response = notes_summarizer.summarize(notes)

                display_response(response)

            # RAG - ASK QUESTIONS FROM STUDY NOTES

            elif lower_command.startswith("notes "):

                question = command[6:].strip()

                if not question:

                    print(
                        Colors.RED
                        + "  Please enter a question."
                        + Colors.RESET
                    )

                    continue

                print(
                    Colors.YELLOW
                    + "\n  Searching your study notes..."
                    + Colors.RESET
                )

                response = answer_from_notes(question)

                display_response(response)

            # EXAM PREPARATION

            elif lower_command.startswith("exam "):

                details = command[5:].split("|", 1)

                if len(details) == 2:

                    subject = details[0].strip()

                    topic = details[1].strip()

                    print(
                        Colors.YELLOW
                        + "\n  Exam Preparation Activated!"
                        + Colors.RESET
                    )

                    response = exam_preparation.prepare(
                        subject, topic
                    )

                    display_response(response)

                else:

                    print(
                        Colors.RED
                        + "  Example: exam Data Structures | Linked List"
                        + Colors.RESET
                    )

            # PDF SUMMARIZER

            elif lower_command.startswith("pdf "):

                file_path = command[4:].strip().strip('"')

                print(
                    Colors.YELLOW
                    + "\n  Reading PDF..."
                    + Colors.RESET
                )

                response = pdf_summarizer.summarize(file_path)

                display_response(response)

            # AI CHATBOT

            elif lower_command.startswith("ask "):

                question = command[4:].strip()

                response = chatbot.ask(question)

                display_response(response)

            # DEFAULT CHATBOT

            else:

                response = chatbot.ask(command)

                display_response(response)

        except KeyboardInterrupt:

            print(
                Colors.GREEN
                + "\n  Goodbye! Happy Learning!"
                + Colors.RESET
            )

            break

        except Exception as error:

            display_error(error)


# ==========================================
# START STUDYBUDDY
# ==========================================

if __name__ == "__main__":

    main()