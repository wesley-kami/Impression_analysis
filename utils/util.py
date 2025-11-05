"""
    dynamic_center function : Permet l'apparition dynamique de texte
        paramètres : text(string), color(string), delay(int)
            text: le texte qui fera son apparition dynamique
            color: définit la couleur du texte en question
            delay: c'est le delai d'apparition des charactères par seconde
            
    move_up function : permet de déplacer le curseur sur la ligne précédente du terminal
        paramètres : n(int)
            n représente le nombre n de lignes précédentes à atteindre
            
    clear_line : permet de supprimer une ligne
        
"""

import os
import time
from rich.console import Console
from transformers import pipeline
from transformers import logging

# Annule les log WARNING lié à transformers
logging.set_verbosity_error()

def dynamic_center(text: str, color: str, delay=0.05):
    
    console = Console()
    
    console.clear()
    
    text_lenght = len(text)
    
    window_length = os.get_terminal_size().columns
    
    start_queu = int((window_length-text_lenght)/2)   
    
    console.print("\n")
    
    console.print(" " * start_queu, end="")
    
    for char in text:
        console.print(f"[{color}]{char}[/{color}]",end="")
        time.sleep(delay)
        
    console.print("\n")
    
def basisque_analysis(text):
        # Définition du model d'analyse
        analyzer = pipeline(
                        "sentiment-analysis",
                        model="nlptown/bert-base-multilingual-uncased-sentiment",
                        tokenizer="nlptown/bert-base-multilingual-uncased-sentiment"
                        )
        
        # score et label analyse 
            
        result = analyzer(text)
        
        return result[0]['label']

def move_up(n):
    print(f"\033[{n}A", end="")
    
def clear_line():
    print(f"\033[2K", end="")