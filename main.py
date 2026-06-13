from dotenv import load_dotenv
import os

load_dotenv()

def main():
    print("Hello from langchain-learning!")

if __name__ == "__main__":
    main()
from dotenv import load_dotenv
import os

load_dotenv()

def main():
    print("Hello from langchain-learning!")
    print(os.environ.get("OPENAI_API_KEY"))

if __name__ == "__main__":
    main()