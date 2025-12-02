from tkinter import *
import re
import tkinter as tk  
from PIL import ImageTk, Image
from puhe import tekstipuheeksi  # Tuo puhekääntäjä moduuli
from datetime import datetime
from weather import saaennuste
#from puhe import tekstipuheeksi
from wikihaku import wikipediasivu
#from chatgpt import ChatGPT
from vitsikirja import vitsi
from spotify import spotify, soittolista, musatila, suosikki, bandiwiki
from developer import sovelluksenkehittajaasetukset, datankeräys
from puheentunnistus import listen_for_speech
from sanakirja import sanakirja
from threading import Thread
from requests_html import HTMLSession
from multiprocessing import Process
import difflib
import time
import pyttsx3
from datetime import datetime
from datetime import date, timedelta
import random
import spotipy
from spotipy.oauth2 import SpotifyOAuth, SpotifyClientCredentials
import subprocess
import time
from wikipedia.exceptions import PageError, DisambiguationError
import wikipedia
import os
import requests
import base64
import sys
import atexit
import os
import socket
from docx import Document
from docx.shared import Inches
import speech_recognition as sr
from chatgpt import ChatGPT 
CLIENT_ID = ''#Client_ID tähän
CLIENT_SECRET = '' #Client_secret tähän
REDIRECT_URI = 'http://localhost:8888/callback/' #Paikkallinen nettisivu Spotify tilin linkitystä varten
SCOPE ='user-follow-read user-top-read user-read-email user-read-playback-state user-modify-playback-state user-read-currently-playing user-read-private playlist-read-private playlist-modify-public playlist-modify-private user-library-read user-library-modify'

language = 'fi'
kerto = 0

global kerto2
teksti =""
kerto = 1 
fontti = "Helvetica"
fonttikoko = 20
y = 10
x = 20
täyttö = BOTH

class ChatInterface:
    def scroll(self, *args):
        
        self.message_list_canvas.yview(*args)
    def __init__(self, master):
        
        self.master = master
        master.title("PyVo - Python Voice")
        self.master.geometry("400x500")
        # Luo tekstikenttä viestille
        self.entry_field = Entry(master)
        self.entry_field.bind("<Return>", self.send_message)
        self.entry_field.pack(side=BOTTOM, padx = x, pady=y, fill=täyttö)
        voice_button = Button(self.entry_field, text="Käytä mikrofonia", command=self.voice_message)
        voice_button.pack(side=RIGHT)
        send_button = Button(self.entry_field, text="Lähetä", command=self.send_message)
        send_button.pack(side=RIGHT)
        # Luo vieritysikkuna viesteille
        self.message_list_window = Frame(master)
        self.message_list_canvas = Canvas(self.message_list_window, bg="#ECE5DD")
        self.message_list = Frame(self.message_list_canvas)
        self.scrollbar = Scrollbar(self.message_list_window, orient="vertical", command=self.message_list_canvas.yview)
        self.message_list_canvas.configure(yscrollcommand=self.scrollbar.set)

        # Paketoi elementit oikein ikkunaan
        self.scrollbar.pack(side="right", fill="y")
        self.message_list_canvas.pack(side="left", fill="both", expand=True)
        self.message_list_canvas.create_window((4,4), window=self.message_list, anchor="nw")
        self.message_list.bind("<Configure>", lambda e: self.message_list_canvas.configure(scrollregion=self.message_list_canvas.bbox("all")))
        self.message_list_canvas.bind_all("<MouseWheel>", lambda event: self.message_list_canvas.yview_scroll(int(-1*(event.delta/120)), "units"))
        self.message_list_window.pack(side="top", fill="both", expand=True)                  
    def send_message(self, event=None):

        message = self.entry_field.get().lower()
        self.entry_field.delete(0, END)
        # Luo puhekupla käyttäjän viestille
        message_bubble = Frame(self.message_list, bg="#DCF8C6", bd=1, relief=SOLID, padx=x, pady=y)

        # Luo puhekuplan teksti
        message_canvas = Canvas(message_bubble, bg="#DCF8C6", highlightthickness=0, width=200)

        # Skaalaa puhekupla oikein riippuen vastauksen pituudesta
        text_id = message_canvas.create_text(5, 5, anchor=NW, text=message, width=500, font=(fontti, fonttikoko))
        text_bbox = message_canvas.bbox(text_id)
        message_canvas.config(width=min(text_bbox[2] - text_bbox[0] + 10, 500), height=text_bbox[3] - text_bbox[1] + 10)

        # Luo puhekuplan kuvake

        # Paketoi elementit oikein puhekuplaan
        message_canvas.pack(side=LEFT)
        message_bubble.pack(side=TOP, padx=x, pady=y, fill="x")





        # Käännä teksti puheeksi ja toista se
        

        # Vieritys automaattisesti uusimmalle viestille
        self.message_list_canvas.update_idletasks()
        self.message_list_canvas.yview_moveto(1.0)
        
        # Kutsu chatbotin vastausta
        response = self.get_response(message)

        self.create_response_bubble(response)
    #Jos tulee virhekoodi 10054, kokeile ensin vaihtaa nettiyhteyttä
    def voice_message(self):
        r = sr.Recognizer()
        # aseta äänitasokynnys
        r.energy_threshold = 400
        corrected_message = "Puhu nyt!"
        self.create_response_bubble(corrected_message)
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source) # vaimennuksen säätö, Kohinan
            audio = r.listen(source) # odota syötteitä
        try:
            text = r.recognize_google(audio, language='fi-FI')
            corrected_message = "Käsitellään..."
            self.create_response_bubble(corrected_message)
            tekstiarvo = text.lower()
            print(tekstiarvo)
            self.create_response_bubble(tekstiarvo)
            self.get_response(tekstiarvo)
           
        except sr.UnknownValueError:
            corrected_message = 'Tunnistus epäonnistui'
            self.create_response_bubble(corrected_message)

        except sr.RequestError as e:
           
            corrected_message = 'Speech Recognition palvelu ei ole käytettävissä; {0}'.format(e)
            self.get_response(corrected_message)
        except socket.error as e:
            # Tarkista virhekoodi
            if e.errno == 10054:
                corrected_message = 'En pystynyt käsittelemään ääntäsi, Nettiyhteytesi estää minua käyttämästä puheentunnistus, palomuurin asetukset saataa estää minua käyttämästä äänentunnistusta. Virhekoodi: '
                self.get_response(corrected_message)
            else:
                # Jos virhekoodi ei ole 10054, tulosta virheilmoitus
                corrected_message = "Virhe:", e
                self.get_response(corrected_message)
    def create_response(self, response):
        response_lines = response.split('\n')

       
                # Create bubble and canvas for each line
        response_bubble = Frame(self.message_list, bd=1, relief=SOLID)
        response_canvas = Canvas(response_bubble,  highlightthickness=0, width=200)
        response_canvas.config(width=300)

                # Scale canvas to fit text
        window_width = self.master.winfo_width()
        window_height = self.master.winfo_height()

        text_id = response_canvas.create_text(
            window_width * 0.02,
            window_height * 0.01,
            anchor=NW,
            text=response,
            width=window_width * 0.45,
            font=(fontti, fonttikoko)
        )
        text_bbox = response_canvas.bbox(text_id)

                # Calculate the center of the bubble
        center_x = (text_bbox[2] + text_bbox[0]) / 2
        center_y = (text_bbox[3] + text_bbox[1]) / 2

        # Calculate the offset to move the text to the center of the canvas
        offset_x = (response_canvas.winfo_width() / 2) - center_x
        offset_y = (response_canvas.winfo_height() / 2) - center_y

        # Move the text to the center of the canvas
        response_canvas.move(text_id, offset_x, offset_y)

        response_canvas.config(width=text_bbox[2] - text_bbox[0] + 10, height=text_bbox[3] - text_bbox[1] + 10)

        # Pack canvas and bubble
        response_canvas.pack(side=LEFT, padx=10, pady=5)
        response_bubble.pack(side=TOP, padx = x, pady=y, fill=täyttö)

        # Scroll to bottom of message list
        self.message_list_canvas.update_idletasks()
        self.message_list_canvas.yview_moveto(1.0)
    def create_response_bubble(self, response):
        # Luo puhekupla chatbotin vastaukselle
        response_bubble = Frame(self.message_list, bg="#FFFFFF", bd=1, relief=SOLID)

        # Luo puhekuplan teksti response_bubble
        response_canvas = Canvas(response_bubble, bg="#FFFFFF", highlightthickness=0, width=200)

        # Skaalaa puhekupla oikein riippuen vastauksen pituudesta
        window_width = self.master.winfo_width()
        window_height = self.master.winfo_height()

        text_id = response_canvas.create_text(
            window_width * 0.02,
            window_height * 0.01,
            anchor=NW,
            text=response,
            width=window_width * 0.45,
            font=(fontti, fonttikoko)
        )
        text_bbox = response_canvas.bbox(text_id)
        response_canvas.config(width=text_bbox[2] - text_bbox[0] + 50, height=text_bbox[3] - text_bbox[1] + 10)

        # Luo kopioi-nappi
        copy_button = Button(response_bubble, text="Kopioi", command=lambda: self.copy_to_clipboard(response))
        copy_button.pack(side=RIGHT, padx=(0, 5))

        # Luo puhekuplan kuvake

        # Paketoi elementit oikein puhekuplaan
        response_canvas.pack(side=LEFT, padx=(5, 0), fill=BOTH, expand=True)
        response_bubble.pack(side=TOP, padx=x, pady=y, fill=täyttö)

        # Käännä teksti puheeksi ja toista se

        # Vieritys automaattisesti uusimmalle viestille
        self.message_list_canvas.update_idletasks()
        self.message_list_canvas.yview_moveto(1.0)

    def copy_to_clipboard(self, text):
        self.master.clipboard_clear()
        self.master.clipboard_append(text)


    def get_response(self, message):
            sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri=REDIRECT_URI, scope=SCOPE))
            current_track = sp.current_playback()
            sanat = message.split()
            paivienmaara = message.split()
            typo = ["mitä kello on", "uutiset", "chatGPT", "sydän", "lopeta", "kerro vitsi", "spotify", "keskeyttä","jatka","seuraava","edellinen","poista jono","mikä biisi","developer","lopeta","tietoa tästä bändistä","sanakirja","apua","tietoa minusta","mikä on"]
            closest_match = difflib.get_close_matches(message, typo, n=1, cutoff=0.6)  
            if closest_match and closest_match[0] != message:
                message = closest_match[0]

            corrected_message = message

               

            # Toimii ja ääni
            if "uutiset" in corrected_message:
                session = HTMLSession()
                r = session.get('https://www.is.fi/')
                otsikot = r.html.find('.block')
                uutiset = []
                for otsikko in otsikot:
                    if "MAINOS:" in otsikko.text or "IS SEURAA" in otsikko.text:
                        continue
                    if otsikko.text is not None and otsikko.text.strip() != "":
                        uutiset.append(otsikko.text+'\n')
                if len(uutiset) > 0:
                    corrected_message = "Tässä päivän uutisotsikot:" + ''.join(uutiset)
                    corrected_message = "\n-------------------------\n".join(uutiset)
                    tekstipuheeksi(corrected_message)
                    self.create_response_bubble(corrected_message)
                else:
                    corrected_message = "Valitettavasti uutisia ei löytynyt."
                    tekstipuheeksi(corrected_message)
                    self.create_response_bubble(corrected_message)
            # Toimii ja ääni
            elif corrected_message.strip() == "":
                    corrected_message="Syötit tyhjän tekstikentän, saisinko tekstin jotta voisin auttaa sinua"
                    tekstipuheeksi(corrected_message)
                    return corrected_message
            # Toimii ja ääni
            elif "mikä päivä tänään on" in corrected_message:
                    now = datetime.now()
                    current_time = now.strftime("%d %m")
                    corrected_message = "Tänään on " + current_time
                    self.create_response_bubble(corrected_message)
            # Toimii ja ääni
            elif "kello" == corrected_message or "mitä kello on" == corrected_message or "kellon aika" == corrected_message or "voisitko kertoa minulle, mikä aika on" == corrected_message or "saisinko tietää, paljonko kello on" == corrected_message or "olisitko ystävällinen ja kertoisit minulle, mihin aikaan elämme" == corrected_message or "anteeksi, voisitko auttaa minua selvittämään ajan" == corrected_message or "onko sinulla tietoa siitä mikä kellonaika on" == corrected_message or "kellonaika on kadonnut minulta voisitko kertoa sen minulle" == corrected_message or "tarkistetaanpa aika, voitko kertoa sen minulle" == corrected_message or "kerrohan mihin aikaan elämme tällä hetkellä?" == corrected_message or "kerrohan mihin aikaan elämme tällä hetkellä?" == corrected_message:
                now = datetime.now()
                current_time = now.strftime("%H:%M")
                corrected_message = "Kello on " + current_time
                tekstipuheeksi(corrected_message)
                self.create_response_bubble(corrected_message)
            # Toimii ja ääni
            elif "sää" in corrected_message:
                kaupunki = None
                vuorokausi = 1
                for i, sana in enumerate(sanat):
                    if sana.lower() == "sää" and i < len(sanat) - 1:
                        kaupunki = sanat[i+1]
                        break
                for i, paiva in enumerate(paivienmaara):
                    if paiva.lower() == kaupunki and i < len(paivienmaara) - 1:
                        vuorokausi = paivienmaara[i+1]
                        break
                    
                if kaupunki:
                    print(vuorokausi)
                    corrected_message = "Ladataan sää tietoja kaupungista "+kaupunki+"..."
                    self.create_response_bubble(corrected_message)
                    tekstipuheeksi(corrected_message)
                    s = HTMLSession()
                    today = date.today()
                    d = today.strftime("%d/%m")
                    corrected_messages = []
                    try:
                        vuorokausi = int(vuorokausi)
                    except ValueError:
                        corrected_message = "Päivien määrä täytyy olla numero, yritä uudelleen."
                        self.create_response_bubble(corrected_message)
                        return
                    if vuorokausi == 0:
                        vuorokausi +1
                    for i in range(vuorokausi):
                        # rest of the code

                        paiva = today + timedelta(i)
                        print(timedelta(i))
                        url = f'https://www.google.com/search?q=weather+{kaupunki}+{paiva}'
                        r = s.get(url, headers={'User-Agnet':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36 Edg/110.0.1587.41'})
                        temp = r.html.find('span#wob_tm', first=True)
                        if temp is not None:
                            temp = r.html.find('span#wob_tm', first=True).text
                        else:
                            corrected_message="tietoa ei ole saatavilla kaupungista "+kaupunki
                            self.create_response_bubble(corrected_message)
                            return
                        unit = r.html.find('div.vk_bk.wob-unit span.wob_t', first=True).text
                        desc = r.html.find('div.VQF4g', first=True).find('span#wob_dc', first=True).text
                        mahdo = r.html.find('div.wtsRwe', first=True).find('span#wob_pp', first=True).text
                        Ilman = r.html.find('div.wtsRwe', first=True).find('span#wob_hm', first=True).text
                        Tuuli = r.html.find('div.wtsRwe', first=True).find('span#wob_ws', first=True).text
                        dayandtime = r.html.find('div.wob_dts', first=True).find('div', first=True).text
                        pvm = str(paiva)
                        paiva = str(dayandtime)
                        lampo = str(temp) and str(unit)
                        corrected_messages.append("Päivä: "+pvm +" "+ dayandtime+"\n"+ "Lämpö: "+ temp+lampo+" "+desc+"\n"+  "Sateen mahdollisuus: "+ mahdo+"\n"+"Ilmankosteus: "+Ilman+"\n"+"Tuuli: "+Tuuli)
                    corrected_message = "\n-------------------------\n".join(corrected_messages)
                    self.create_response_bubble(corrected_message)

                else:
                    corrected_message="Kaupunki jäi, saisinko sen?"
                    self.create_response_bubble(corrected_message)
            # Toimii ja ääni
            elif "kerro vitsi" in corrected_message:
                jokes = {
                    "miksi röllin vene upposi?": "Siitä puuttui tilipi-tappi",
                    "Miksi norsu ei voi pelata korttia?": "Koska se istuu aina päällä.",
                    "Miksi pingviinit kävelevät?": "Koska he eivät osaa ajaa autoa.",
                    "Mikä on merenneidon lempiväri?": "Merenvihreä!",
                    "Suomessa on vain 3 kuovilajia ": "Isokuovi, pikkukuovi, liukuovi.",
                    "Olipa kerran kuningas": "mutta ei ole toista kertaa.",
                    "Mitä James Bond sanoi grillikioskilla?": "Hampurilainen, kerroshampurilainen.",
                    "Milloin yksi kertaa yksi on kaksi?": "Ei koskaan.",
                    "Mikä on kaikkein kallein päivä Suomessa?": "Kaikkein Kallein päivä on 28. tammikuuta.",
                    "Neljä miestä oli matkalla.": "Kolme otti taksin, John lennon.",
                    "Miksi kutsutaan koiraa, joka juoksee metsässä?": "Siksi, että se tulisi kotiin.",
                    "Olipa kerran sen pituinen se.": "",
                    "Miksi matemaatikot eivät voi olla surullisia?": "Koska heidän ongelmat ovat aina ratkaistavissa!"
                }
                joke = random.choice(list(jokes.keys()))
                answer = jokes[joke]
                corrected_message = f"{joke}"
                self.create_response_bubble(corrected_message)
                tekstipuheeksi(corrected_message)
                corrected_message = f"{answer}"
                tekstipuheeksi(corrected_message)
                self.create_response_bubble(corrected_message)
            #Toimii ja ääni
            elif "spotify soita" in corrected_message:
                tila = None
                for i, sana in enumerate(sanat):
                    if sana.lower() == "soita" and i < len(sanat) - 1:
                        tila = sanat[i+1]
                        break
                if tila:
                    if tila == "biisi":
                        jukeboksi = None
                        for i, sana in enumerate(sanat):
                            if sana.lower() == "biisi" and i < len(sanat) - 1:
                                jukeboksi = " ".join(sanat[i+1:])
                                break
                                
                        def spotify(jukeboksi, queue=True):
                            # Luo SpotifyOAuth-olio autentikointia varten
                            sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri=REDIRECT_URI, scope=SCOPE))
                            if not is_spotify_running():
                                start_spotify()

                            connect_to_device()
                            if queue:
                                # Etsi kappaletta nimen perusteella ja lisää se jonoon
                                song_name = jukeboksi
                                results = sp.search(q=song_name, type='track')
                                uri = results['tracks']['items'][0]['uri']
                                sp.add_to_queue(uri)
                                corrected_message=jukeboksi + " on lisätty jonoon."
                                tekstipuheeksi(corrected_message)
                                self.create_response_bubble(corrected_message)
                            else:
                                # Etsi kappaletta nimen perusteella ja aloita sen toisto
                                song_name = jukeboksi
                                results = sp.search(q=song_name, type='track')
                                uri = results['tracks']['items'][0]['uri']

                                # tunnistaa laitteen id:n

                                devices = sp.devices()
                                for device in devices['devices']:
                                    device['name'], device['id']
                                sp.start_playback(uris=[uri], device_id=device['id'])
                                current_track = sp.current_playback()
                                endpoint = 'https://api.spotify.com/v1/me/player/currently-playing'
                                auth_url = 'https://accounts.spotify.com/api/token'
                                auth_header = base64.b64encode(f"{CLIENT_ID}:{CLIENT_SECRET}".encode('ascii')).decode('ascii')
                                auth_data = {'grant_type': 'client_credentials'}
                                auth_response = requests.post(auth_url, headers={'Authorization': f"Basic {auth_header}"}, data=auth_data)
                                if auth_response.status_code == 200:
                                    access_token = auth_response.json()['access_token']
                                else:
                                    print("Autentikointi epäonnistui.")

                                headers = {
                                    'Authorization': 'Bearer ' + access_token
                                }
                                time.sleep(2)

                        spotify(jukeboksi)
                        self.create_response_bubble(corrected_message)
                    elif tila == "soittolista":
                        jukeboksi = None
                        for i, sana in enumerate(sanat):
                            if sana.lower() == "soittolista" and i < len(sanat) - 1:
                                jukeboksi = " ".join(sanat[i+1:])
                                break
                        def soittolista(jukeboksi):
                            sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri=REDIRECT_URI, scope=SCOPE))
                            playlists = sp.current_user_playlists()
                            playlist_name = jukeboksi
                            results = sp.search(q=playlist_name, type='playlist')
                            if results['playlists']['items']:
                                playlist = results['playlists']['items'][0]
                                playlist_name = playlist['name']
                                playlist_id = playlist['id']
                                sp.start_playback(context_uri=f'spotify:playlist:{playlist_id}')
                                corrected_message='nyt soi ' + jukeboksi
                                tekstipuheeksi(corrected_message)
                                
                            else:
                                print(f"No playlist named {playlist_name} was found.")
                        soittolista(jukeboksi)
                        corrected_message='nyt soi ' + jukeboksi
                        self.create_response_bubble(corrected_message)
            #Toimii ja ääni
            elif "keskeyttä" in corrected_message:
                if current_track and current_track['is_playing']:
                    sp.pause_playback()
                    corrected_message="Musiikki keskeytetty"
                    tekstipuheeksi(corrected_message)
                    self.create_response_bubble(corrected_message)
                else:
                    corrected_message="Musiikki on edelleen keskeytetty"
                    tekstipuheeksi(corrected_message)
                    self.create_response_bubble(corrected_message)
            #Toimii ja ääni
            elif "jatka" in corrected_message:
                if current_track is not None and not current_track['is_playing']:
                    sp.start_playback()
                    corrected_message="Musiikki jatkettu"
                    tekstipuheeksi(corrected_message)
                    self.create_response_bubble(corrected_message)
                elif current_track and current_track['is_playing']:
                    corrected_message="Musiikki on jo toistossa"
                    tekstipuheeksi(corrected_message)
                    self.create_response_bubble(corrected_message)
                else:
                    corrected_message="Ei löytynyt toistettavia kappaleita"
                    tekstipuheeksi(corrected_message)
                    self.create_response_bubble(corrected_message)
            #Toimii ja ääni
            elif "seuraava" in corrected_message:
                sp.next_track()
                time.sleep(1)
                current_track = sp.current_playback()
                track_name = current_track['item']['name']
                artist_name = current_track['item']['artists'][0]['name']
                corrected_message=f"Seuraava kappale {artist_name} - {track_name}"
                tekstipuheeksi(corrected_message)
                self.create_response_bubble(corrected_message)
            #Toimii ja ääni
            elif "edellinen" in corrected_message:
                sp.previous_track()
                time.sleep(1)
                current_track = sp.current_playback()
                track_name = current_track['item']['name']
                artist_name = current_track['item']['artists'][0]['name']
                
                corrected_message=f"Edellinen kappale {artist_name} - {track_name}"
                self.create_response_bubble(corrected_message)
            #Toimii ja ääni
            elif "mikä biisi" in corrected_message:
                sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri=REDIRECT_URI, scope=SCOPE))
                endpoint = 'https://api.spotify.com/v1/me/player/currently-playing'
                access_token = sp.auth_manager.get_access_token()
                current_track = sp.current_playback()
                headers = {
                    'Authorization': 'Bearer ' + str(access_token)
                }
                track_name = current_track['item']['name']
                duration_ms = current_track['item']['duration_ms']
                progress_ms = current_track['progress_ms']
                artist_name = current_track['item']['artists'][0]['name']
                albumin_nimi = current_track['item']['album']['name']
                julkaisuvuosi = current_track['item']['album']['release_date'][:4]
                if track_name is not None:
                    duration_m, duration_s = divmod(duration_ms/1000, 60)
                    progress_m, progress_s = divmod(progress_ms/1000, 60)
                    artistinnimi = artist_name
                    biisinimi = track_name
                    julkaisu_vuosi = julkaisuvuosi
                    corrected_message = "Nyt soi: \n" + artistinnimi + "-" + biisinimi + "\n" + "Julkaisuvuosi:\n" + julkaisu_vuosi+"\n" + "Albumilta:\n"+ albumin_nimi+"\n kesto: \n"
                    corrected_message = corrected_message + (f"Kesto: {int(progress_m)}:{int(progress_s):02d}/{int(duration_m)}:{int(duration_s):02d}")
                    print()
                    self.create_response_bubble(corrected_message)
                else:
                    corrected_message = "Käyttäjä ei kuuntele musiikkia juuri nyt."
                    self.create_response_bubble(corrected_message)
            #Toimii ja ääni
            elif "tietoa tästä bändistä" in corrected_message:
                current_track = sp.current_playback()
                artist = current_track['item']['artists'][0]['name']
                
                # Wikipedian sivun hakeminen artistille
                wikipedia.set_lang("fi")
                try:
                    page = wikipedia.page(artist)
                    corrected_message = "Wikipedian mukaan:" + page.summary
                    rivit = corrected_message.split("\n") # käytä vain ensimmäisiä 5 riviä
                    message = ""
                    for rivi in rivit:
                        tekstipuheeksi(rivi)
                        message += rivi + "\n"
                    self.create_response_bubble(message)
                except PageError:
                    print(f"Wikipedian sivua ei löydy sanalle {artist}")
                    return
                except DisambiguationError as e:
                    print(f"Useita mahdollisia sivuja sanalle {artist}: {e.options}")
                    return
                print("Wikipedian sivun URL-osoite:", page.url)
 
            #Toimii
            elif "lopeta" in corrected_message:
                    corrected_message = "Näkemiin"
                    tekstipuheeksi(corrected_message)
                    return corrected_message, sys.exit(0)
            #Toimii
            if "mikä" in corrected_message or "miksi" in corrected_message or "miten" in corrected_message or "milloin" in corrected_message or "missä" in corrected_message or "mistä" in corrected_message or "mihin" in corrected_message or "millainen" in corrected_message or "montako" in corrected_message or "kenen" in corrected_message or "keiden" in corrected_message or "kenelle" in corrected_message or "keneltä" in corrected_message or "onko" in corrected_message or "ovatko" in corrected_message or "voiko" in corrected_message or "voivatko" in corrected_message or "saako" in corrected_message or "saavatko" in corrected_message or "oletko" in corrected_message or "ovatko" in corrected_message or "selitä" in corrected_message or "anna" in corrected_message:
                #sanat = corrected_message.split()
                kaupunki = None
                for i, sana in enumerate(sanat):
                    if sana.lower() in ["mikä", "miksi", "miten", "milloin", "missä", "mistä", "mihin", "millainen", "montako", "kenen", "keiden", "kenelle", "keneltä", "onko", "ovatko", "voiko", "voivatko", "saako", "saavatko", "oletko", "ovatko", "selitä", "anna"]:
                        if i < len(sanat) - 1:
                            kaupunki = sanat[i+1:]
                            break
                if kaupunki:
                    wikipedia.set_lang("fi")
                    sana = " ".join(sanat)
                    sana = sana.replace(" ", "_")
                    sana = sana.replace("on""mikä""miksi""miten""milloin""missä""mistä""mihin""millainen""montako""kenen""keiden""kenelle""keneltä""onko""ovatko""voiko""voivatko""saako""saavatko""oletko""ovatko""selitä""anna", "")
                    try:
                        print(sana)
                        sivu = wikipedia.page(sana)
                        summary = wikipedia.summary(sana)
                        corrected_message = "Wikipedian mukaan:" + summary
                        rivit = corrected_message.split("\n") # käytä vain ensimmäisiä 5 riviä
                        message = ""
                        for rivi in rivit:
                            tekstipuheeksi(rivi)
                            message += rivi + "\n"
                        self.create_response_bubble(message)
                    except PageError:
                        print(f"Wikipedian sivua ei löydy sanalle {sana}")
                        sana = sana.replace("_", " ")
                        tekstipuheeksi(teksti) 
                        ChatGPT(sana)
                        self.create_response_bubble(sana)
                        return
                    except DisambiguationError as e:
                        print(f"Useita mahdollisia sivuja sanalle {sana}: {e.options}")
                        ChatGPT(sana)
                        self.create_response_bubble(sana)
                        return
                    print("Wikipedian sivun URL-osoite:", sivu.url)
                else:
                    corrected_message="niin mitä etsit"
                    self.create_response_bubble(corrected_message)

            #Toimii ja ääni
            elif "sydän" in corrected_message:
                sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri=REDIRECT_URI, scope=SCOPE))
                current_track = sp.current_playback()
                # Otetaan talteen kappaleen URI
                track_uri = current_track['item']['uri']
                # Tarkistetaan onko kappale jo käyttäjän suosikeissa
                is_saved = sp.current_user_saved_tracks_contains(tracks=[track_uri])[0]
                if is_saved:
                    corrected_message = f"Kappale on jo suosikeissasi"
                else:
                    # Lisätään kappale käyttäjän suosikkeihin
                    sp.current_user_saved_tracks_add(tracks=[track_uri])
                    artist_name = current_track['item']['artists'][0]['name']
                    track_name = current_track['item']['name']
                    corrected_message = f"{artist_name} - {track_name} on lisätty suosikkeihin"
                tekstipuheeksi(corrected_message)
                self.create_response_bubble(corrected_message)
            #Toimii ja ääni
            elif "tietoa minusta" in corrected_message:
                # Tallennetaan tiedosto
                liked_tracks = []
                results = sp.current_user_saved_tracks()
                liked_tracks.extend(results['items'])
                while results['next']:
                    results = sp.next(results)
                    liked_tracks.extend(results['items'])

                # Lasketaan sydänmerkkien määrä kullekin artistille
                artist_count = {}
                for item in liked_tracks:
                    for artist in item['track']['artists']:
                        if artist['name'] in artist_count:
                            artist_count[artist['name']] += 1
                        else:
                            artist_count[artist['name']] = 1

                # Haetaan artisti, jolla on eniten sydänmerkkejä
                most_liked_artist = max(artist_count, key=artist_count.get)

                # Muodostetaan vastausviesti
                most_liked_count = artist_count[most_liked_artist]
            
                
                # Tallennetaan tykkätyt biisit taulukkona
                table_rows = [["Title", "Artist", "Added"]]
                for item in liked_tracks:
                    added_date = item['added_at'].split("T")[0]
                    track_name = item['track']['name']
                    artist_name = item['track']['artists'][0]['name']
                    table_rows.append([track_name, artist_name, added_date])

                # Tallennetaan tiedot doc-tiedostoon
                doc = Document()
                doc.add_heading("Spotify statistics", 0)
                doc.add_paragraph(message)
                doc.add_heading("Liked tracks", level=1)
                table = doc.add_table(rows=0, cols=3)
                for i, row in enumerate(table_rows):
                    if i == 0:
                        table.add_row().cells[0].text = row[0]
                        table.add_row().cells[1].text = row[1]
                        table.add_row().cells[2].text = row[2]
                    else:
                        table.add_row().cells[0].text = row[0]
                        table.add_row().cells[1].text = row[1]
                        table.add_row().cells[2].text = row[2]
                table.add_column(Inches(1.5))
                tiedostonimi="MitäTiedänSinusta"
                doc.save(tiedostonimi+".docx")
                corrected_message = "Tietoa löytyvät sinusta "+tiedostonimi+".docx"
                self.create_response_bubble(corrected_message)
            #Toimii ja ääni              
            elif "apua" in corrected_message:
                apua = "uutiset: Kertoo päivän uutiset\n mikä päivä tänään on: Kertoo kuinka mones päivä tänään on.\n kello: Kerro tämän hetken kellon ajan\n sää <tähän haluttu kaupunki>: Kertoo tämän seuraavan 4 päivän sääennusteen\n kerro vitsi: Kertoo vitsejä\n spotify soita biisi/soittolista <haluttu biisi/soittolista tähän>: Soittaa spotifyn kautta biisesjä\n keskeyttä: Keskeyttää juuri soivan biisin\n resume: Jatkaa biisiä\n seuraava: Soitaa seuraavan biisin\n edellinen: Soitaa edellisen/alusta biisin\n mikä biisi: Kertoo biisin nimen, julkaisuvuoden ja miltä albulmilta\n tietoa tästä bändistä: Hakee bändistä tietoa wikipediasta\n <hakemasi asia tähän>: Hakee juuri sinun hakemasi asian wikipedian/ChatGPT:n kautta \n sydän: Lisää juuri nyt spotifyssä soivan biisin soittolistolle\n apua: Kertoo toiminassa olevista kommenoista, sinulla on tämä juuri nyt käytössä\n lopeta: Lopettaa ohjelman"
                print(apua)
                corrected_message=apua
                self.create_response_bubble(corrected_message)
            #Toimii
            elif "sanakirja" in corrected_message:
                sana = None
             
                for i, sana in enumerate(sanat):
                    if sana.lower() == "sanakirja" and i < len(sanat) - 1:
                        sana = sanat[i+1]
                        break
                sana = sana.replace(" ", "")
 
                if sana:
                    corrected_message = "Sanakirjan teille tarjoaa suomisanakirja.fi"
                    self.create_response_bubble(corrected_message)
                    tekstipuheeksi(corrected_message)
                    s = HTMLSession()
                    today = date.today()
                    d = today.strftime("%d/%m")
                    corrected_messages = []
                    url = f'https://www.suomisanakirja.fi/{sana}'
                    r = s.get(url, headers={'User-Agnet':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36 Edg/110.0.1587.41'})
                    sanahaku = r.html.find('ol.fst', first=True)
                    if sanahaku is not None:
                        sanahaku = r.html.find('ol.fst', first=True).text
                    else:
                        corrected_message=f"ei löydy sanasta: {sana} tietoa"
                        self.create_response_bubble(corrected_message)
                        return
                    sanahaku=f"{sana} tarkoitaa että: "+sanahaku
                    corrected_messages.append(sanahaku)
                    corrected_message = "\n-------------------------\n".join(corrected_messages)
                    rivit = corrected_message.split("\n")
                    for rivi in rivit:
                            tekstipuheeksi(rivi)
                            self.create_response_bubble(corrected_message)
                else:
                    corrected_message="Sana jäi, saisinko sen?"
                    self.create_response_bubble(corrected_message)                   
            #Toimii ja ääni
            elif "laskin" in corrected_message:
                    # Define the laskutoimitus variable
                    laskutoimitus = ""
                    
                    # Tarkistetaan, onko syöte laskutoimituksen muodossa
                    match = re.match('^laskin (\w+)\((.+)\)$', corrected_message)
                    operations = ["pythagoras", "kertolasku", "jakolasku", "summa", "erotus"]
                    closest_match = difflib.get_close_matches(laskutoimitus, operations, n=1, cutoff=0.6)
                    if closest_match and closest_match[0] != laskutoimitus:
                        laskutoimitus = closest_match[0]
                    if match:
                        laskutoimitus = match.group(1)
                        numerot = [int(x) for x in match.group(2).split(",")]
                        if laskutoimitus == "pythagora":
                            c = (sum([x**2 for x in numerot])) ** 0.5
                            corrected_message = f"Tulos: {corrected_message} = {c}"
                            self.create_response_bubble(corrected_message)
                        elif laskutoimitus == "kertolasku":
                            c = 1
                            for x in numerot:
                                c *= x
                            corrected_message = f"Tulos: {corrected_message} = {c}"
                            self.create_response_bubble(corrected_message)
                        elif laskutoimitus == "jakolasku":
                            c = numerot[0]
                            for x in numerot[1:]:
                                c /= x
                            corrected_message = f"Tulos: {corrected_message} = {c}"
                            self.create_response_bubble(corrected_message)
                        elif laskutoimitus == "summa":
                            c = sum(numerot)
                            corrected_message = f"Tulos: {corrected_message} = {c}"
                            self.create_response_bubble(corrected_message)
                        elif laskutoimitus == "erotus":
                            c = numerot[0]
                            for x in numerot[1:]:
                                c -= x
                            corrected_message =f"Tulos: {corrected_message} = {c}"
                            self.create_response_bubble(corrected_message)
                        else:
                            corrected_message = "Virheellinen laskutoimitus"
                            self.create_response_bubble(corrected_message)
                    else:
                        corrected_message = "Virheellinen syöte"
                        self.create_response_bubble(corrected_message)
                        corrected_message = "Oikein tapa: Laskin <laskutoimitus>(numero1, numero2, ...)"



def connect_to_device():
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri=REDIRECT_URI, scope=SCOPE))
    devices = sp.devices()
    if devices['devices']:
        # Laitteita löytyi, tarkistetaan onko joku niistä aktiivinen
        for device in devices['devices']:
            if device['is_active']:
                corrected_message = "I'm sorry, I don't understand. Please try again."
                return corrected_message

        # Yhteyttä ei ole mihinkään laitteeseen, joten yritetään yhdistää ensimmäiseen laitteeseen listassa
        device_id = devices['devices'][0]['id']
        sp.transfer_playback(device_id=device_id, force_play=True)
        print("Yhdistetty laitteeseen", devices['devices'][0]['name'])
    else:
        print("Ei löytynyt yhtään laitetta.")
        return

def is_spotify_running():
    """
    Tarkista, onko Spotify-sovellus käynnissä.
    """
    os.system('tasklist /FI "IMAGENAME eq Spotify.exe" > spotify_processes.txt')
    with open('spotify_processes.txt', 'r') as f:
        lines = f.readlines()
    if len(lines) > 2:
        return True
    else:
        return False

def start_spotify():
    if os.name == 'nt':  # Windows
        try:
            output = subprocess.check_output(['where', 'spotify'])
            spotify_path = output.decode().strip()
            # Spotify löytyi, avaa se
            subprocess.Popen(spotify_path)
        except subprocess.CalledProcessError:
            # Spotifya ei ole asennettu
            print('Spotifya ei ole asennettu tälle tietokoneelle.')
    



root = Tk()
chatbot = ChatInterface(root)
root.mainloop()