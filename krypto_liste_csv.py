import requests
from requests.adapters import HTTPAdapter
from urllib3.util import Retry
import pandas as pd

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

url = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin,ethereum,solana"
retry_strategie = Retry(
    total=4,
    backoff_factor=2,
    status_forcelist=[500, 502, 503, 504, 505],
    raise_on_status=False
)
session = requests.Session()
adapter = HTTPAdapter(max_retries=retry_strategie)
session.mount("http://", adapter)
session.mount("https://", adapter)

try:
	response = session.get(url, headers=headers, timeout=10)
	print("Status:", response.status_code)
	print("Länge:", len(response.text))
	if response.status_code == 200:
	   	print("Erfolgreich!")
	   	daten = response.json()
	   	krypto_liste = []
	   	for krypto in daten:
	   	   krypto_liste.append({
	   	   'Name': krypto['name'],
	   	   'Preis (USD)': krypto['current_price'],
	   	   'Market Cap': krypto['market_cap'],
	   	   'Änderung 24h (%)': krypto['price_change_percentage_24h']
	   	   })
	   	   if krypto_liste:
	   	   		df = pd.DataFrame(krypto_liste)
	   	   		df = df.sort_values(by='Preis (USD)', ascending=False)
	   	   		df.to_csv('krypto_preise.csv', index=False, sep=';', encoding='utf-8-sig')
	   	   		print("Erfolgreich! Die Datei 'krypto_preise.csv' wurde gespeichert.")
	   	   		print(df)
	   	   else:
	   	   		print("Es wurden keine Produkte gefunden")
	else:
		print(f"Fehler: {response.status_code}")
except Exception as e:
	print("Fehler:", str(e))
