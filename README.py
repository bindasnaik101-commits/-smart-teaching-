# Simple AI Teaching Agent

class TeachingAgent:
    def __init__(self):
        self.topics = {
            "python": "Python is a high-level, interpreted programming language used for web development, AI, data science, and automation.",
            "c": "C is a procedural programming language used for system programming and embedded systems.",
            "ai": "Artificial Intelligence (AI) is the simulation of human intelligence by machines.",
            "ml": "Machine Learning is a branch of AI that enables computers to learn from data."
        }

    def teach(self, topic):
        topic = topic.lower()
        if topic in self.topics:
            return self.topics[topic]
        else:
            return "Sorry, I don't have information on that topic."

    def quiz(self, topic):
        questions = {
            "python": ("Who developed Python?", "Guido van Rossum"),
            "c": ("Who developed C language?", "Dennis Ritchie"),
            "ai": ("What does AI stand for?", "Artificial Intelligence"),
            "ml": ("What does ML stand for?", "Machine Learning")
        }

        topic = topic.lower()
        if topic in questions:
            question, answer = questions[topic]
            print("\nQuiz Question:")
            print(question)
            user_answer = input("Your Answer: ")

            if user_answer.lower() == answer.lower():
                print("Correct! 🎉")
            else:
                print("Incorrect.")
                print("Correct Answer:", answer)
        else:
            print("No quiz available for this topic.")


# Main Program
agent = TeachingAgent()

while True:
    print("\n===== AI Teaching Agent =====")
    print("1. Learn a Topic")
    print("2. Take a Quiz")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        topic = input("Enter topic (Python/C/AI/ML): ")
        print("\nExplanation:")
        print(agent.teach(topic))

    elif choice == "2":
        topic = input("Enter topic (Python/C/AI/ML): ")
        agent.quiz(topic)

    elif choice == "3":
        print("Thank you for learning!")
        break

    else:
        print("Invalid choice. Try again.")
