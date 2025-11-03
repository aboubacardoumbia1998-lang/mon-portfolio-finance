# test_yfinance.py - VERSION SIMPLIFIÉE
import yfinance as yf

print("🎯 Test de yfinance...")

# Test ultra-simple
try:
    # Données Tesla sur 1 mois
    data = yf.download('TSLA', period='1mo')
    print("✅ yfinance fonctionne !")
    print(f"📊 {len(data)} jours de données récupérés")
    print(f"💰 Dernier prix Tesla: ${data['Close'][-1]:.2f}")
    
except Exception as e:
    print(f"❌ Erreur: {e}")
    print("🔧 Vérifiez l'installation de yfinance")