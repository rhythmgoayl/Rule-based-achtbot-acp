import random

# chatbot memory
user_name = ""

# responses
greetings = ["Hello!", "Hi there!", "Hey!"]
how_are_you = ["I'm doing well!", "All good here!", "I'm fine, thanks!"]
fallback = ["I don't understand.", "Can you say that another way?", "Hmm... interesting."]

print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    # greeting
    if "hi" in user or "hello" in user:
        print("Chatbot:", random.choice(greetings))

    # how are you
    elif "how are you" in user:
        print("Chatbot:", random.choice(how_are_you))

    # name memory
    elif "my name is" in user:
        user_name = user.replace("my name is", "").strip().capitalize()
        print(f"Chatbot: Nice to meet you, {user_name}!")

    # ask name
    elif "what is my name" in user:
        if user_name:
            print(f"Chatbot: Your name is {user_name}.")
        else:
            print("Chatbot: I don't know your name yet.")

    # goodbye
    elif "bye" in user:
        print("Chatbot: Goodbye!")
        break

    # fallback
    else:
        print("Chatbot:", random.choice(fallback))