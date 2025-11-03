# graphique_tesla.py
import yfinance as yf
import matplotlib.pyplot as plt

print("🎨 Création du premier graphique...")

# Données
data = yf.download('TSLA', period='3mo')

# Configuration du style
plt.style.use('seaborn-v0_8')
plt.figure(figsize=(12, 6))

# Graphique des prix
plt.plot(data.index, data['Close'], linewidth=2, color='red', label='Prix Tesla')
plt.title('📈 Évolution du prix de Tesla (3 mois)', fontsize=14, fontweight='bold')
plt.ylabel('Prix ($)')
plt.xlabel('Date')
plt.legend()
plt.grid(True, alpha=0.3)

# Sauvegarde
plt.savefig('tesla_3mois.png', dpi=300, bbox_inches='tight')
plt.show()

print("✅ Graphique sauvegardé comme 'tesla_3mois.png'")
print(f"💰 Prix actuel: ${data['Close'].iloc[-1]:.2f}")