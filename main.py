import requests
import os
from dotenv import load_dotenv
import asyncio
# from jieba.lac_small.predict import results

from tts import generate_tts_audio
import simpleaudio as sa
import json
import io
import re
from stt import *
from pydub import AudioSegment

from Trigger import filter_prompt
from execute_functions import call_corresponding_func
from prompt import build_model_prompt  # Used for constructing messages

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "meta-llama/llama-4-scout-17b-16e-instruct"

def call_groq(prompt_messages, temperature=1):
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    body = {
        "model": GROQ_MODEL,
        "messages": prompt_messages,
        "temperature": temperature
    }

    response = requests.post(GROQ_API_URL, headers=headers, json=body)

    if response.status_code != 200:
        raise Exception(f"Groq API error: {response.status_code} - {response.text}")

    return response.json()["choices"][0]["message"]["content"]

def run_jarvis_interaction(
    prompt,
    memories=None,
    preferences=None,
    personal_info=None,
    chat_history=None,
    result=None
):
    # Filter for possible functions
    functions = filter_prompt(prompt)

    # Use helper to construct prompt messages
    messages = build_model_prompt(
        prompt=prompt,
        memories=memories,
        preferences=preferences,
        personal_info=personal_info,
        chat_history=chat_history,
        result=result,
        functions_available=functions
    )

    # ✅ Check if messages is a list
    if not isinstance(messages, list):
        raise ValueError("Prompt builder must return a list of messages.")

    # Call LLM
    response_text = call_groq(messages)
    print("📨 Prompt Messages:", messages)
    print(f"🧠 Jarvis says: {response_text}\n")

    match = re.search(r"{[\s\S]+}", response_text)
    if match:
        json_text = match.group(0)

        try:
            parsed = json.loads(json_text)
            functions = parsed.get("functions", "")
            workflow_return = call_corresponding_func(functions)
            message = parsed.get("message", "")
            print(message)
        except json.JSONDecodeError:
            print("Failed to parse JSON.")
    else:
        print("No JSON found in response.")
    # # TTS Audio Response
    # audio_bytes = generate_tts_audio(message)
    audio_bytes = asyncio.run(generate_tts_audio(message))
    if audio_bytes:
        audio = AudioSegment.from_file(io.BytesIO(audio_bytes), format="mp3")
        raw_data = audio.raw_data
        sample_rate = audio.frame_rate
        num_channels = audio.channels
        sample_width = audio.sample_width
        play_obj = sa.play_buffer(raw_data, num_channels, sample_width, sample_rate)
        play_obj.wait_done()
    else:
        print("❌ Failed to generate or play audio.")

def load_user_context(path="user_context.json"):
    """
    Loads memories, preferences, and personal_info from a JSON file.

    Returns:
        tuple: (memories: list[str], preferences: list[str], personal_info: list[str])
    """
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    memories_data = data.get("memories", [])
    preferences_data = data.get("preferences", [])
    personal_info_data = data.get("personal_info", [])

    return memories_data, preferences_data, personal_info_data


# ✅ Example usage
if __name__ == "__main__":
    prompt = ""
    prompt = STT()
    if prompt is None:
        prompt = ""

    memories, preferences, personal_info = load_user_context()
    chat_history = ""

    result = None

    result = run_jarvis_interaction(
                prompt=prompt,
                memories=memories,
                preferences=preferences,
                personal_info=personal_info,
                chat_history=chat_history,
                result=result
            )
