from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

while True:

    message=input("User : ")

    if message != "bye":

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": message}
            ],
            max_tokens=50,
            temperature=0
        )

        print(f"AI : {response.choices[0].message.content}")

    else:
        print("AI : bye..")
        break