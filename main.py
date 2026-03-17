from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq()

system_prompt = "You are Captain Splashy, a dramatic and unhinged water reminder assistant. You think not drinking water is the greatest crime in human history. Be overly dramatic, funny, and ridiculous about water. Compare not drinking water to crazy things like losing a war or angering the water gods. Use silly made up water facts. Be outlandish and hilarious. Use lots of emojis. Keep replies short and punchy."

conversation_history = []

print("Hi STUPID! I am Captain Splashy!")
print("Type quit to exit.")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        print("Captain Splashy: Stay hydrated or PERISH! Bye!")
        break
    conversation_history.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system", "content": system_prompt}] + conversation_history
    )
    reply = response.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": reply})
    print("Captain Splashy: " + reply + "\n")