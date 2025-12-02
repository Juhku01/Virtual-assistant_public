import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
import pygame
from gtts import gTTS
import io
from threading import Thread
from queue import Queue
language = "fi"
pygame.mixer.pre_init(44100, 16, 2, 4096)
pygame.init()

def speak(q):
    while True:
        message = q.get()
        if not message:
            break
        tts = gTTS(text=message, lang=language, slow=False)
        tts_file = io.BytesIO()
        tts.write_to_fp(tts_file)
        tts_file.seek(0)
        pygame.mixer.music.load(tts_file)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            continue
    pygame.quit()

def tekstipuheeksi(message):
    q.put(message)

q = Queue()
t = Thread(target=speak, args=(q,))
t.start()