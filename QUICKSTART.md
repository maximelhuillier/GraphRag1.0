# 🚀 Guide de Démarrage Rapide - GraphRAG Testing System

## Installation en 3 étapes

### 1️⃣ Installation des dépendances

```bash
# Créer un environnement virtuel
python3 -m venv venv

# Activer l'environnement (Linux/Mac)
source venv/bin/activate

# Activer l'environnement (Windows)
venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt
```

### 2️⃣ Configuration (Optionnel)

```bash
# Copier le fichier de configuration exemple
cp .env.example .env

# Éditer .env et ajouter votre clé API OpenAI (optionnel)
# Le système fonctionne aussi sans clé API avec extraction simplifiée
```

### 3️⃣ Lancement

```bash
# Option A: Script de démarrage automatique
./start.sh

# Option B: Lancement manuel
python app.py
```

Ouvrez votre navigateur: **http://localhost:5000**

---

## 🎯 Premier Test en 5 Minutes

### Étape 1: Créer un fichier de test

Créez un fichier `test_entreprise.txt`:

```
Notre entreprise XYZ Corp est spécialisée dans l'intelligence artificielle.
Nous développons des solutions de machine learning pour l'industrie.
Notre équipe de data scientists travaille sur des projets innovants.
Le département R&D collabore avec les universités.
Nous utilisons Python et TensorFlow pour nos développements.
Notre CEO, Marie Dupont, dirige l'entreprise depuis 2020.
Le CTO, Jean Martin, supervise tous les projets techniques.
Nos clients incluent des grandes entreprises du CAC 40.
```

### Étape 2: Upload et traitement

1. Ouvrez http://localhost:5000
2. Glissez `test_entreprise.txt` dans la zone d'upload
3. Cliquez sur "Uploader les fichiers"
4. Cliquez sur "Traiter avec GraphRAG"
5. Attendez quelques secondes

### Étape 3: Visualisation

Le graphe de connaissances s'affiche automatiquement:
- **Entités détectées**: entreprise, intelligence artificielle, machine learning, etc.
- **Relations**: Connexions entre les concepts
- **Interactions**: Cliquez sur les nœuds pour voir les détails

### Étape 4: Interroger le chatbot

Testez ces questions:
- "Qui est le CEO ?"
- "Quelles technologies utilise l'entreprise ?"
- "Quel est le domaine d'activité ?"

---

## 📊 Tester avec vos Propres Données

### Formats supportés
- ✅ **TXT**: Fichiers texte simples
- ✅ **CSV**: Données tabulaires
- ✅ **JSON**: Données structurées
- ✅ **MD**: Documentation Markdown
- ✅ **PDF**: Documents (nécessite pdfplumber)
- ✅ **DOCX**: Documents Word (nécessite python-docx)

### Recommandations

**Pour de meilleurs résultats**:
- Utilisez des textes bien structurés
- Évitez les fichiers trop petits (<500 caractères)
- Combinez plusieurs documents sur le même sujet
- Maximum 100MB au total

**Exemples de données d'entreprise**:
- Rapports d'activité
- Documentation technique
- Emails et communications
- Bases de connaissances
- Procédures et processus
- Articles de blog
- Transcriptions de réunions

---

## 🔧 Commandes Utiles

### Réinitialiser le système
Utilisez le bouton "Réinitialiser" dans l'interface ou:
```bash
curl -X POST http://localhost:5000/api/reset
```

### Vérifier les statistiques
```bash
curl http://localhost:5000/api/stats
```

### Télécharger le graphe
Le graphe est sauvegardé dans `output/knowledge_graph.graphml`

---

## ⚡ Astuces

### 1. Améliorer les résultats
- Ajoutez votre clé API OpenAI dans `.env` pour une meilleure extraction
- Augmentez `chunk_size` dans `config.yaml` pour des documents longs
- Ajustez `min_entity_frequency` pour filtrer les entités rares

### 2. Performance
- Traitez les documents par lots de 10-20MB
- Utilisez le format TXT ou MD pour un traitement plus rapide
- Activez le cache dans `config.yaml`

### 3. Visualisation
- Utilisez "Ajuster" pour voir tout le graphe
- Double-cliquez sur un nœud pour le centrer
- Utilisez CTRL+Molette pour zoomer rapidement

---

## 🐛 Problèmes Fréquents

### Le graphe est vide
**Solution**: Assurez-vous d'avoir cliqué sur "Traiter avec GraphRAG" après l'upload

### Erreur "No module named 'X'"
**Solution**:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Le traitement prend trop de temps
**Solution**:
- Réduisez la taille des fichiers
- Vérifiez votre connexion si vous utilisez l'API OpenAI

### Erreur 500 lors du traitement
**Solution**:
- Vérifiez les logs dans le terminal
- Assurez-vous que vos fichiers sont dans un format supporté
- Testez avec un fichier plus petit

---

## 📚 Prochaines Étapes

1. ✅ **Testez avec vos données** réelles d'entreprise
2. 📖 **Lisez le README.md** pour la documentation complète
3. ⚙️ **Configurez config.yaml** selon vos besoins
4. 🔑 **Ajoutez une clé API OpenAI** pour de meilleurs résultats
5. 🚀 **Explorez l'API** pour intégrer dans vos applications

---

## 💡 Exemples d'Utilisation

### Cas d'usage 1: Base de connaissances entreprise
Uploadez tous vos documents internes pour créer un graphe de connaissances interrogeable

### Cas d'usage 2: Analyse de corpus
Analysez un ensemble de documents pour identifier les concepts clés et leurs relations

### Cas d'usage 3: Documentation technique
Transformez votre documentation en graphe navigable

### Cas d'usage 4: Veille concurrentielle
Analysez des rapports et articles pour extraire insights et tendances

---

**Besoin d'aide ?** Consultez README.md ou ouvrez une issue sur GitHub

**Bon test ! 🎉**
