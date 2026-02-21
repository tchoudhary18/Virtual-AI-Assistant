import datetime
import text_to_speech
import speech_to_text
import daytime 
import webbrowser
import weather

def Action(data):
    user_data= data.lower()


    if "what is your name" in user_data:
        text_to_speech.text_to_speech("My name is virtual Assistant")
        return "My name is virtual Assistant"

    elif "hello" in user_data or "hye" in user_data:
        text_to_speech.text_to_speech("hey mam!, how can i help you")
        return "hey mam!, how can i help you"

    elif "good morning" in user_data:
        text_to_speech.text_to_speech("good morning")
        return "good morning"

    elif "time now" in user_data:
        current_time = datetime.datetime.now()
        Time = f"{current_time.hour} Hour {current_time.minute} Minute"
        text_to_speech.text_to_speech(Time)
        return Time

    elif "shut down" in user_data:
        text_to_speech.text_to_speech("Okay")
        return "Okay"

    elif "play music" in user_data:
        webbrowser.open("https://gaana.com")
        text_to_speech.text_to_speech("gaana.com is now ready for you")
        return "gaana.com is now ready for you"

    elif "youtube" in user_data:
        webbrowser.open("https://youtube.com")
        text_to_speech.text_to_speech("youtube.com is now ready for you")
        return "youtube.com is now ready for you"

    elif "google" in user_data:
        webbrowser.open("https://google.com")
        text_to_speech.text_to_speech("google.com is now ready for you")
        return "google.com is now ready for you"

    elif "weather" in user_data:
        text_to_speech.text_to_speech("Which city?")
        city = speech_to_text.speech_to_text()
        ans = weather.get_weather(city)
        text_to_speech.text_to_speech(ans)
        return ans

    else:
        text_to_speech.text_to_speech("i am not able to understand")
        return "i am not able to understand"