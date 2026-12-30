import os

import openai
import pyttsx3
import speech_recognition as sr
from dotenv import load_dotenv

# Settings
WAKE_WORD = "rocky"
MODEL = "gpt-3.5-turbo"
LANGUAGE = "en-US"
SPEECH_RATE = 130

# The API key is read from the .env file
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

recognizer = sr.Recognizer()
engine = pyttsx3.init()
engine.setProperty("rate", SPEECH_RATE)

# The first message tells ChatGPT how to behave, the rest is the conversation
history = [
    {"role": "system", "content": "You are a voice assistant called Rocky. Answer in one or two short sentences."}
]


def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    with sr.Microphone() as mic:
        audio = recognizer.listen(mic, phrase_time_limit=12)
    try:
        text = recognizer.recognize_google(audio, language=LANGUAGE)
        print("You:", text)
        return text.lower()
    except sr.UnknownValueError:
        return ""  # could not understand the sound
    except sr.RequestError:
        print("No connection to the speech service.")
        return ""


def ask_chatgpt(question):
    history.append({"role": "user", "content": question})
    result = openai.ChatCompletion.create(model=MODEL, messages=history)
    answer = result.choices[0].message.content
    history.append({"role": "assistant", "content": answer})

    # Keep only the last 5 questions and answers
    if len(history) > 11:
        del history[1:3]
    return answer


def main():
    if not openai.api_key or openai.api_key == "your-openai-api-key":
        print("Please put your own OpenAI API key in the .env file.")
        return

    print("Measuring background noise, please stay quiet...")
    with sr.Microphone() as mic:
        recognizer.adjust_for_ambient_noise(mic)

    print("Ready! Say 'Rocky' and then your question.")
    while True:
        text = listen()
        if WAKE_WORD not in text:
            continue

        # Take the part after the wake word
        question = text.split(WAKE_WORD, 1)[1].strip()

        if question == "":
            speak("Yes?")
        elif question == "goodbye":
            speak("Goodbye!")
            break
        else:
            try:
                answer = ask_chatgpt(question)
            except Exception as error:
                print("Error:", error)
                history.pop()  # remove the question that got no answer
                answer = "Sorry, I could not get an answer."
            speak(answer)


if __name__ == "__main__":
    main()
