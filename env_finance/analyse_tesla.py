# analyse_tesla.py - VERSION CORRIGÉE
import yfinance as yf
import pandas as pd

print("🚀 ANALYSE TESLA - Version corrigée")

# Récupération données
data = yf.download('TSLA', period='1mo')
print(f"✅ {len(data)} jours de trading récupérés")

# Affichage PROPRE des données
print("\n📊 5 derniers jours de trading :")
print(data.tail())

# Dernier prix - METHODE CORRECTE
dernier_prix = data['Close'].iloc[-1]
print(f"\n💰 Dernier prix Tesla: ${dernier_prix:.2f}")

# Statistiques basiques
print(f"📈 Plus haut: ${data['High'].max():.2f}")
print(f"📉 Plus bas: ${data['Low'].min():.2f}")
print(f"📦 Volume moyen: {data['Volume'].mean():.0f} actions/jour")