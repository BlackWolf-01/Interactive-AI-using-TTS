import speech_recognition as sr
import pyttsx3
from googletrans import Translator
languages = {
    '1' : 'fr',
    '2' : 'de',
    '3' : 'it',
    '4' : 'sw'
}
print('''
1. French
2. German
3. Italian
4. Swahili
''')

choice = input('Choose a language.')
target_language = languages.get(choice, 'fr')
recognizer = sr.Recognizer()

with sr.Microphone() as src:
    print('Speak in English')
    recognizer.adjust_for_ambient_noise(src)
    audio = recognizer.listen(src)

try:
    text = recognizer.recognize_google(audio, language = 'en-UK')
    print(f'You said {text}')
    translated_text = Translator().translate(text, dest= target_language).text
    print(f'Translated {translated_text}')
    engine = pyttsx3.init()
    engine.say(translated_text)
    engine.runAndWait()
except Exception as e:
    print('Error', e)