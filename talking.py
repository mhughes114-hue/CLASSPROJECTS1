import pyttsx3 as tts

voice = tts.init()

options = voice.getProperty('voices')
voice.setProperty("voice", options[0].id)

voice.say("Hello World")
voice.runAndWait()