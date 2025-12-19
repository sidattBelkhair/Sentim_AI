from django.shortcuts import render
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.datasets import imdb
from deep_translator import GoogleTranslator

# Charger le modèle
model = load_model('sentiment_model.h5')
word_index = imdb.get_word_index()
MAX_WORDS = 10000 # La limite fixée lors de l'entraînement

def analyze_sentiment(request):
    result = None
    score = 0
    original_text = ""
    translated_text = ""
    
    if request.method == 'POST':
        original_text = request.POST.get('review', '')
        
        try:
            # 1. TRADUCTION ET VÉRIFICATION
            translated_text = GoogleTranslator(source='auto', target='en').translate(original_text)
            
            # Affiche dans le terminal de VS Code pour vérification immédiate
            print(f"\n--- DEBUG TRADUCTION ---")
            print(f"ORIGINAL: {original_text}")
            print(f"ANGLAIS : {translated_text}")
            print(f"------------------------\n")

            # 2. PRÉTRAITEMENT SÉCURISÉ (Correction de l'erreur 500)
            words = translated_text.lower().split()
            sequence = []
            for w in words:
                idx = word_index.get(w, 2) + 3 # 2 est l'index pour 'unknown'
                # SÉCURITÉ : On vérifie que l'index ne dépasse pas 10000
                if idx < MAX_WORDS:
                    sequence.append(idx)
                else:
                    sequence.append(2) # On remplace par le token 'unknown'
            
            padded = pad_sequences([sequence], maxlen=200)
            
            # 3. PRÉDICTION
            prediction = model.predict(padded)[0][0]
            score = int(prediction * 100)
            result = "POSITIF" if prediction > 0.5 else "NÉGATIF"
            
        except Exception as e:
            print(f"Erreur lors du traitement : {e}")
            result = "ERREUR"

    return render(request, 'index.html', {
        'result': result, 
        'score': score, 
        'text': original_text,
        'translated': translated_text # On envoie la traduction à l'interface
    })