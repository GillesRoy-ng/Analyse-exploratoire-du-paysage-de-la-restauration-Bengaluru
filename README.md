### Auteur
Nguiffo Gilles Roy NGUG220060400
Meijomo Hilary Alexandra MEIJM28530300

# Analyse exploratoire des restaurants de Bangalore (Zomato)

##  Description du projet
Ce projet vise à réaliser une **analyse exploratoire de données (AED)** à partir
du jeu de données *Zomato Bangalore Restaurants*.  
L’objectif est de mieux comprendre les facteurs associés à la **popularité des
restaurants**, à la **satisfaction des clients** et à certaines
**caractéristiques économiques**, à l’aide de visualisations et de statistiques
descriptives.

Le projet se compose de deux parties complémentaires :
- un **notebook Jupyter** pour l’analyse exploratoire complète,
- une **application Streamlit** permettant une exploration interactive des
résultats principaux.

---

##  Jeu de données
- **Source** : Kaggle – *Zomato Bangalore Restaurants*
- **Lien** : https://www.kaggle.com/datasets/himanshupoddar/zomato-bangalore-restaurants
- **Description** : Informations sur plus de 50 000 restaurants (votes, notes,
  coût moyen, type de restaurant, services numériques, etc.).

Le fichier `zomato.csv` est téléchargé automatiquement depuis Kaggle à l’aide de
la librairie `kagglehub`.

---

##  Contenu du projet
├── eda_zomato_bengaluru.ipynb # Analyse exploratoire complète (AED)
├── app.py # Application Streamlit interactive
└── README.md # Documentation du projet


###  Analyse exploratoire (Notebook)
Le notebook contient :
- inspection initiale des données,
- analyse univariée, bivariée et multivariée,
- visualisations avec Matplotlib, Seaborn et Plotly,
- interprétations et conclusions,
- limites de l’étude et pistes d’amélioration.

###  Application Streamlit
L’application Streamlit permet :
- de filtrer les restaurants (commande en ligne, localisation),
- de visualiser des indicateurs clés (nombre de restaurants, note moyenne,
  votes moyens),
- d’explorer de manière interactive les relations entre :
  - popularité et note,
  - coût moyen et popularité.

### Lancer l’application Streamlit
streamlit run app.py

### Technologies utilisées
Python

Pandas / NumPy : manipulation des données

Matplotlib & Seaborn : visualisations statistiques

Plotly : visualisations interactives

Streamlit : application web interactive

KaggleHub : téléchargement automatique du dataset




