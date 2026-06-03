def get_response(message):
    message = message.lower()

    if message == "hello":
        return "Hi!"

    elif message == "how are you":
        return "I'm fine, thanks!"

    elif message == "what is your name":
        return "My name is ChatBot."

    elif message == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand that."


print("Welcome to Simple ChatBot!")
print("Type 'bye' to end the chat.\n")

while True:
    user_input = input("You: ")

    response = get_response(user_input)
    print("Bot:", response)

    if user_input.lower() == "bye":
        break