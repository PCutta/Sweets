print("Hello! My name is Sweets.")
name = input("What is your name? ")
print("Nice to meet you, " + name + ".")

while True:
    mood = input("How are you feeling today? ")
    mood = mood.strip().lower()

    if mood == "exit":
        print("Goodbye, " + name + ".")
        break
    elif mood == "good":
        print("I'm glad to hear that!")
    elif mood == "bad":
        print("I'm sorry to hear that.")
    else:
        print("I'm not sure how to respond to that.")