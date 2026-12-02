<<<<<<< HEAD
from textblob import TextBlob

print(f"Welcome to Sentiment Spy!")
name = input(f"Please enter your name: "). strip()
if not name:
    name = "Mystery Agent"

conversation_history = []

print(f"Hello Agent", name)
print(f"Type a sentence and I will annalyze your sentence with TextBlob and show you sentiment.")
print(f"Type reset, history, " f"or exit to quit. \n")

while True:
    user_input = input(f"--").strip()
    if not user_input:
        print(f"Please enter some text or valid comment.")
        continue
    if user_input.lower() == "exit":
        print(f"\n Exiting Sentimental Spy. Goodbye Agent", name)
        break
    elif user_input.lower() == "reset":
        conversation_history.clear()
        print(f"All conversation history cleared.")
        continue
    elif user_input.lower() == "history":
        if not conversation_history:
            print("No conversation history yet.")
        else:
            print("Conversation History: ")
            for idx, (text, polarity,  sentiment_type) in enumerate(conversation_history, start=1):
                if sentiment_type == "Postive":
                    emoji = "😊"
                elif sentiment_type == "Negative":
                    emoji = "😒"
                else:
                    emoji = "😭"

                print(f"{idx}. {emoji} {text}"
                    f"Polarity: {polarity:.2f}, {sentiment_type}")
        continue

    polarity = TextBlob(user_input).sentiment.polarity
    if polarity > 0.25:
        sentiment_type = "Positive"
        emoji = "😊"
    elif polarity < -0.25:
        sentiment_type = "Negative"
        emoji = "😒"
    else:
        emoji = "😭"

    conversation_history.append((user_input, polarity, sentiment_type))
    print(f"{emoji} {sentiment_type} sentiment detected "
          f"Polarity: {polarity:.2f}")
=======
from textblob import TextBlob

print(f"Welcome to Sentiment Spy!")
name = input(f"Please enter your name: "). strip()
if not name:
    name = "Mystery Agent"

conversation.history[]

print(f"Hello Agent", name)
print(f"Type a sentence and I will annalyze your sentence with TextBlob and show you sentiment.")
print(f"Type reset, history, " f"or exit to quit. \n")

while True:
    user_input = input(f"--").strip()
    if not user_input:
        print(f"Please enter some text or valid comment.")
        continue
    if user_input.lower() == "exit":
        print(f"\n Exiting Sentimental Spy. Goodbye Agent", name)
        break
    elif user_input.lower == "reset":
        conversation.history.clear()
        print(f"All conversation history cleared.")
        continue
>>>>>>> 06472c9a3197da3fb8fa878aba6709f8b81d5f19
