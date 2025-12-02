import speech_recognition as sr

r = sr.Recognizer()

# aseta äänitasokynnys
r.energy_threshold = 400

# käytä mikrofonia äänen tallentamiseen jatkuvasti, kunnes hiljaisuus havaitaan
def listen_for_speech(text):
    print("Puhu nyt!")
    with sr.Microphone() as source:
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio, language='fi-FI')
        print('Käsitellään...')
        return text.lower()
    except sr.UnknownValueError:
        print('Tunnistus epäonnistui')
        return ""
    except sr.RequestError as e:
        print('Speech Recognition palvelu ei ole käytettävissä; {0}'.format(e))
        return ""

if __name__ == '__main__':
    while True:
        text = listen_for_speech()
        if text:
            print(text)
            break
