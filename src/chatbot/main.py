import argparse

from chatbot.core.session import Session
from chatbot.core.tutor import Tutor
from chatbot.dashboard import create_dashboard_app


def run_cli_chatbot() -> None:
    print("Welcome to the Mandarin Traditional Chatbot!")

    session = Session(user_id="cli-user")
    session.initiate()
    tutor = Tutor()

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Ending session. Goodbye!")
            session.end()
            break

        response = tutor.provide_feedback(user_input)
        print(f"Tutor: {response}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Mandarin Traditional Chatbot")
    parser.add_argument(
        "--mode",
        choices=["cli", "dashboard"],
        default="dashboard",
        help="Run CLI chatbot or admin dashboard UI",
    )
    parser.add_argument("--host", default="127.0.0.1", help="Dashboard host")
    parser.add_argument("--port", type=int, default=5000, help="Dashboard port")
    args = parser.parse_args()

    if args.mode == "cli":
        run_cli_chatbot()
        return

    app = create_dashboard_app()
    app.run(host=args.host, port=args.port, debug=False)


if __name__ == "__main__":
    main()