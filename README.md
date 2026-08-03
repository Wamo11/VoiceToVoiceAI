# VoiceToVoiceAI

A simple Voice-to-Voice AI assistant built with Python.

The project allows users to speak through a microphone, receive an AI-generated response, and hear the response through text-to-speech.

## Features

* 🎤 Speech input through microphone
* 📝 Speech-to-text using Faster Whisper
* 🤖 AI responses using Cohere API
* 🔊 Text-to-speech using pyttsx3
* 🔄 Continuous voice conversation loop

## Technologies Used

* Python 3.13
* Faster Whisper
* Cohere API
* RealtimeTTS
* PyAudio
* pyttsx3

## Project Flow

```
User Voice
    ↓
Speech Recognition (Faster Whisper)
    ↓
AI Response (Cohere)
    ↓
Text To Speech (pyttsx3)
    ↓
Voice Output
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## API Setup

This project requires a Cohere API key.

Set your API key in PowerShell:

```powershell
$env:COHERE_API_KEY="your_api_key_here"
```

## Run

Start the assistant:

```bash
python main.py
```

Then speak through the microphone.


## Notes

* The first run may download the Whisper model.
* A microphone and speakers are required.
* Internet connection is required for Cohere AI responses.


