import speech_recognition as sr
import pyttsx3
from googletrans import Translator
import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def list_voices(engine):
    print("Available voices:")
    for voice in engine.getProperty('voices'):
        langs = [lang.decode('utf-8') if isinstance(lang, bytes) else lang for lang in voice.languages]
        print(f"  id: {voice.id}\n    name: {voice.name}\n    langs: {langs}")

def get_voice_id(engine, target_language):
    for voice in engine.getProperty('voices'):
        langs = [lang.decode('utf-8').lower() if isinstance(lang, bytes) else lang.lower() for lang in voice.languages]
        if target_language in voice.id.lower() or any(target_language in lang for lang in langs):
            return voice.id
    print(f"No voice found for {target_language}; using default.")
    return engine.getProperty('voice')

def speak(text, language='en'):
    engine = pyttsx3.init()
    engine.setProperty('rate', 5)
    voice_id = get_voice_id(engine, language)
    engine.setProperty('voice', voice_id)
    engine.say(text)
    engine.runAndWait()

def speech_text():
    recogniser=sr.Recognizer()
    with sr.Microphone() as source:
        print('Please speak now in English:')
        audio=recogniser.listen(source)
    try:
        print('Recognising speech...')
        text=recogniser.recognize_google(audio,language='en-US')
        print(f'You said : "{text}"')
        return text
    except sr.UnknownValueError:
        print('Could not understand audio...')
    except sr.RequestError as e:
        print(f'API error: {e}')
    return ''
def translate_text(text,target_language='es'):
    translator=Translator()
    translation=translator.translate(text, dest=target_language)
    print(f'Translated text: "{translation.text}"')
    return translation.text
def display_language():
    choice=input('Please select target language in language code:\n')
    return choice
def main():
    target_language=display_language()
    original_text=speech_text()
    if original_text:
        translated_text=translate_text(original_text,target_language=target_language)
        speak(translated_text,language=target_language)
        print('Translation spoken out')
if __name__=='__main__':
    main()