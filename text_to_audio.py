import os
from elevenlabs import VoiceSettings
from elevenlabs.client import ElevenLabs
from config import ELEVENLABS_API_KEY

elevenlabs = ElevenLabs(api_key=ELEVENLABS_API_KEY)

def text_to_speech_file(text: str, folder: str) -> str:
    response = elevenlabs.text_to_speech.convert(
        voice_id="pNInz6obpgDQGcFmaJgB",
        output_format="mp3_22050_32",
        text=text,
        model_id="eleven_turbo_v2_5",
        voice_settings=VoiceSettings(
            stability=0.0,
            similarity_boost=1.0,
            style=0.0,
            use_speaker_boost=True,
            speed=1.0,
        ),
    )

    # 🧠 Base directory of the current script (VidSnapAI)
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    # ✅ Correct folder path inside VidSnapAI/user_upload/
    folder_path = os.path.join(BASE_DIR, "user_upload", folder)
    os.makedirs(folder_path, exist_ok=True)

    save_file_path = os.path.join(folder_path, "audio.mp3")

    with open(save_file_path, "wb") as f:
        for chunk in response:
            if chunk:
                f.write(chunk)

    print(f"{save_file_path}: A new audio file was saved successfully!")
    return save_file_path

# Test call
#text_to_speech_file("I am on trial version of mine", "2b8b6196-4760-11f0-98ce-ac6c65ea5c49")
