from requests_html import HTMLSession
from datetime import datetime
from datetime import date, timedelta
from puhe import tekstipuheeksi

kaupunki =""
toinenkaupunki = ""



def saaennuste(saakapunki):
    
    teksti = f"Haetaan kaupunkia: {saakapunki}..."
    tekstipuheeksi(teksti)
    
    s = HTMLSession()
    today = date.today()
    d = today.strftime("%d/%m")  
   
    i = 0
    while i <=0:
        paiva = today + timedelta(i)  
        url = f'https://www.google.com/search?q=weather+{saakapunki}+{paiva}'
        r= s.get(url, headers={'User-Agnet':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36 Edg/110.0.1587.41'})
        temp = r.html.find('span#wob_tm', first=True)
        if temp is not None:
            temp = r.html.find('span#wob_tm', first=True).text
        else:
            print("tietoa ei ole saatavilla kaupungista "+saakapunki)
            return
        unit = r.html.find('div.vk_bk.wob-unit span.wob_t', first=True).text
        desc = r.html.find('div.VQF4g', first=True).find('span#wob_dc', first=True).text
        mahdo = r.html.find('div.wtsRwe', first=True).find('span#wob_pp', first=True).text
        Ilman = r.html.find('div.wtsRwe', first=True).find('span#wob_hm', first=True).text
        Tuuli = r.html.find('div.wtsRwe', first=True).find('span#wob_ws', first=True).text
        dayandtime = r.html.find('div.wob_dts', first=True).find('div', first=True).text
       
        print("-------------------------")
        pvm = str(paiva)
        paiva = str(dayandtime)
        lampo = str(temp) and str(unit)
        tekstipuheeksi("Päivä: "+pvm +" "+ dayandtime+"\n"+ "Lämpö: "+ temp+lampo+" "+desc+"\n"+  "Sateen mahdollisuus: "+ mahdo+"\n"+"Ilmankosteus: "+Ilman+"\n"+"Tuuli: "+Tuuli)

        i +=1
        

        