from rich.console import Console
from rich.markdown import Markdown
import utils.util as utility
import modules.analysis as analysis

MARKDOWN = """
# MENU

#### 1. Analyser fichier
#### 2. Quittez

"""

class Interface:
    
    def __init__(self):
        self.console = Console()
        self.show_menu()
    
    def show_menu(self):
        self.console.clear()
        utility.dynamic_center("☺️​ Bienvenue sur My Impression Analysis 📉​","green")
        self.console.print("En quoi puis vous aider aujourd'hui: ")
        self.console.print(Markdown(MARKDOWN))
        self.console.print("\n")
        option = input("Veuillez sélectionner une option: ").strip()
        
        
        while option not in ('1','2'):
            
            try:
                utility.move_up(1)
                utility.clear_line()
                self.console.print("[red bold]OPTION INVALIDE, VEUILLEZ INDEXER L'UN DES INDICES MENUS CI-DESSUS [/red bold]")
                option = input("Veuillez sélectionner une option: ").strip()
                utility.move_up(1)

            except Exception:
                pass
        
        if option == '1':
            self.console.print("")
            utility.dynamic_center("Analyse du fichier...","violet")
            analysis.SentimentAnalysis("reviews.json")
            input("\n\nAppuyer sur la touche entrée pour continuer...\n\n")
            self.show_menu()
            
        if option == '2':
            self.console.clear()
            utility.dynamic_center('🙃​ Merci de nous faire confiance et à bientôt 👋​',"yellow",0.1)
