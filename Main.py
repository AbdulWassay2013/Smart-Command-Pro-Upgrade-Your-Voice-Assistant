import speech_recognition as sr
import sounddevice as sd
import soundfile as sf
from gtts import gTTS
from datetime import datetime
import tempfile
import os


def speak(text):
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            filename = f.name

        gTTS(text=text, lang="en").save(filename)

        data, fs = sf.read(filename)
        sd.play(data, fs)
        sd.wait()

        os.remove(filename)

    except Exception as e:
        print("TTS Error:", e)


def get_audio():
    fs = 16000

    print("🎤 Speak now...")
    recording = sd.rec(
        int(5 * fs),
        samplerate=fs,
        channels=1,
        dtype="int16"
    )
    sd.wait()

    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
        sf.write(f.name, recording, fs)

        r = sr.Recognizer()
        with sr.AudioFile(f.name) as source:
            audio = r.record(source)

    try:
        text = r.recognize_google(audio)
        print("✅ You said:", text)

        os.remove(f.name)
        return text.lower()

    except Exception as e:
        print("❌", e)

        os.remove(f.name)
        return ""


def respond_to_command(command):
    if "hello" in command:
        speak("Hi there! How can I help you today?")

    elif "your name" in command:
        speak("I am your Python voice assistant.")

    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")
    elif "weather" in command:
        speak("I can't check live weather right now, but I hope it's a pleasant day.")

    elif "who created you" in command:
        speak("I was created by a Python programmer.")

    elif "language" in command:
        speak("I was created using Python.")

    elif "what can you do" in command:
        speak("I can answer simple questions and have basic conversations.")
        
    elif "your purpose" in command:
        speak("My purpose is to help you and respond to your questions.")

    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        return False

    else:
        speak("I'm not sure how to help with that.")

    return True


def main():
    speak("Voice assistant activated. Say something!")

    while True:
        command = get_audio()

        if command and not respond_to_command(command):
            break


if __name__ == "__main__":
    main()


