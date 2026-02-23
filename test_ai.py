from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

response = client.responses.create(
    model="gpt-4.1-mini",
    input=[
        {"role": "system", "content": "You are a real estate assistant."},
        {"role": "user", "content": "Do you have 2BHK under 1 crore?"}
    ],
    max_output_tokens=150
)

print(response.output[0].content[0].text)