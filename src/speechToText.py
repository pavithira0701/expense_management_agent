
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Initialise the OpenAI client
client = OpenAI()

# Locate the audio file
audio_path = Path("audio/recordings/22Dec2026.m4a")

# Check whether the audio file exists
if not audio_path.exists():
    raise FileNotFoundError(f"Audio file not found: {audio_path}")

# Send the audio file to the transcription API
with audio_path.open("rb") as audio_file:
    transcription = client.audio.transcriptions.create(
        model="gpt-transcribe",
        file=audio_file
    )

# Display the transcribed text
transcribed_text = transcription.text

print("Transcription:")
print(transcribed_text)

# Save the transcript to a text file
transcript_path = Path("transcripts/sample_expense.txt")
transcript_path.write_text(transcribed_text, encoding="utf-8")

print(f"\nTranscript saved to: {transcript_path}")
