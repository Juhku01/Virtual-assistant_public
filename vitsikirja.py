import random
from puhe import tekstipuheeksi


def vitsi():
    luku = random.randint(1, 13)
    if luku == 1:
        kysymys = "miksi röllin vene upposi?"
        vastaus = "Siitä puuttui tilipi-tappi"
    elif luku == 2:
        kysymys="Miksi norsu ei voi pelata korttia?"
        vastaus = "Koska se istuu aina päällä."
    elif luku == 3:
        kysymys ="Miksi pingviinit kävelevät?"
        vastaus = "Koska he eivät osaa ajaa autoa."
    elif luku == 4:
        kysymys= "Mikä on merenneidon lempiväri?"
        vastaus ="Merenvihreä!"
    elif luku == 5:
        kysymys= "Mikä on merenneidon lempiväri?"
        vastaus ="Merenvihreä!"
    elif luku == 6:
        kysymys= "Suomessa on vain 3 kuovilajia "
        vastaus ="Isokuovi, pikkukuovi, liukuovi."
    elif luku == 7:
        kysymys= "Olipa kerran kuningas"
        vastaus ="mutta ei ole toista kertaa."        
    elif luku == 8:
        kysymys= "Mitä James Bond sanoi grillikioskilla?"
        vastaus ="Hampurilainen, kerroshampurilainen."      
    elif luku == 8:
        kysymys= "Milloin yksi kertaa yksi on kaksi?"
        vastaus ="Ei koskaan."
    elif luku == 9:
        kysymys= "Mikä on kaikkein kallein päivä Suomessa?"
        vastaus ="Kaikkein Kallein päivä on 28. tammikuuta."
    elif luku == 10:
        kysymys= "Neljä miestä oli matkalla."
        vastaus ="Kolme otti taksin, John lennon."
    elif luku == 11:
        kysymys= "Miksi kutsutaan koiraa, joka juoksee metsässä?"
        vastaus ="Siksi, että se tulisi kotiin."
    elif luku == 12:
        kysymys= "Olipa kerran sen pituinen se."
        vastaus =""
    else:
        kysymys = "Miksi matemaatikot eivät voi olla surullisia?"
        vastaus = "Koska heidän ongelmat ovat aina ratkaistavissa!"
    
    
    tekstipuheeksi (kysymys)
    if vastaus != "":
        tekstipuheeksi(vastaus)
        return


