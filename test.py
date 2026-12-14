import ollama

messages = []
print("Personal AI Chatbot")
print("Type 'exit' to stop the chatbot.\n")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Chatbot: GoodBye!")
        break
    messages.append({
        "role" : "user",
        "content" : user_input
    })
    response = ollama.chat(
        model="llama3.2",
        messages=messages
    )

    ai_reply = response["message"]["content"]
    print("Chatbot:", ai_reply)
    messages.append({
        "role" : "assistant",
        "content" : ai_reply
    })