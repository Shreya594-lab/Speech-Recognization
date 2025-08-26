import speech_recognition as sr
import webbrowser
r = sr.Recognizer()
with sr.Microphone() as source:
        print("Say 'open' followed by the website you want to open (e.g., 'open Google')...")
        r.adjust_for_ambient_noise(source) # Adjust for ambient noise
        audio = r.listen(source)
try:
        text = r.recognize_google(audio) # Use Google Web Speech API
        print(f"You said: {text}")

        if "open" in text.lower():
            parts = text.lower().split("open", 1)
            if len(parts) > 1:
                website_name = parts[1].strip()
                if "google" in website_name:
                    webbrowser.open("https://www.google.com")
                elif "youtube" in website_name:
                    webbrowser.open("https://www.youtube.com")
                elif "facebook" in website_name:
                    webbrowser.open("https://www.facebook.com")
                else:
                    # Attempt to open as a URL
                    webbrowser.open(f"https://www.{website_name.replace(' ', '')}.com")
            else:
                print("Please specify a website after 'open'.")
        else:
            print("Command not recognized. Try saying 'open [website name]'.")
except sr.UnknownValueError:
        print("Could not understand audio.")
except sr.RequestError as e:
        print(f"Could not request results from Google Web Speech API; {e}")