from groq.types.chat import ChatCompletionMessageParam

from assistant import get_response, SYSTEM_PROMPT



def main():
    print("Welcome to Nova Electronics!")
    print("Type 'exit' to end the conversation.\n")

    messages: list[ChatCompletionMessageParam] = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        },
    ]

    while True:
        user_message = input("\nYou: ").strip()

        if user_message.lower() == "exit":
            print("Thank you for visiting Nova Electronics!")
            break

        if not user_message:
            continue

        answer = get_response(
            user_message,
            messages,
        )

        print(f"\nNova Assistant: {answer}")


# def main():
#     print("Welcome to Nova Electronics!")

#     user_message = input("You: ")

#     answer = get_response(user_message)

#     print(f"\nNova Assistant: {answer}")


if __name__ == "__main__":
    main()
