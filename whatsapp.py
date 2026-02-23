from fastapi import FastAPI, Form
from fastapi.responses import PlainTextResponse
from openai import OpenAI


app = FastAPI()
client = OpenAI()

@app.post("/whatsapp", response_class=PlainTextResponse)
async def whatsapp_reply(Body: str = Form(...)):

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=Body,
        max_output_tokens=100
    )

    return response.output_text