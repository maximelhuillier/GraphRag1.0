# GraphRAG Testing System

Système complet de test pour GraphRAG avec upload de données (jusqu'à 100MB), visualisation interactive du graphe de connaissances et interface chatbot.

![GraphRAG System](https://img.shields.io/badge/GraphRAG-Testing%20System-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![Flask](https://img.shields.io/badge/Flask-3.0-red)

## 🚀 Fonctionnalités

### 1. Upload de Données (100MB)
- ✅ Upload par glisser-déposer ou sélection de fichiers
- ✅ Support de multiples formats: TXT, PDF, DOCX, CSV, JSON, MD
- ✅ Traitement de fichiers volumineux (jusqu'à 100MB)
- ✅ Validation automatique des fichiers

### 2. Traitement GraphRAG
- ✅ Extraction automatique d'entités
- ✅ Détection de relations entre entités
- ✅ Construction du graphe de connaissances
- ✅ Indexation pour recherche rapide

### 3. Visualisation Interactive du Graphe
- ✅ Visualisation 3D/2D avec Cytoscape.js
- ✅ Navigation interactive (zoom, pan, sélection)
- ✅ Affichage des métadonnées des nœuds
- ✅ Mise en évidence des relations
- ✅ Statistiques en temps réel

### 4. Interface Chatbot
- ✅ Interrogation en langage naturel
- ✅ Réponses basées sur le graphe de connaissances
- ✅ Affichage des sources
- ✅ Historique des conversations

## 📋 Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)
- Navigateur web moderne (Chrome, Firefox, Safari, Edge)

## 🔧 Installation

### 1. Cloner le repository

```bash
git clone <url-du-repo>
cd GraphRag1.0
```

### 2. Créer un environnement virtuel

```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configuration (Optionnel)

Pour utiliser GraphRAG avec l'API OpenAI (recommandé pour de meilleurs résultats):

```bash
cp .env.example .env
```

Puis éditez `.env` et ajoutez votre clé API OpenAI:

```
OPENAI_API_KEY=sk-your-api-key-here
```

**Note**: Le système fonctionne également sans API OpenAI avec une extraction d'entités simplifiée.

## 🚀 Démarrage Rapide

### Option 1: Lancement manuel

```bash
python app.py
```

### Option 2: Script de démarrage

```bash
chmod +x start.sh
./start.sh
```

L'application sera accessible sur: **http://localhost:5000**

## 📖 Guide d'Utilisation

### Étape 1: Upload des Documents

1. Ouvrez votre navigateur et accédez à `http://localhost:5000`
2. Glissez vos fichiers dans la zone d'upload ou cliquez pour sélectionner
3. Formats supportés: TXT, PDF, DOCX, CSV, JSON, MD
4. Taille max: 100MB au total
5. Cliquez sur "Uploader les fichiers"

### Étape 2: Traitement GraphRAG

1. Une fois les fichiers uploadés, cliquez sur "Traiter avec GraphRAG"
2. Le système va:
   - Découper les documents en chunks
   - Extraire les entités et relations
   - Construire le graphe de connaissances
3. Attendez la fin du traitement (quelques secondes à quelques minutes selon la taille)

### Étape 3: Visualisation du Graphe

Le graphe de connaissances s'affiche automatiquement après le traitement:

- **Nœuds bleus**: Entités extraites
- **Liens verts**: Relations entre entités
- **Taille des nœuds**: Proportionnelle à la fréquence de l'entité

**Interactions**:
- Cliquez sur un nœud pour voir ses détails
- Utilisez la molette pour zoomer
- Cliquez-glissez pour déplacer le graphe
- Bouton "Ajuster": Ajuste le zoom pour voir tout le graphe
- Bouton "Centrer": Centre la vue
- Bouton "Actualiser": Recharge le graphe

### Étape 4: Interroger le Chatbot

1. Dans la section "Chatbot GraphRAG", tapez votre question
2. Exemples de questions:
   - "Quels sont les concepts principaux de mes documents ?"
   - "Qu'est-ce que [terme] dans mes données ?"
   - "Quelles sont les relations entre [A] et [B] ?"
3. Le bot répond en se basant sur le graphe de connaissances
4. Les sources sont affichées sous la réponse

## 📁 Structure du Projet

```
GraphRag1.0/
│
├── app.py                      # Application Flask principale
├── graphrag_processor.py       # Moteur de traitement GraphRAG
├── requirements.txt            # Dépendances Python
├── config.yaml                # Configuration GraphRAG
├── .env.example               # Variables d'environnement exemple
├── start.sh                   # Script de démarrage
│
├── templates/
│   └── index.html             # Interface web principale
│
├── static/
│   ├── css/                   # Styles CSS (générés)
│   └── js/
│       └── app.js             # JavaScript frontend
│
├── uploads/                   # Fichiers uploadés (créé auto)
├── output/                    # Résultats GraphRAG (créé auto)
│   ├── entities.json          # Entités extraites
│   ├── relationships.json     # Relations détectées
│   └── knowledge_graph.graphml # Graphe au format GraphML
│
└── README.md                  # Ce fichier
```

## 🔍 API Endpoints

### `POST /api/upload`
Upload des fichiers

**Body**: FormData avec fichiers
**Response**: Informations sur les fichiers uploadés

### `POST /api/process`
Lance le traitement GraphRAG

**Response**: Résultats du traitement (nombre d'entités, relations, etc.)

### `GET /api/graph`
Récupère le graphe de connaissances

**Response**: Données du graphe au format Cytoscape

### `POST /api/chat`
Envoie une question au chatbot

**Body**: `{"question": "votre question"}`
**Response**: `{"answer": "réponse", "sources": [...]}`

### `GET /api/stats`
Récupère les statistiques

**Response**: Stats sur le graphe (nb nœuds, arêtes, documents, etc.)

### `POST /api/reset`
Réinitialise le système

**Response**: Confirmation de la réinitialisation

## ⚙️ Configuration Avancée

### Paramètres dans `config.yaml`

```yaml
processing:
  chunk_size: 1200           # Taille des chunks de texte
  chunk_overlap: 100         # Chevauchement entre chunks

llm:
  model: "gpt-3.5-turbo"    # Modèle LLM à utiliser
  max_tokens: 500            # Tokens max par requête
  temperature: 0.7           # Créativité (0-1)

graph:
  min_entity_frequency: 2    # Fréquence min pour garder une entité
  min_relationship_weight: 0.1  # Poids min pour les relations
```

## 🐛 Dépannage

### Erreur: "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### Erreur: "Port 5000 already in use"
Changez le port dans `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8000)
```

### Le graphe ne s'affiche pas
1. Vérifiez que vous avez traité des documents
2. Ouvrez la console du navigateur (F12) pour voir les erreurs
3. Cliquez sur "Actualiser" dans la section graphe

### Traitement trop lent
- Réduisez la taille des fichiers
- Modifiez `chunk_size` dans `config.yaml`
- Utilisez moins de fichiers simultanément

## 📊 Exemples de Données

Pour tester rapidement, créez un fichier `test_data.txt`:

```
L'intelligence artificielle transforme le monde des affaires.
Les entreprises adoptent le machine learning pour améliorer leurs processus.
Le deep learning permet de traiter des données complexes.
Les algorithmes d'IA analysent de grandes quantités d'informations.
La transformation digitale nécessite des investissements importants.
```

## 🔒 Sécurité

- ⚠️ N'exposez pas cette application sur internet sans authentification
- ⚠️ Ne commitez jamais votre fichier `.env` avec votre clé API
- ✅ Utilisez HTTPS en production
- ✅ Limitez les tailles de fichiers uploadés
- ✅ Validez et sanitisez les entrées utilisateur

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à:
- Signaler des bugs
- Proposer de nouvelles fonctionnalités
- Améliorer la documentation

## 📝 Licence

MIT License - Voir LICENSE pour plus de détails

## 🙋 Support

Pour toute question ou problème:
1. Consultez la section Dépannage
2. Ouvrez une issue sur GitHub
3. Consultez la documentation GraphRAG officielle

## 🚧 Roadmap

- [ ] Support de plus de formats de fichiers (Excel, PowerPoint)
- [ ] Export du graphe en différents formats
- [ ] Amélioration de l'extraction d'entités
- [ ] Support multi-langues
- [ ] API REST complète
- [ ] Authentification utilisateur
- [ ] Mode collaboratif multi-utilisateurs

## 📚 Ressources

- [Documentation GraphRAG](https://microsoft.github.io/graphrag/)
- [Cytoscape.js](https://js.cytoscape.org/)
- [Flask Documentation](https://flask.palletsprojects.com/)

---

**Bon test avec GraphRAG ! 🚀**
