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
if "facts" in memory:
    for fact in memory["facts"]:
        messages.append({"role": "user", "content": fact})
while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("Goodbye, " + name + ".")
        break
    if user_input.lower() == "remember" or user_input.lower().startswith("remember "):
        fact = " ".join(user_input[9:].split())
        if not fact:
            print("Sweets: Please tell me what to remember.")
            continue
        if "facts" not in memory:
            memory["facts"] = []
        duplicate_found = False
        for stored_fact in memory["facts"]:
            if " ".join(stored_fact.split()).lower() == fact.lower():
                duplicate_found = True
                break
        if not duplicate_found:
            memory["facts"].append(fact)
            save_memory(memory)
            messages.append({"role": "user", "content": fact})
            print("Sweets: I'll remember that.")
        else:
            print("Sweets: I already remember that.") 
        continue
    if user_input.lower() == "memories":
        if "facts" in memory and memory["facts"]:
            for fact in memory["facts"]:
                print("- " + fact)
        else:
            print("Sweets: I don't have any stored memories yet.")
        continue
    if user_input.lower() == "forget" or user_input.lower().startswith("forget "):
        fact = " ".join(user_input[7:].split())
        if not fact:
            print("Sweets: Please tell me what to forget.")
            continue
        matching_fact = None
        if "facts" in memory:
            for stored_fact in memory["facts"]:
                if " ".join(stored_fact.split()).lower() == fact.lower():
                    matching_fact = stored_fact
                    break
        if matching_fact is not None:
            memory["facts"].remove(matching_fact)
            save_memory(memory)
            if {"role": "user", "content": matching_fact} in messages:
                messages.remove({"role": "user", "content": matching_fact})
            print("Sweets: I've forgotten that fact.")
        else:
            print("Sweets: I don't have that fact stored.")
        continue
    messages.append({"role": "user","content": user_input})
    response = ollama.chat(model=MODEL,messages=messages)
    assistant_reply = response["message"]["content"]
    print("Sweets: " + assistant_reply)
    messages.append({"role": "assistant","content": assistant_reply})
    