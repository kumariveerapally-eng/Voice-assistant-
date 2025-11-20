import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize the text-to-speech engine
engine = pyttsx3.init()

# Adjust voice rate and voice type
engine.setProperty('rate', 145)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Use default voice

# Function to make the assistant speak
def speak(message):
    engine.say(message)
    engine.runAndWait()

# Function to capture voice input from the microphone
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for your command...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        print("Sorry, I couldn't understand.")
        speak("Sorry, I couldn't understand that.")
        return ""
    except sr.RequestError:
        print("Network error.")
        speak("Please check your internet connection.")
        return ""

# Function to process and respond to commands
def handle_command(command):
    if "hello" in command:
        speak("Hi there! How can I help you today?")
    elif "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {now}")
    elif "date" in command:
        today = datetime.date.today().strftime("%B %d, %Y")
        speak(f"Today's date is {today}")
    elif "open google" in command:
        speak("Opening Google in your browser.")
        webbrowser.open("https://www.google.com")
    elif "search for" in command:
        topic = command.split("search for")[-1].strip()
        if topic:
            speak(f"Searching Google for {topic}")
            search_url = f"https://www.google.com/search?q={topic}"
            webbrowser.open(search_url)
        else:
            speak("Please say what you want me to search for.")
    else:
        speak("I'm not sure how to respond to that yet.")

# Main loop to keep the assistant running
if __name__ == "__main__":
    speak("Voice assistant activated.")
    while True:
        user_input = listen()
        if user_input:
            handle_command(user_input)