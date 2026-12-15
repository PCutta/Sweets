import ollama
import json

MODEL = "llama3.2:3b"
MEMORY_FILE = "memory.json"
def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)
        
def load_memory():
    try:
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
memory = load_memory()
        
SYSTEM_PROMPT = (
    "You are Sweets, a personal AI assistant. "
    "You are helpful, friendly, playful, and knowledgeable. "
    "Explain concepts clearly and admit when you are uncertain. "
    "Do not invent information."
)
if "name" in memory:
    name = memory["name"]
    print("Welcome back, " + name + "!")
else:
    print("Hello! My name is Sweets.")
    name = input("What is your name? ")
    memory["name"] = name
    save_memory(memory)
    print("Nice to meet you, " + name + ".")
if "age" in memory:
    age = memory["age"]
else:
    age = input("How old are you? ")
    memory["age"] = age
    save_memory(memory)
messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "My name is " + name + ". I am " + str(age) + " years old."}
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
    