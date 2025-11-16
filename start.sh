#!/bin/bash

echo "======================================"
echo "GraphRAG Testing System - Démarrage"
echo "======================================"
echo ""

# Vérifier si Python est installé
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé. Veuillez installer Python 3.8 ou supérieur."
    exit 1
fi

echo "✅ Python détecté: $(python3 --version)"
echo ""

# Vérifier si l'environnement virtuel existe
if [ ! -d "venv" ]; then
    echo "📦 Création de l'environnement virtuel..."
    python3 -m venv venv
    echo "✅ Environnement virtuel créé"
    echo ""
fi

# Activer l'environnement virtuel
echo "🔧 Activation de l'environnement virtuel..."
source venv/bin/activate

# Installer les dépendances
echo "📥 Installation des dépendances..."
pip install -q -r requirements.txt
echo "✅ Dépendances installées"
echo ""

# Créer les dossiers nécessaires
echo "📁 Création des dossiers..."
mkdir -p uploads output static/css static/js templates
echo "✅ Dossiers créés"
echo ""

# Créer le fichier .env s'il n'existe pas
if [ ! -f ".env" ]; then
    echo "⚙️  Création du fichier .env..."
    cp .env.example .env
    echo "✅ Fichier .env créé (modifiez-le pour ajouter votre clé API OpenAI)"
    echo ""
fi

# Lancer l'application
echo "======================================"
echo "🚀 Démarrage de l'application..."
echo "======================================"
echo ""
echo "📍 URL: http://localhost:5000"
echo "📖 Documentation: README.md"
echo ""
echo "Pour arrêter l'application, appuyez sur CTRL+C"
echo ""
echo "======================================"
echo ""

python3 app.py
