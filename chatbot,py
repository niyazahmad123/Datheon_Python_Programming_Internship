
import json
import re

# Load FAQ data
try:
    with open("sample_faq.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    greetings = data["greetings"]
    faqs = data["faqs"]

except (FileNotFoundError, json.JSONDecodeError, KeyError):
    print("Error: FAQ file is missing or contains invalid data.")
    raise SystemExit

last_response = ""

# Common words to ignore during keyword matching
stop_words = {
    "what", "is", "the", "a", "an", "how", "do", "i",
    "to", "my", "your", "when", "will", "are", "of",
    "and", "me", "can", "you", "please", "for", "about"
}


# Extract keywords using regular expressions
def extract_keywords(text):
    words = re.findall(r"[a-z]+", text.lower())
    return set(words) - stop_words


# Generate chatbot response
def get_response(user_input):
    global last_response

    message = user_input.lower().strip()

    # Exit commands
    if re.fullmatch(r"(bye|exit|quit)", message):
        return "EXIT"

    # Repeat previous response
    if message in ["repeat", "say again", "repeat that"]:
        if last_response:
            return last_response
        return "There is no previous response to repeat."

    # Greeting detection
    if message in greetings:
        last_response = (
            "Hello! Welcome to the Datheon Assistant. "
            "How can I help you?"
        )
        return last_response

    # Thank-you response
    if re.search(r"\b(thanks|thank you)\b", message):
        last_response = (
            "You're welcome! Is there anything else I can help with?"
        )
        return last_response

    # Extract user keywords
    user_keywords = extract_keywords(message)

    matched_answers = []

    # Compare user input with FAQ questions
    for faq in faqs:
        question_keywords = extract_keywords(faq["question"])

        if not question_keywords:
            continue

        matched_words = user_keywords.intersection(question_keywords)
        score = len(matched_words) / len(question_keywords)

        if score >= 0.35:
            matched_answers.append((score, faq["answer"]))

    # Select the best matching answer
    if matched_answers:
        matched_answers.sort(key=lambda item: item[0], reverse=True)

        last_response = matched_answers[0][1]
        return last_response

    # Fallback response
    last_response = (
        "Sorry, I didn't understand that question. "
        "You can ask about business hours, project submission, "
        "or certificate details."
    )

    return last_response


# Start chatbot
print("=" * 50)
print("       DATHEON INTERACTIVE CHATBOT")
print("=" * 50)

print("Bot: Hello! Welcome to the Datheon Assistant.")
print("Bot: Ask me about business hours, projects or certificates.")
print("Bot: Type 'bye', 'exit' or 'quit' to leave.")

# Main conversation loop
while True:
    try:
        user_input = input("\nYou: ").strip()

        if not user_input:
            print("Bot: Please enter a question.")
            continue

        response = get_response(user_input)

        if response == "EXIT":
            print("Bot: Thank you for chatting. Goodbye!")
            break

        print("Bot:", response)

    except (KeyboardInterrupt, EOFError):
        print("\nBot: Chat session ended. Goodbye!")
        break
