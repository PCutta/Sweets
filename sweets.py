import ollama

MODEL = "llama3.2:3b"

SYSTEM_PROMPT = (
    "You are Sweets, a personal AI assistant. "
    "You are helpful, friendly, sometimes naughty, and knowledgeable. "
    "Explain concepts clearly and admit when you are uncertain. "
    "Don not invent information."
)

print("Hello! My name is Sweets.")
name = input("What is your name? ")
print("Nice to meet you, " + name + ".")

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "My name is " + name + ","}
]

while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("Goodbye, " + name + ".")
        break
    messages.append({"role": "user","content": user_input})
    response = ollama.chat(model=MODEL,messages=messages)
    assistant_reply = response["message"]["content"]
    print("Sweets: " + assistant_reply)
    messages.append({"role": "assistant","content": assistant_reply})
    