import wikipedia
from wikipedia.exceptions import PageError, DisambiguationError
from puhe import tekstipuheeksi
import time

def wikipediasivu(sanat):
    wikipedia.set_lang("fi")
    sana = " ".join(sanat)
    try:
        sivu = wikipedia.page(sana)
        summary = wikipedia.summary(sana)
        teksti = "Wikipedian mukaan:" + summary
        rivit = teksti.split("\n")[:5] # käytä vain ensimmäisiä 5 riviä
        for rivi in rivit:
            tekstipuheeksi(rivi)
    except PageError:
        print(f"Wikipedian sivua ei löydy sanalle {sana}")
        return
    except DisambiguationError as e:
        print(f"Useita mahdollisia sivuja sanalle {sana}: {e.options}")
        return
    print("Wikipedian sivun URL-osoite:", sivu.url)