from requests_html import HTMLSession
from puhe import tekstipuheeksi


language = 'fi'
kerto2 = 1

def uutiset():

    session = HTMLSession()
    r = session.get('https://www.is.fi/')
    otsikot = r.html.find('.block')
    teksti = 'Uutisista hyvää päivää'
    tekstipuheeksi(teksti)
    teksti = 'Ladataan uutiset...'
    tekstipuheeksi(teksti)
    for otsikko in otsikot:
        if "MAINOS:" in otsikko.text or "IS SEURAA" in otsikko.text:
            continue
        if otsikko.text is not None and otsikko.text.strip() != "":
            tekstipuheeksi(otsikko.text)
        print("-----")
    teksti = 'Uutiset teille tarjosi Ilta-Sanomat'
    tekstipuheeksi(teksti)