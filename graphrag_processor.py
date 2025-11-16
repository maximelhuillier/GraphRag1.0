"""
GraphRAG Processor - Module de traitement GraphRAG
Gère l'indexation, le stockage et les requêtes sur le graphe de connaissances
"""

import os
import json
import asyncio
from pathlib import Path
from typing import Dict, List, Any, Optional
import pandas as pd
import networkx as nx
from datetime import datetime
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class GraphRAGProcessor:
    """
    Processeur principal pour GraphRAG
    Gère le traitement des documents, la construction du graphe et les requêtes
    """

    def __init__(self):
        self.graph = nx.Graph()
        self.entities = {}
        self.relationships = []
        self.documents = []
        self.embeddings = {}
        self.initialized = False

        # Configuration pour GraphRAG
        self.config = {
            'chunk_size': 1200,
            'chunk_overlap': 100,
            'llm_model': 'gpt-3.5-turbo',
            'embedding_model': 'text-embedding-ada-002',
            'max_tokens': 500,
            'temperature': 0.7
        }

    async def process_documents(self, input_folder: str, output_folder: str) -> Dict[str, Any]:
        """
        Traite les documents et construit le graphe de connaissances

        Args:
            input_folder: Dossier contenant les documents à traiter
            output_folder: Dossier de sortie pour les résultats

        Returns:
            Dictionnaire avec les résultats du traitement
        """
        try:
            logger.info(f"Début du traitement des documents dans {input_folder}")

            # 1. Lire tous les fichiers
            documents = self._read_documents(input_folder)
            logger.info(f"{len(documents)} document(s) chargé(s)")

            if not documents:
                raise ValueError("Aucun document trouvé à traiter")

            # 2. Découper les documents en chunks
            chunks = self._chunk_documents(documents)
            logger.info(f"{len(chunks)} chunks créés")

            # 3. Extraire les entités et relations (simulation)
            # Note: Dans une vraie implémentation, on utiliserait l'API OpenAI
            entities, relationships = self._extract_entities_and_relationships(chunks)
            logger.info(f"{len(entities)} entités extraites, {len(relationships)} relations")

            # 4. Construire le graphe
            self._build_graph(entities, relationships)
            logger.info(f"Graphe construit: {self.graph.number_of_nodes()} nœuds, {self.graph.number_of_edges()} arêtes")

            # 5. Sauvegarder les résultats
            self._save_results(output_folder, entities, relationships, chunks)

            self.initialized = True

            return {
                'status': 'success',
                'documents_processed': len(documents),
                'chunks_created': len(chunks),
                'entities_extracted': len(entities),
                'relationships_found': len(relationships),
                'graph_nodes': self.graph.number_of_nodes(),
                'graph_edges': self.graph.number_of_edges(),
                'timestamp': datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"Erreur lors du traitement: {str(e)}")
            raise

    def _read_documents(self, input_folder: str) -> List[Dict[str, str]]:
        """Lit tous les documents du dossier d'entrée"""
        documents = []
        input_path = Path(input_folder)

        for file_path in input_path.glob('**/*'):
            if file_path.is_file():
                try:
                    # Lire le contenu selon le type de fichier
                    if file_path.suffix.lower() in ['.txt', '.md']:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                    elif file_path.suffix.lower() == '.json':
                        with open(file_path, 'r', encoding='utf-8') as f:
                            data = json.load(f)
                            content = json.dumps(data, indent=2)
                    elif file_path.suffix.lower() == '.csv':
                        df = pd.read_csv(file_path)
                        content = df.to_string()
                    else:
                        # Essayer de lire comme texte
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()

                    documents.append({
                        'filename': file_path.name,
                        'path': str(file_path),
                        'content': content,
                        'size': len(content)
                    })
                except Exception as e:
                    logger.warning(f"Impossible de lire {file_path}: {str(e)}")

        self.documents = documents
        return documents

    def _chunk_documents(self, documents: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        """Découpe les documents en chunks"""
        chunks = []
        chunk_id = 0

        for doc in documents:
            content = doc['content']
            chunk_size = self.config['chunk_size']
            chunk_overlap = self.config['chunk_overlap']

            # Découpage simple par caractères
            for i in range(0, len(content), chunk_size - chunk_overlap):
                chunk_text = content[i:i + chunk_size]

                if len(chunk_text.strip()) > 50:  # Ignorer les chunks trop petits
                    chunks.append({
                        'id': chunk_id,
                        'text': chunk_text,
                        'source': doc['filename'],
                        'start_pos': i,
                        'end_pos': min(i + chunk_size, len(content))
                    })
                    chunk_id += 1

        return chunks

    def _extract_entities_and_relationships(self, chunks: List[Dict[str, Any]]) -> tuple:
        """
        Extrait les entités et relations des chunks
        NOTE: Ceci est une version simplifiée pour la démo
        Une vraie implémentation utiliserait l'API OpenAI/Claude pour l'extraction
        """
        entities = {}
        relationships = []

        # Simulation d'extraction d'entités (mots clés fréquents)
        entity_id = 0
        relation_id = 0

        for chunk in chunks:
            text = chunk['text'].lower()
            words = text.split()

            # Extraire des "entités" (mots de plus de 5 caractères, fréquents)
            word_freq = {}
            for word in words:
                clean_word = ''.join(c for c in word if c.isalnum())
                if len(clean_word) > 5:
                    word_freq[clean_word] = word_freq.get(clean_word, 0) + 1

            # Garder les mots les plus fréquents comme entités
            for word, freq in sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:5]:
                if word not in entities:
                    entities[word] = {
                        'id': entity_id,
                        'name': word.capitalize(),
                        'type': 'CONCEPT',
                        'description': f'Entité extraite: {word}',
                        'source_documents': [chunk['source']],
                        'frequency': freq
                    }
                    entity_id += 1
                else:
                    entities[word]['frequency'] += freq
                    if chunk['source'] not in entities[word]['source_documents']:
                        entities[word]['source_documents'].append(chunk['source'])

        # Créer des relations entre entités proches
        entity_list = list(entities.keys())
        for i, entity1 in enumerate(entity_list):
            for entity2 in entity_list[i + 1:i + 4]:  # Relations avec les 3 entités suivantes
                relationships.append({
                    'id': relation_id,
                    'source': entity1,
                    'target': entity2,
                    'type': 'RELATED_TO',
                    'weight': min(entities[entity1]['frequency'], entities[entity2]['frequency']) / 10.0
                })
                relation_id += 1

        self.entities = entities
        self.relationships = relationships

        return entities, relationships

    def _build_graph(self, entities: Dict, relationships: List[Dict]):
        """Construit le graphe NetworkX"""
        self.graph.clear()

        # Ajouter les nœuds
        for entity_key, entity_data in entities.items():
            self.graph.add_node(
                entity_key,
                **entity_data
            )

        # Ajouter les arêtes
        for rel in relationships:
            if rel['source'] in self.graph and rel['target'] in self.graph:
                self.graph.add_edge(
                    rel['source'],
                    rel['target'],
                    type=rel['type'],
                    weight=rel.get('weight', 1.0)
                )

    def _save_results(self, output_folder: str, entities: Dict, relationships: List, chunks: List):
        """Sauvegarde les résultats du traitement"""
        output_path = Path(output_folder)
        output_path.mkdir(exist_ok=True, parents=True)

        # Sauvegarder les entités
        with open(output_path / 'entities.json', 'w', encoding='utf-8') as f:
            json.dump(entities, f, indent=2, ensure_ascii=False)

        # Sauvegarder les relations
        with open(output_path / 'relationships.json', 'w', encoding='utf-8') as f:
            json.dump(relationships, f, indent=2, ensure_ascii=False)

        # Sauvegarder le graphe au format GraphML
        nx.write_graphml(self.graph, str(output_path / 'knowledge_graph.graphml'))

        logger.info(f"Résultats sauvegardés dans {output_folder}")

    def get_graph_data(self) -> Optional[Dict[str, Any]]:
        """
        Retourne les données du graphe pour la visualisation
        Format compatible avec Cytoscape.js
        """
        if not self.initialized or self.graph.number_of_nodes() == 0:
            return None

        nodes = []
        edges = []

        # Convertir les nœuds
        for node_id, node_data in self.graph.nodes(data=True):
            nodes.append({
                'data': {
                    'id': str(node_id),
                    'label': node_data.get('name', str(node_id)),
                    'type': node_data.get('type', 'ENTITY'),
                    'frequency': node_data.get('frequency', 1),
                    'description': node_data.get('description', ''),
                    'sources': node_data.get('source_documents', [])
                }
            })

        # Convertir les arêtes
        for source, target, edge_data in self.graph.edges(data=True):
            edges.append({
                'data': {
                    'id': f"{source}-{target}",
                    'source': str(source),
                    'target': str(target),
                    'label': edge_data.get('type', 'RELATED_TO'),
                    'weight': edge_data.get('weight', 1.0)
                }
            })

        return {
            'elements': {
                'nodes': nodes,
                'edges': edges
            },
            'stats': {
                'total_nodes': len(nodes),
                'total_edges': len(edges)
            }
        }

    async def query_graph(self, question: str) -> Dict[str, Any]:
        """
        Interroge le graphe de connaissances avec une question

        NOTE: Version simplifiée pour la démo
        Une vraie implémentation utiliserait GraphRAG avec RAG complet
        """
        if not self.initialized:
            return {
                'answer': "Le système n'est pas initialisé. Veuillez d'abord traiter des documents.",
                'sources': []
            }

        # Recherche simple dans les entités
        question_lower = question.lower()
        relevant_entities = []

        for entity_key, entity_data in self.entities.items():
            if entity_key in question_lower or any(word in entity_key for word in question_lower.split()):
                relevant_entities.append(entity_data)

        if not relevant_entities:
            return {
                'answer': f"Je n'ai pas trouvé d'informations pertinentes pour répondre à '{question}' dans le graphe de connaissances actuel.",
                'sources': []
            }

        # Construire une réponse basée sur les entités trouvées
        answer_parts = [f"Voici ce que j'ai trouvé concernant votre question '{question}':"]

        for entity in relevant_entities[:5]:  # Top 5 entités
            answer_parts.append(
                f"- {entity['name']} (mentionné {entity['frequency']} fois, type: {entity['type']})"
            )

        sources = list(set([doc for entity in relevant_entities for doc in entity.get('source_documents', [])]))

        return {
            'answer': '\n'.join(answer_parts),
            'sources': sources,
            'relevant_entities': len(relevant_entities)
        }

    def get_statistics(self) -> Dict[str, Any]:
        """Retourne les statistiques du graphe"""
        if not self.initialized:
            return {'status': 'not_initialized'}

        return {
            'status': 'initialized',
            'documents': len(self.documents),
            'entities': len(self.entities),
            'relationships': len(self.relationships),
            'graph_nodes': self.graph.number_of_nodes(),
            'graph_edges': self.graph.number_of_edges(),
            'graph_density': nx.density(self.graph) if self.graph.number_of_nodes() > 0 else 0,
            'avg_degree': sum(dict(self.graph.degree()).values()) / self.graph.number_of_nodes() if self.graph.number_of_nodes() > 0 else 0
        }

    def reset(self):
        """Réinitialise le processeur"""
        self.graph.clear()
        self.entities = {}
        self.relationships = []
        self.documents = []
        self.embeddings = {}
        self.initialized = False
        logger.info("Processeur GraphRAG réinitialisé")
