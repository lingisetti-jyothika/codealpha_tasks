# Function to get chatbot response based on user input
def chatbot_response(user_input):
    user_input = user_input.lower().strip()
    
    if "hello" in user_input or "hi" in user_input:
        return "Hi!"
    elif "how are you" in user_input:
        return "I'm fine, thanks!"
    elif "name" in user_input:
        return "I am a simple Python chatbot!"
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."

# Main loop
print("Chatbot: Hello! Ask me something (type 'bye' to exit):")

while True:
    user_text = input("You: ")
    
    # Get response from function
    response = chatbot_response(user_text)
    print("Chatbot:", response)
    
    # Exit loop if user says bye
    if "bye" in user_text.lower():
        break