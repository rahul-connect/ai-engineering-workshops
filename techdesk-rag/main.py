# import os

# from dotenv import load_dotenv
# from openai import OpenAI

# load_dotenv()

# api_key = os.environ["GROQ_API_KEY"]
# base_url = os.environ["GROQ_BASE_URL"]
# model_name = os.environ["GROQ_MODEL_NAME"]

# client = OpenAI(
#     api_key=api_key,
#     base_url=base_url,
# )

# response = client.responses.create(
#     model=model_name,
#     instructions=(
#         "You are a technical support assistant for TechDesk. "
#         "If you do not know the answer to a question, say so."
#     ),
#     input="Can I request a refund after 45 days?",
# )

# print(response.output_text)

from rag import load_index, retrieve, generate_answer


def main() -> None:
    index = load_index()

    print("TechDesk AI Support Assistant")
    print("Type 'exit' to close the application.")

    while True:
        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            print("Thank you for using TechDesk Support.")
            break

        if not question:
            continue

        results = retrieve(
            question=question,
            index=index,
            top_k=3,
        )

        answer = generate_answer(
            question=question,
            results=results,
        )

        print(f"\nAssistant: {answer}")


if __name__ == "__main__":
    main()
