from utils.util import basisque_analysis


def evaluation_positivite(text):
    
    feels = "Positive" if basisque_analysis(text) in ("4 stars","5 stars") else ""
    
    assert feels == "Positive"
    
def evaluation_negativite(text):
    
    feels = "Negative" if basisque_analysis(text) in ("1 star","2 stars") else ""
    
    assert feels == "Negative"
    
def evaluation_neutralite(text):
    
    feels = "Neutre" if basisque_analysis(text) == "3 stars" else ""
    assert feels == "Neutre"
    

def test_evaluation_positivite_de_j_aime():
    
    evaluation_positivite("J'aime")
    
def test_evaluation_negativite_de_detester():
   evaluation_negativite("Je déteste ce produit")
    
def test_evaluation_positive_emoji_smiley():
    evaluation_positivite("😊​")
    
def test_evaluation_negative_emoji_triste():
    evaluation_negativite("😢​​")

def test_evaluation_positive_text_smiley():
    evaluation_positivite(":)")
    
def test_evaluation_negative_text_sad():
    evaluation_negativite("(T_T)")
    
def test_evaluation_neutralite_des_nombres():
    
    evaluation_neutralite("1027")
    
def test_evaluation_neutralite_des_caracteres_speciaux():
    evaluation_neutralite('je déteste `/*-&#`[{}]')
    
def test_evaluation_neutre_des_chaines_vide():
    evaluation_neutralite("")
    
def test_evaluation_positive_de_longues_chaines():
    evaluation_positivite("C'est un produit formidable qui a su me satisfaire pendant un bon moment, un grand merci aux producteurs")
    
def test_evaluation_negativite_sur_metaphores():
    evaluation_negativite("Mon cœur est un colis retour à l'envoyeur,étiqueté « fragile » mais déjà fendu en deux.")