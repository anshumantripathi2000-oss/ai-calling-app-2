import os
from fastapi import FastAPI, Request
from twilio.twiml.voice_response import VoiceResponse
from openai import OpenAI

# Initialize FastAPI app
app = FastAPI()

# Initialize OpenAI client (key will come from Railway env vars)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.get("/")
def health_check():
    return {"status": "AI Calling App running"}

@app.post("/voice")
async def voice(request: Request):
    response = VoiceResponse()

    ai_reply = "Hello, this is an AI call from Trinket Bling. We would like to discuss a distributor opportunity with you."

    response.say(ai_reply, voice="alice")
    response.hangup()

    return str(response)
