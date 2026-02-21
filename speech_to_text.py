import speech_recognition as sr

def speech_to_text():
    # Create recognizer object
    r = sr.Recognizer()

    # Use microphone as source
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    # Convert speech to text
    try:
        print("Recognizing...")
        voice_data = r.recognize_google(audio)
        print("You said:", voice_data)
        return voice_data

    except sr.UnknownValueError:
        print("Could not understand the audio")
        return None

    except sr.RequestError:
        print("Network error. Check your internet connection")
        return None
