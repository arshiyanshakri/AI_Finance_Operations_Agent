import os
from agent import run_agent

def main():
    print("\nWelcome! I am your AI Finance Assistant.")

    print("\nI can help you with:")
    print("1. Retrieve overdue invoices")
    print("2. Check customer balances")
    print("3. Summarize outstanding payments")
    print("4. Draft payment reminders")

    print("\nType 'exit' or 'quit' to end the conversation.")

    while True:
        try:
            user_query = input("\nYou: ").strip()

            if user_query.lower() in ["exit", "quit"]:
                print("\nFinance Agent: Goodbye!")
                break

            if not user_query:
                print("Please enter a valid question.")
                continue

            print("\nProcessing your request...")

            response = run_agent(user_query)

            print("\nFinance Agent:")
            print(response)

        except (KeyboardInterrupt, EOFError):
            print("\nFinance Agent: Goodbye!")
            break

        except Exception as e:
            print(f"\nAn error occurred: {e}")


if __name__ == "__main__":
    main()