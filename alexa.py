import speech_recognition as sr

listener=sr.Recognizer()
try:
    with sr.Microphone() as sourch:
        voice=listener.listen(sourch)
        command=listener.recognize_google(voice)
        print(command)
        

except:
    pass