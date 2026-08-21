import random

knowledge_base = {
    "python": "Python is a high-level programming language created by Guido van Rossum in 1991.",
    "nlp": "NLP means Natural Language Processing. It helps computers understand, process, and generate human language.",
    "machine learning": "Machine learning is a branch of AI that allows computers to learn patterns from data and make predictions.",
    "deep learning": "Deep learning is a type of machine learning that uses artificial neural networks with multiple layers.",
    "ai": "AI stands for Artificial Intelligence. It enables computers and machines to perform tasks that normally require human intelligence.",
    "data science": "Data science is the field of collecting, analyzing, and interpreting data to discover useful information.",
    "computer": "A computer is an electronic device that processes data and performs calculations according to instructions.",
    "algorithm": "An algorithm is a step-by-step procedure used to solve a problem or complete a task.",
    "programming": "Programming is the process of writing instructions that tell a computer how to perform a task.",
    "database": "A database is an organized collection of information that can be stored, accessed, and managed electronically.",
    "python libraries": "Python libraries are collections of reusable code that provide functions and tools for different programming tasks.",
    "software": "Software is a collection of programs and instructions that tell a computer how to perform tasks.",
    "hardware": "Hardware refers to the physical components of a computer, such as the CPU, RAM, keyboard, and storage.",
    "cpu": "CPU stands for Central Processing Unit. It is the main processor responsible for executing instructions in a computer.",
    "ram": "RAM stands for Random Access Memory. It temporarily stores data and programs that a computer is currently using.",
    "Imran Khan": "Imran Khan is a Pakistani former international cricketer and former captain of Pakistan's cricket team. He led Pakistan to victory in the 1992 Cricket World Cup."}

greetings = ["hello", "hi", "hey", "sup", "what's up"]
greeting_replies = ["Hi there", "Hello", "Hey, how can I help you?"]
farewells = ["bye", "goodbye", "exit", "quit"]

def get_response(user_input):
    user_input = user_input.lower()
    for word in greetings:
        if word in user_input:
            return random.choice(greeting_replies)        
    if "thank" in user_input:
        return "You are welcome"
    for keys in knowledge_base:
        if keys.lower() in user_input:   # <-- CHANGE THIS LINE
            return knowledge_base[keys]
    return "Sorry, I don't know about that yet"
def main():
    print("=" * 50)
    print("Simple Chatbot - type'bye'to exit")
    print("=" * 50)
    while True:
        user_input = input("you: ").strip()
        if not user_input:
            continue

        if any(word in user_input.lower() for word in farewells):
            print("Bot: Goodbye, take care")
            break
        response = get_response(user_input)
        print("Bot:", response)
if __name__ == "__main__":
    main()