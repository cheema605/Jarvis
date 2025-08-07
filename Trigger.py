import re
from typing import List, Dict, Any

def filter_prompt(prompt: str) -> List[Dict[str, Any]]:
    """
    Analyzes prompt and returns a list of detected functions with placeholder parameters.

    Each function's parameters are in the format expected by downstream workflows,
    with dummy values pre-filled.
    """
    prompt = prompt.lower().strip()
    functions = []

    # --- EMAIL DETECTION ---
    if "send email" in prompt or "email" in prompt:
        functions.append({
            "function": "send_email",
            "params": {
                "to": "example@example.com",
                "subject": "Placeholder subject",
                "body": "Placeholder body"
            }
        })

    # --- ALARM DETECTION ---
    if "set an alarm" in prompt or "alarm" in prompt:
        functions.append({
            "function": "set_alarm",
            "params": {
                "time": "07:00 AM"  # Dummy time
            }
        })

    # --- WEATHER CHECK ---
    if "weather" in prompt:
        functions.append({
            "function": "check_weather",
            "params": {
                "location": "New York"
            }
        })

    # --- SET REMINDER ---
    if "remind" in prompt or "reminder" in prompt:
        functions.append({
            "function": "set_reminder",
            "params": {
                "note": "Sample reminder",
                "time": "09:00 AM"
            }
        })

    # --- PLAY MUSIC ---
    if "play music" in prompt or "play a song" in prompt:
        functions.append({
            "function": "play_music",
            "params": {
                "song_name": "Sample Song",
                "artist": "Sample Artist"
            }
        })

    # --- GOOGLE SEARCH ---
    if "search" in prompt or "google" in prompt:
        functions.append({
            "function": "google_search",
            "params": {
                "query": "Sample search query"
            }
        })

    return functions
