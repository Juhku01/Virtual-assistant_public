try:
    import re
    from datetime import datetime
    from weather import saaennuste
    from news import uutiset 
    from puhe import tekstipuheeksi
    from wikihaku import wikipediasivu
    from OpenAi import OpenAi
    from vitsikirja import vitsi
    from spotify import spotify, soittolista, musatila, suosikki, bandiwiki
    from developer import sovelluksenkehittajaasetukset, datankeräys
    import difflib
    from puheentunnistus import listen_for_speech
    #from graafinen import ulkonako
    #from graafinen import ChatInterface
    #from tkinter import *
except ImportError as e:
    print(f"Tietyt ominaisuudet ei ole tällä hetkellä toiminassa: {e}")
    


#Toimivat komennot
#"Mitä kello on"  = kertoo kellon ajan
#"Uutiset"        = Kertoo päivän uutiset
#"ChatGPT"        = ominaisuus jolla korvataan kaikki ei saatavilla olevat komennot jossa hyödynettään openain chatgptetä eli, jos ohjelma ei osaa chatgpt auttaa
#"Sää ja haluttu kaupunki"   = kertoo kaupungin sään
#"Lopeta"         = Lopettaa ohjelman
#"kerro vitsi"    = Kertoo vitsejä
#"spotify"          = tämän avulla voi kuunella musaa sen jälkee täytyy valita joko biisi vai soittolista
#"pause/resume"     = keskeyttää/jatkaa musiikin toistoa
#"next"             = aloittaa seuraavan kappaleen
#"previous"         = soittaa edellisen/nykyisen biisin alusta
#"mikä biisi"       = kertoo biisin nimi
# "tietoa tästä bändistä" = kertoo bändistä tietoja wikiepdiasta
# "mikä on"               = hakee tietoa wikipediasta
# "sydän"                 = lisää juuri nyt soivan kappaleen tykkäykseen      



language = 'fi'
kerto = 0

global kerto2
teksti =""
kerto = 1 

while(True):

    kysymys = input("Kysy PyVolta:").lower()
    typo = ["mitä kello on", "uutiset", "OpenAi", "sydän", "lopeta", "kerro vitsi", "spotify", "pause","resume","next","previous","poista jono","mikä biisi","developer","lopeta","tietoa tästä bändistä"]
    closest_match = difflib.get_close_matches(kysymys, typo, n=1, cutoff=0.6)
    
    if closest_match and closest_match[0] != kysymys:
        teksti=f"Syöte '{kysymys}' vastaa '{closest_match[0]}'"
        tekstipuheeksi(teksti)
        datankeräys(kysymys, {closest_match[0]})
        kysymys = closest_match[0]

    
    
    if "puhu" in kysymys:
        teksti = listen_for_speech()
        kysymys = teksti
   
    prompt=''''''+kysymys+''''''
    sanat = kysymys.split()
    print("Käyttäjä: "+prompt)
    if "uutiset" == kysymys:
        uutiset()
        vastaus = "uutiset"
        datankeräys(kysymys, vastaus)
    elif kysymys.strip() == "":
        teksti = "Anteeksi, en ymmärtänyt kysymystäsi. Voitko kysyä uudestaan selkeämmin?"
        tekstipuheeksi(teksti)
        vastaus = ""
        datankeräys(kysymys, vastaus)
    elif "mikä päivä tänään on" == kysymys:
        kertostr = str(kerto)
        tiedosto =kertostr+".mp3"
        now = datetime.now()
        current_time = now.strftime("%D %m")
        teksti = "Tänään on " + current_time
        tekstipuheeksi(teksti) 
        vastaus = "mikä päivä on"
        datankeräys(kysymys, vastaus)
    elif "mitä kello on" == kysymys:
        kertostr = str(kerto)
        tiedosto =kertostr+".mp3"
        now = datetime.now()
        current_time = now.strftime("%H:%M")
        teksti = "Kello on " + current_time
        tekstipuheeksi(teksti)  
        vastaus = "mitä kello on"
        datankeräys(kysymys, vastaus)
    elif "sää" in kysymys:
        kaupunki = None
        for i, sana in enumerate(sanat):
            if sana.lower() == "sää" and i < len(sanat) - 1:
                kaupunki = sanat[i+1]
                break
        if kaupunki:
            saaennuste(kaupunki)
        else:
            teksti="Kaupunki jäi, saisinko sen?"
            tekstipuheeksi(teksti)
    elif "kerro vitsi" == kysymys:
        vitsi()
    elif "spotify" == kysymys:
        kysymys = input ('biisi vai soittolista?')
        if(kysymys == "biisi" or kysymys == "b"):
            musa = input('Antaisitko biisin: ')
            spotify(musa)
        elif(kysymys=="soittolista" or kysymys =="s"):
            musa = input('Antaisitko soittolistan: ')
            soittolista(musa)
    elif "pause" == kysymys:
        musatila(kysymys)
        vastaus = "pause"
        datankeräys(kysymys, vastaus)
    elif "resume" == kysymys:
        musatila(kysymys)
        vastaus = "resume"
        datankeräys(kysymys, vastaus)
    elif "next" == kysymys:
            musatila(kysymys)
            vastaus = "next"
            datankeräys(kysymys, vastaus)
    elif "previous" == kysymys:
        musatila(kysymys)
        vastaus = "previous"
        datankeräys(kysymys, vastaus)
    elif "poista jono" == kysymys:
        musatila(kysymys)
        vastaus = "poista jono"
        datankeräys(kysymys, vastaus)
    elif "mikä biisi" == kysymys:
        musatila(kysymys)
        vastaus = "mikä biisi"
        datankeräys(kysymys, vastaus)
    elif "developer" == kysymys:
        sovelluksenkehittajaasetukset()

    elif "tietoa tästä bändistä" == kysymys:
        bandiwiki()
    elif "lopeta" == kysymys:
        teksti="Näkemmiin"
        tekstipuheeksi(teksti)
        vastaus = "lopeta"
        datankeräys(kysymys, vastaus)
        break
    elif "mikä on" in kysymys:
        sanat = kysymys.split()
        kaupunki = None
        for i, sana in enumerate(sanat):
            if sana.lower() == "on" and i < len(sanat) - 1:
                kaupunki = sanat[i+1:]
                break
        if kaupunki:
            wikipediasivu(kaupunki)
        else:
            teksti="niin mitä etsit"
            tekstipuheeksi(teksti)

    elif "sydän" ==  kysymys:
        suosikki()
    else:
      #OpenAi(kysymys) poistettu käytöstä maksumuurin takia
      vastaus = "Ei mitään"
      teksti="Anteeksi, en ymmärtänyt kysymystäsi. Voitko kysyä uudestaan selkeämmin? Todenäköisesti kysymykseesi en osaa vastata"
      tekstipuheeksi(teksti)
      datankeräys(kysymys, vastaus)


#root = Tk()
#chatbot = ChatInterface(root)

#root.mainloop()