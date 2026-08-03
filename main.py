import os
import tempfile

import cohere
import sounddevice as sd
import soundfile as sf
import pyttsx3

from faster_whisper import WhisperModel


# ==========================
# Cohere AI
# ==========================

co = cohere.Client(
    os.environ["COHERE_API_KEY"]
)


# ==========================
# Whisper Speech To Text
# ==========================

print("Loading Whisper model...")

whisper = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)


# ==========================
# Record microphone
# ==========================

def listen():

    print("Listening...")

    duration = 5
    samplerate = 16000

    audio = sd.rec(
        int(duration * samplerate),
        samplerate=samplerate,
        channels=1,
        dtype="float32"
    )

    sd.wait()


    file = tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False
    )


    sf.write(
        file.name,
        audio,
        samplerate
    )


    return file.name



# ==========================
# Ask AI
# ==========================

def ask_ai(text):

    response = co.chat(
        model="command-a-03-2025",
        message=text
    )

    return response.text



# ==========================
# Speak
# ==========================

def speak(text):

    print("AI:", text)

    engine = pyttsx3.init()

    engine.setProperty(
        "rate",
        170
    )

    engine.say(text)

    engine.runAndWait()

    engine.stop()


# ==========================
# Main
# ==========================

def main():

    print("Voice AI is ready!")

    while True:

        audio_file = listen()


        segments, info = whisper.transcribe(
            audio_file
        )


        user_text = ""

        for segment in segments:
            user_text += segment.text


        user_text = user_text.strip()


        if user_text == "":
            print("No speech detected")
            continue


        print("You:", user_text)


        answer = ask_ai(
            user_text
        )


        speak(
            answer
        )



if __name__ == "__main__":
    main()