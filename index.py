import pywhatkit
import speech_recognition as sr
import webbrowser
import pyttsx3

# Initialize recognizer and speech engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

# Text to speech function
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Process commands
def processCommand(command):

    command = command.lower()

    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open facebook" in command:
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")

    elif "open twitter" in command:
        speak("Opening Twitter")
        webbrowser.open("https://www.twitter.com")

    elif command.startswith("play"):
        song = command.replace("play", "").strip()

        if song:
            speak(f"Playing {song}")
            pywhatkit.playonyt(song)
        else:
            speak("Please specify a song to play.")

    elif "stop" in command or "exit" in command:
        speak("Goodbye")
        exit()

    else:
        speak("Sorry, I don't know that command.")

# Main program
if __name__ == "__main__":

    speak("Initializing Jarvis.....")

    while True:

        try:
            # Listen for wake word
            with sr.Microphone() as source:
                print("Listening for wake word Jarvis...")
                 # Reduce noise
                recognizer.adjust_for_ambient_noise(source, duration=1)

                audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)

            word = recognizer.recognize_google(audio)

            if "jarvis" in word.lower():

                speak("Yes Sir, I'm listening...")

                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                     # Reduce noise
                    recognizer.adjust_for_ambient_noise(source, duration=1)
                    
                    audio = recognizer.listen(source, timeout=3, phrase_time_limit=2)

                print("Recognizing command...")
                command = recognizer.recognize_google(audio)

                print("Command:", command)

                processCommand(command)

        except sr.UnknownValueError:
            print("Could not understand audio")

        except sr.WaitTimeoutError:
            print("Listening timed out")

        except Exception as e:
            print("Error:", e)