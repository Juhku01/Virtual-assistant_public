import spotipy
from spotipy.oauth2 import SpotifyOAuth, SpotifyClientCredentials
from puhe import tekstipuheeksi
import requests
import base64
import os
import time
import subprocess
import platform
import time
import json
import random
from wikipedia.exceptions import PageError, DisambiguationError
import wikipedia
CLIENT_ID = '' #Client_ID tähän
CLIENT_SECRET = ''#Client_secret tähän
REDIRECT_URI = 'http://localhost:8888/callback/' #Paikkallinen nettisivu Spotify tilin linkitystä varten
SCOPE ='user-follow-read user-top-read user-read-email user-read-playback-state user-modify-playback-state user-read-currently-playing user-read-private playlist-read-private playlist-modify-public playlist-modify-private user-library-read user-library-modify'



def connect_to_device():
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri=REDIRECT_URI, scope=SCOPE))
    devices = sp.devices()
    if devices['devices']:
        # Laitteita löytyi, tarkistetaan onko joku niistä aktiivinen
        for device in devices['devices']:
            if device['is_active']:
                print("Laitteella", device['name'], "on yhdistetty.")
                return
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
    

def spotify(musa, queue = True):
    # Luo SpotifyOAuth-olio autentikointia varten
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri=REDIRECT_URI, scope=SCOPE))
    if not is_spotify_running():
        start_spotify()
    
    connect_to_device()
    
    if queue:
        # Etsi kappaletta nimen perusteella ja lisää se jonoon
        song_name = musa
        results = sp.search(q=song_name, type='track')
        uri = results['tracks']['items'][0]['uri']
        sp.add_to_queue(uri)
        teksti=f"{song_name} on lisätty jonoon."
        tekstipuheeksi(teksti)
        return
    else:
        # Etsi kappaletta nimen perusteella ja aloita sen toisto
        song_name = musa
        results = sp.search(q=song_name, type='track')
        uri = results['tracks']['items'][0]['uri']

        #tunnistaa laitteen id:n
        
        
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
    
    musatila("mikä biisi")

def soittolista(musa):
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri=REDIRECT_URI, scope=SCOPE))
    playlists = sp.current_user_playlists()
    playlist_name = musa
    results = sp.search(q=playlist_name, type='playlist')
    if results['playlists']['items']:
        playlist = results['playlists']['items'][0]
        playlist_name = playlist['name']
        playlist_id = playlist['id']
        sp.start_playback(context_uri=f'spotify:playlist:{playlist_id}')
        teksti=f'nyt soi {playlist_name}'
        tekstipuheeksi(teksti)
        musatila("mikä biisi")
    else:
        print(f"No playlist named {playlist_name} was found.")

def musatila(tila):
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri=REDIRECT_URI, scope=SCOPE))
    current_track = sp.current_playback()

    if tila == "pause":
        if current_track and current_track['is_playing']:
                sp.pause_playback()
                teksti="Musiikki keskeytetty"
                tekstipuheeksi(teksti)
        else:
            teksti="Musiikki on edelleen keskeytetty"
            tekstipuheeksi(teksti)
    elif tila =="resume":
        if current_track is not None and not current_track['is_playing']:
            sp.start_playback()
            teksti="Musiikki jatkettu"
            tekstipuheeksi(teksti)
        elif current_track and current_track['is_playing']:
            teksti="Musiikki on jo toistossa"
            tekstipuheeksi(teksti)
        else:
            teksti="Ei löytynyt toistettavia kappaleita"
            tekstipuheeksi(teksti)                 
    elif tila == "next":
        sp.next_track()
        time.sleep(1)
        current_track = sp.current_playback()
        track_name = current_track['item']['name']
        artist_name = current_track['item']['artists'][0]['name']
        teksti=f"Seuraava kappale {artist_name} - {track_name}"
        tekstipuheeksi(teksti)

    elif tila =="previous":
        sp.previous_track()
        time.sleep(1)
        current_track = sp.current_playback()
        track_name = current_track['item']['name']
        artist_name = current_track['item']['artists'][0]['name']
        
        teksti=f"Edellinen kappale {artist_name} - {track_name}"
        tekstipuheeksi(teksti)

    elif tila =="mikä biisi":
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
            print(f"Nyt soi: {artist_name} - {track_name}")
            print(f"Kesto: {int(progress_m)}:{int(progress_s):02d}/{int(duration_m)}:{int(duration_s):02d}")
            print(f"Julkaisuvuosi: {julkaisuvuosi}")
            print(f"Albumilta: {albumin_nimi}")
        else:
            print("Käyttäjä ei kuuntele musiikkia juuri nyt.")

    elif tila == "poista jono":
        sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri=REDIRECT_URI, scope=SCOPE))
        next_tracks = sp.next_track()['items']
        for track in next_tracks:
            sp.remove_from_queue(track['uri'])
        print("Seuraavassa soittolistassa olevat kappaleet poistettu jonosta.")
def suosikki():
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri=REDIRECT_URI, scope=SCOPE))
    current_track = sp.current_playback()
    # Otetaan talteen kappaleen URI
    track_uri = current_track['item']['uri']
    # Lisätään kappale käyttäjän suosikkeihin
    sp.current_user_saved_tracks_add(tracks=[track_uri])
    artist_name = current_track['item']['artists'][0]['name']
    track_name = current_track['item']['name']
    teksti = f"{artist_name} - {track_name} on laitettu suosikkeihin"
    tekstipuheeksi(teksti)

def bandiwiki():
    # Juuri nyt soivan kappaleen tietojen hakeminen Spotifystä
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri=REDIRECT_URI, scope=SCOPE))

    current_track = sp.current_playback()
    artist = current_track['item']['artists'][0]['name']

    # Wikipedian sivun hakeminen artistille
    wikipedia.set_lang("fi")
    try:
        page = wikipedia.page(artist)
        teksti = "Wikipedian mukaan:" + page.summary
        rivit = teksti.split("\n")[:5] # käytä vain ensimmäisiä 5 riviä
        for rivi in rivit:
            tekstipuheeksi(rivi)
    except PageError:
        print(f"Wikipedian sivua ei löydy sanalle {artist}")
        return
    except DisambiguationError as e:
        print(f"Useita mahdollisia sivuja sanalle {artist}: {e.options}")
        return
    print("Wikipedian sivun URL-osoite:", page.url)