
import os
import time
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("Error: API key not found. Check your .env file.")
    exit()

# Connect to Groq
client = Groq(api_key=api_key)


# Function to summarize text
def summarize(text):

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "user",
                    "content": f"""
                    Summarize the following text
                    in exactly 3 clear bullet points:

                    {text}
                    """
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Sorry, something went wrong: {e}"


# Main program
print("Welcome to AI Text Summarizer!")

while True:

    file_path = input(
        "\nEnter text file path (or type quit): "
    )

    if file_path.lower() == "quit":
        print("Thank you for using AI Text Summarizer!")
        break

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

        if not text.strip():
            print("Error: File is empty.")
            continue

        print("\nGenerating summary...")

        summary = summarize(text)

        print("\nYour Summary:")
        print(summary)

        time.sleep(1)

    except FileNotFoundError:
        print("Error: File not found. Check the file path.")

    except Exception as e:
        print("Error:", e)

