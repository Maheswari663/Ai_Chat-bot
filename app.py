# chatbot.py

def respond_to_user(message):
    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! Ela unnaru?"
    elif "name" in message:
        return "Nenu oka simple AI agent ni, Python lo raayabadindhi."
    elif "bye" in message:
        return "Bye! Malli kaluddaam."
    elif "love" in message:
        return "Awww... Nenu kuda mimmalni ishtapadutunna 😄"
    elif "name" in message:
        return "Na peru ChatBuddy – simple AI bot."
    elif "bye" in message:
        return "Bye! Malli kaluddam."
    elif "love" in message:
        return "Nenu kuda mimmalni ishtapadutunna ❤️"
    elif "food" in message:
        return "Naku biryani ante chaala istam 😋"
    elif "age" in message:
        return "Nenu AI ni, age ledu 😅"
    elif "help" in message:
        return "Nenu miku chat lo help chestha, adagandi."
    elif "weather" in message:
        return "Sorry, nenu real-time weather cheppalenu ippatiki"
    else:
        return "Sorry, nenu adi ardham chesukoledu. Inko question cheppandi."

# Main program
print("AI Bot: Hi! Nannu edaina adagandi ('bye' ani type cheyyandi exit ki).")

while True:
    user_input = input("You: ")
    if user_input.lower() == "bye":
        print("AI Bot: Bye! Mimmalni chala kalavadaniki santosham.")
        break
    response = respond_to_user(user_input)
    print("AI Bot:", response)
