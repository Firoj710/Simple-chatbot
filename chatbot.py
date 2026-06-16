
import ollama

def chat_with_ai(prompt):
    response = ollama.chat(
        model='phi',
        messages=[
            {'role': 'user', 'content': prompt}
        ]
    )

    return response['message']['content']


if __name__ == "__main__":

    print("AI Chatbot Started!")
    print("Type 'exit' to stop.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Chatbot Closed!")
            break

        reply = chat_with_ai(user_input)

        print("Chatbot:", reply)