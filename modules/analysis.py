import os
import pandas as pd
import re
from datetime import datetime
from rich.console import Console
from rich.progress import Progress,TextColumn,BarColumn,MofNCompleteColumn,TimeRemainingColumn
from utils.util import basisque_analysis

class SentimentAnalysis:
    
    def __init__(self,file_name=None):
        
        # Nom du fichier à analyser
        self.file_name = file_name
        
        # Chemin du ficher à analyser
        self.file_path= f"files/{file_name}"
        
        # Création de la console
        self.console = Console() 
        
        try:
            self.df = pd.read_json(self.file_path)
            self.analysis_sentiments()
        except FileNotFoundError:
            self.console.print("File not found")
        
    # Méthode pour l'analyse d'une impression
    
    
    # Méthode pour l'analyse des Impression dans un fichier
    
    def analysis_sentiments(self):
        try:
            feels = []
            reviews = self.df['review_text']
            pattern_special = r'^[^a-zA-Z0-9]+$'
            # Définition des features de la progress bar
            
            with Progress(
                TextColumn("[blue bold] {task.description}"),
                BarColumn(),
                TimeRemainingColumn(),
                MofNCompleteColumn()
            ) as progress:
                
                # Nombre d'avis total
                
                total_review =len(reviews)
                
                task_id = progress.add_task("Analyse des Impression...",total=total_review)
            
                for review in reviews:
                    # analyse de l'avis
                    review_label= basisque_analysis(review)
                    
                    if bool(re.fullmatch(pattern_special, review)):
                        feels.append("Neutre")
                    
                    elif review == "":
                        feels.append("Neutre")
                    elif review_label in ("1 star","2 stars"):
                        feels.append("Negative")
                    elif review_label in ("4 stars","5 stars"):
                        feels.append("Positive")
                    elif review_label == "3 stars":
                        feels.append("Neutre")
                        
                    progress.update(task_id,advance=1)
                
                # Définition d'une dataframe pour les avis
                stat = pd.DataFrame({'sentiments': feels})
                
                # Permet d'obtenir un tableau contenant les avis et leur nombre d'occurence
                sentiment_counts = stat['sentiments'].value_counts()
                
                # Retourne le nombre d'occurrence positive 
                stat_positive = (sentiment_counts.get('Positive', 0) / total_review) * 100
                
                # Retourne le nombre d'occurrence negative
                stat_negative = (sentiment_counts.get('Negative', 0) / total_review) * 100
                
                # Retourne le nombre d'occurrence neutre
                stat_neutre = (sentiment_counts.get('Neutre', 0) / total_review) * 100
                
                self.console.print("[yellow bold] Résultats de l'analyse : [/yellow bold] \n")
                self.console.print(f"[green bold] Avis Positifs [/green bold]: {stat_positive}%")
                self.console.print(f"[violet] Avis négatifs [/violet]: {stat_negative}%")
                self.console.print(f"[yellow bold] Avis neutre [/yellow bold]: {stat_neutre}%")
                
                # Formatage de la date jour_mois_année_heure_minutes_seconde 
                file_date_report = datetime.now().strftime("%d_%m_%Y_%H_%M_%S")
                
                # création de répertoire
                file_path=f"Rapport_du_{file_date_report}"
                
                # lancement du script pour la création du répertoire
                os.system(f"utils/manage_reports.sh {file_date_report}")
                
                # création du rapport text
                self.summary_report(f"files/{file_path}/summary.txt",total_review,{ "Positive" : f"{stat_positive}%",
                                                "Negative" : f"{stat_negative}%",
                                                "Neutre" : f"{stat_neutre}%"})
                
                self.df['sentiments_final'] = stat["sentiments"]
                
                
                #création du rapport csv
                self.df.to_csv(f"files/{file_path}/results.csv", index=False)                                   
            
                
        except Exception:
            self.console.print("An error occured")
        
    # Rédaction Rapport prenant en compte le nombre de commentaires analysés, les stats et la date de synthèse
    
    def summary_report(self,path,nb_analysis,stats):
        try:
            with open(path,'w') as file:
                file.writelines([f"{datetime.now()} \n",f"{nb_analysis} \n",f"{stats} \n",'__' * 10 +"\n" ])            
        except FileNotFoundError:
            self.console.print("File not found")
            
        