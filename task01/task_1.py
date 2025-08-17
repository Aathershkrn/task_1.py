def chatbot_response(user_input):
    user_input = user_input.lower()
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "your name" in user_input:
        return "I'm a simple chatbot."
    elif "how are you" in user_input:
        return "I'm just a program, but I'm doing well!"
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a nice day!"
    else:
        return "Sorry, I didn't understand that. Can you please rephrase?"

if __name__ == "__main__":
    print("Chatbot: Hello! Type 'bye' or 'exit' to end the chat.")
    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print("Chatbot:", response)
        if "bye" in user_input.lower() or "exit" in user_input.lower():
            break