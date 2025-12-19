# 🎬 SentIA : Analyseur de Sentiment Multi-langue

**SentIA** est une plateforme d'intelligence artificielle capable d'analyser la polarité d'un texte (Positif/Négatif) en temps réel, supportant nativement le **Français**, l'**Arabe** et l'**Anglais**.


## 🌟 Points Forts
- **Intelligence Multi-langue :** Intégration de `deep-translator` pour traiter les avis internationaux.
- **Haute Précision :** Modèle LSTM atteignant **92.7%** de précision sur le dataset IMDb.
- **Pre-processing Robuste :** Nettoyage automatique des textes (suppression de la ponctuation et normalisation).
- **Interface Web :** Développée avec Django et Bootstrap 5 pour un rendu professionnel.

## 🏗️ Architecture Technique
- **Modèle :** Réseau de neurones récurrents (**LSTM**) avec couche d'Embedding (10,000 mots).
- **Backend :** Django 6.0 gérant l'inférence du modèle `.h5`.
- **Frontend :** HTML5/CSS3 avec une barre de progression dynamique pour le score de confiance.

## 🛠️ Installation Rapide
```bash
# Clonez le repo
git clone [https://github.com/sidattBelkhair/Sentim_AI.git](https://github.com/sidattBelkhair/Sentim_AI.git)
cd Sentim_AI

# Installez les dépendances
pip install -r requirements.txt

# Lancez l'application
python manage.py runserver
