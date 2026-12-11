
import os
import base64
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ELEVENLABS_API_KEY")

HEADERS = {"xi-api-key": API_KEY}

ASSETS = Path("assets")
ASSETS.mkdir(exist_ok=True)

VOICE_DESCRIPTION = (
    "An energetic, expressive androgynous cartoon voice. "
    "Speaks at a brisk, fast pace with clear pronunciation, "
    "playful curiosity, and lively enthusiasm."
)

# Generate voice preview

url = "https://api.elevenlabs.io/v1/text-to-voice/design"

payload = {
    "model_id": "eleven_multilingual_ttv_v2",
    "voice_description": VOICE_DESCRIPTION,
    "text": (
        "Hello, I'm Pip. I love building things, testing new ideas, "
        "and figuring out how everything works. I usually have several "
        "projects underway, and I'm always excited to share what I'm "
        "making. Let's get started!"
    )
}

response = requests.post(url, headers=HEADERS, json=payload)
preview = response.json()["previews"][0]
generated_voice_id = preview["generated_voice_id"]

# Save preview audio
preview_audio = base64.b64decode(preview["audio_base_64"])
with open(ASSETS / "voice_preview.mp3", "wb") as f:
    f.write(preview_audio)

print("Voice preview complete and saved")



# Create permanent voice

url = "https://api.elevenlabs.io/v1/text-to-voice"

payload = {
    "voice_name": "My Designed Voice",
    "voice_description": VOICE_DESCRIPTION,
    "generated_voice_id": generated_voice_id
}

response = requests.post(url, headers=HEADERS, json=payload)
voice_id = response.json()["voice_id"]
print("Voice ID:", voice_id)


# Speech-to-Speech conversion

url = f"https://api.elevenlabs.io/v1/voice-changer/{voice_id}"

with open(ASSETS / "speech.mp3", "rb") as audio_file:
    response = requests.post(
        url,
        headers=HEADERS,
        data="eleven_multilingual_sts_v2",
        files={"audio": ("speech.mp3", audio_file, "audio/mpeg")},
        params={"output_format": "mp3_44100_128"}
    )

with open(ASSETS / "converted_speech.mp3", "wb") as f:
    f.write(response.content)
print("Speech-to-Speech conversion complete and saved")