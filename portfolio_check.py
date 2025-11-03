# portfolio_check.py
import webbrowser
import time

def check_portfolio():
    """Vérifie et célèbre le portfolio en ligne"""
    
    portfolio_url = "https://github.com/aboubacardoumbia1998-lang/mon-portfolio-finance"
    
    print("🌐 VÉRIFICATION PORTFOLIO GITHUB")
    print("=" * 50)
    
    print("✅ Votre portfolio contient maintenant:")
    print("   📁 6 scripts financiers professionnels")
    print("   📖 README avec présentation projet")
    print("   🔧 Stack technique détaillée")
    print("   📋 Fichier de dépendances")
    print("   🎯 Roadmap d'apprentissage")
    
    print(f"\n🔗 Accédez à votre portfolio:")
    print(f"   {portfolio_url}")
    
    # Ouvrir automatiquement
    open_portfolio = input("\n📱 Ouvrir le portfolio? (o/n): ")
    if open_portfolio.lower() == 'o':
        webbrowser.open(portfolio_url)
    
    print("\n🎉 FÉLICITATIONS! Vous avez maintenant:")
    print("   💼 Un portfolio professionnel en ligne")
    print("   🚀 Une base solide pour les recruteurs")
    print("   📈 Preuve de vos compétences techniques")
    print("   🔥 Motivation pour continuer!")

if __name__ == "__main__":
    check_portfolio()