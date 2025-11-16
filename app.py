"""
GraphRAG Testing System - Main Application
Système complet pour tester GraphRAG avec upload de données, visualisation et chatbot
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
import json
import asyncio
from datetime import datetime
from pathlib import Path
import shutil

# Import GraphRAG processor
from graphrag_processor import GraphRAGProcessor

app = Flask(__name__, static_folder='static', template_folder='templates')
CORS(app)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'output'
app.config['ALLOWED_EXTENSIONS'] = {'txt', 'pdf', 'docx', 'csv', 'json', 'md'}

# Créer les dossiers nécessaires
for folder in [app.config['UPLOAD_FOLDER'], app.config['OUTPUT_FOLDER'], 'static', 'templates']:
    os.makedirs(folder, exist_ok=True)

# Initialiser le processeur GraphRAG
processor = GraphRAGProcessor()


def allowed_file(filename):
    """Vérifie si l'extension du fichier est autorisée"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


@app.route('/')
def index():
    """Page principale de l'application"""
    return render_template('index.html')


@app.route('/api/upload', methods=['POST'])
def upload_files():
    """
    Upload des fichiers de données d'entreprise
    Accepte jusqu'à 100MB de données
    """
    try:
        if 'files[]' not in request.files:
            return jsonify({'error': 'Aucun fichier fourni'}), 400

        files = request.files.getlist('files[]')
        uploaded_files = []
        total_size = 0

        # Nettoyer le dossier uploads
        if os.path.exists(app.config['UPLOAD_FOLDER']):
            shutil.rmtree(app.config['UPLOAD_FOLDER'])
        os.makedirs(app.config['UPLOAD_FOLDER'])

        for file in files:
            if file and file.filename and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)

                file_size = os.path.getsize(filepath)
                total_size += file_size

                uploaded_files.append({
                    'name': filename,
                    'size': file_size,
                    'path': filepath
                })

        if not uploaded_files:
            return jsonify({'error': 'Aucun fichier valide uploadé'}), 400

        return jsonify({
            'message': f'{len(uploaded_files)} fichier(s) uploadé(s) avec succès',
            'files': uploaded_files,
            'total_size': total_size,
            'total_size_mb': round(total_size / (1024 * 1024), 2)
        })

    except Exception as e:
        return jsonify({'error': f'Erreur lors de l\'upload: {str(e)}'}), 500


@app.route('/api/process', methods=['POST'])
def process_data():
    """
    Lance le traitement GraphRAG des données uploadées
    """
    try:
        # Vérifier qu'il y a des fichiers à traiter
        if not os.path.exists(app.config['UPLOAD_FOLDER']) or not os.listdir(app.config['UPLOAD_FOLDER']):
            return jsonify({'error': 'Aucun fichier à traiter. Veuillez d\'abord uploader des fichiers.'}), 400

        # Lancer le traitement GraphRAG de manière asynchrone
        result = asyncio.run(processor.process_documents(app.config['UPLOAD_FOLDER'], app.config['OUTPUT_FOLDER']))

        return jsonify({
            'message': 'Traitement GraphRAG terminé avec succès',
            'result': result
        })

    except Exception as e:
        return jsonify({'error': f'Erreur lors du traitement: {str(e)}'}), 500


@app.route('/api/graph', methods=['GET'])
def get_graph():
    """
    Récupère le graphe de connaissances pour la visualisation
    """
    try:
        graph_data = processor.get_graph_data()

        if not graph_data:
            return jsonify({'error': 'Aucun graphe disponible. Veuillez d\'abord traiter des données.'}), 404

        return jsonify(graph_data)

    except Exception as e:
        return jsonify({'error': f'Erreur lors de la récupération du graphe: {str(e)}'}), 500


@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Endpoint pour le chatbot - interroge le graphe de connaissances
    """
    try:
        data = request.get_json()
        question = data.get('question', '')

        if not question:
            return jsonify({'error': 'Question manquante'}), 400

        # Interroger le graphe avec GraphRAG
        response = asyncio.run(processor.query_graph(question))

        return jsonify({
            'question': question,
            'answer': response['answer'],
            'sources': response.get('sources', []),
            'timestamp': datetime.now().isoformat()
        })

    except Exception as e:
        return jsonify({'error': f'Erreur lors de la requête: {str(e)}'}), 500


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """
    Récupère les statistiques du graphe de connaissances
    """
    try:
        stats = processor.get_statistics()
        return jsonify(stats)

    except Exception as e:
        return jsonify({'error': f'Erreur lors de la récupération des stats: {str(e)}'}), 500


@app.route('/api/reset', methods=['POST'])
def reset_system():
    """
    Réinitialise le système (supprime uploads et output)
    """
    try:
        for folder in [app.config['UPLOAD_FOLDER'], app.config['OUTPUT_FOLDER']]:
            if os.path.exists(folder):
                shutil.rmtree(folder)
            os.makedirs(folder)

        processor.reset()

        return jsonify({'message': 'Système réinitialisé avec succès'})

    except Exception as e:
        return jsonify({'error': f'Erreur lors de la réinitialisation: {str(e)}'}), 500


if __name__ == '__main__':
    print("=" * 60)
    print("GraphRAG Testing System - Démarrage")
    print("=" * 60)
    print("Interface disponible sur: http://localhost:5000")
    print("Fonctionnalités:")
    print("  - Upload de fichiers (jusqu'à 100MB)")
    print("  - Traitement GraphRAG")
    print("  - Visualisation du graphe de connaissances")
    print("  - Chatbot pour interroger le graphe")
    print("=" * 60)

    app.run(debug=True, host='0.0.0.0', port=5000, threaded=True)
