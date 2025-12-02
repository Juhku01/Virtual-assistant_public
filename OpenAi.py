import openai
import re
from puhe import tekstipuheeksi 
API_KEY = '' #OpenAI Api-avain tähän
openai.api_key = API_KEY

def OpenAi(kysymys):
    prompt=''''''+kysymys+''''''
    kysymys = kysymys.split()
    model = 'text-davinci-003'
    response = openai.Completion.create (
            prompt=prompt,
            model=model,
            max_tokens=500,
            temperature=0.2,
            n=1,
            
        )
        
        
      

    for result in response.choices:
        if re.search("Python", kysymys, re.IGNORECASE or "koodi", kysymys, re.IGNORECASE):
                teksti="haluat näköjään pätkän koodista, haluatko sen eriliseen tekstitiedostoon?"
                tekstipuheeksi(teksti)
                Haluatko=str(input("Haluatko:"))
                if Haluatko == "kyllä":
                    teksti = result.text
                    file1 = open("Koodaus.txt","a")
                    file1.write(teksti)
                    return
        teksti = result.text

        tekstipuheeksi(teksti)
