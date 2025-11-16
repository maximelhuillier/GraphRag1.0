# Guide API - GraphRAG Testing System

Documentation complète de l'API REST du système GraphRAG.

## Base URL

```
http://localhost:5000/api
```

---

## Endpoints

### 1. Upload de Fichiers

**POST** `/api/upload`

Upload des fichiers de données pour le traitement GraphRAG.

#### Request

**Content-Type**: `multipart/form-data`

**Body Parameters**:
- `files[]`: Array de fichiers (required)

**Limites**:
- Taille maximale totale: 100 MB
- Formats supportés: .txt, .pdf, .docx, .csv, .json, .md

#### Response

**Success (200)**:
```json
{
  "message": "5 fichier(s) uploadé(s) avec succès",
  "files": [
    {
      "name": "document1.txt",
      "size": 1024,
      "path": "uploads/document1.txt"
    }
  ],
  "total_size": 5120,
  "total_size_mb": 0.05
}
```

**Error (400/500)**:
```json
{
  "error": "Aucun fichier valide uploadé"
}
```

#### Exemple cURL

```bash
curl -X POST http://localhost:5000/api/upload \
  -F "files[]=@document1.txt" \
  -F "files[]=@document2.txt"
```

#### Exemple Python

```python
import requests

files = [
    ('files[]', open('document1.txt', 'rb')),
    ('files[]', open('document2.txt', 'rb'))
]

response = requests.post('http://localhost:5000/api/upload', files=files)
print(response.json())
```

#### Exemple JavaScript

```javascript
const formData = new FormData();
formData.append('files[]', file1);
formData.append('files[]', file2);

fetch('http://localhost:5000/api/upload', {
  method: 'POST',
  body: formData
})
.then(response => response.json())
.then(data => console.log(data));
```

---

### 2. Traitement GraphRAG

**POST** `/api/process`

Lance le traitement GraphRAG des fichiers uploadés.

#### Request

Aucun paramètre requis (traite les fichiers dans le dossier uploads).

#### Response

**Success (200)**:
```json
{
  "message": "Traitement GraphRAG terminé avec succès",
  "result": {
    "status": "success",
    "documents_processed": 5,
    "chunks_created": 45,
    "entities_extracted": 120,
    "relationships_found": 85,
    "graph_nodes": 120,
    "graph_edges": 85,
    "timestamp": "2024-01-15T10:30:00.000Z"
  }
}
```

**Error (400/500)**:
```json
{
  "error": "Aucun fichier à traiter. Veuillez d'abord uploader des fichiers."
}
```

#### Exemple cURL

```bash
curl -X POST http://localhost:5000/api/process
```

#### Exemple Python

```python
import requests

response = requests.post('http://localhost:5000/api/process')
result = response.json()
print(f"Entités extraites: {result['result']['entities_extracted']}")
```

---

### 3. Récupération du Graphe

**GET** `/api/graph`

Récupère le graphe de connaissances au format Cytoscape.

#### Response

**Success (200)**:
```json
{
  "elements": {
    "nodes": [
      {
        "data": {
          "id": "entity1",
          "label": "Intelligence Artificielle",
          "type": "CONCEPT",
          "frequency": 15,
          "description": "Entité extraite: intelligence artificielle",
          "sources": ["document1.txt", "document2.txt"]
        }
      }
    ],
    "edges": [
      {
        "data": {
          "id": "entity1-entity2",
          "source": "entity1",
          "target": "entity2",
          "label": "RELATED_TO",
          "weight": 0.8
        }
      }
    ]
  },
  "stats": {
    "total_nodes": 120,
    "total_edges": 85
  }
}
```

**Error (404)**:
```json
{
  "error": "Aucun graphe disponible. Veuillez d'abord traiter des données."
}
```

#### Exemple cURL

```bash
curl -X GET http://localhost:5000/api/graph
```

#### Exemple Python

```python
import requests
import networkx as nx

response = requests.get('http://localhost:5000/api/graph')
graph_data = response.json()

# Convertir en NetworkX
G = nx.Graph()
for node in graph_data['elements']['nodes']:
    G.add_node(node['data']['id'], **node['data'])
for edge in graph_data['elements']['edges']:
    G.add_edge(edge['data']['source'], edge['data']['target'])

print(f"Nœuds: {G.number_of_nodes()}, Arêtes: {G.number_of_edges()}")
```

---

### 4. Chatbot / Query

**POST** `/api/chat`

Interroge le graphe de connaissances avec une question en langage naturel.

#### Request

**Content-Type**: `application/json`

**Body**:
```json
{
  "question": "Quels sont les concepts principaux ?"
}
```

#### Response

**Success (200)**:
```json
{
  "question": "Quels sont les concepts principaux ?",
  "answer": "Voici ce que j'ai trouvé concernant votre question:\n- Intelligence Artificielle (mentionné 15 fois)\n- Machine Learning (mentionné 12 fois)",
  "sources": ["document1.txt", "document2.txt"],
  "timestamp": "2024-01-15T10:35:00.000Z"
}
```

**Error (400/500)**:
```json
{
  "error": "Question manquante"
}
```

#### Exemple cURL

```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "Quelles sont les technologies utilisées ?"}'
```

#### Exemple Python

```python
import requests

def query_graph(question):
    response = requests.post(
        'http://localhost:5000/api/chat',
        json={'question': question}
    )
    data = response.json()
    print(f"Q: {data['question']}")
    print(f"A: {data['answer']}")
    print(f"Sources: {', '.join(data['sources'])}")

query_graph("Qui est le CEO ?")
```

#### Exemple JavaScript

```javascript
async function askQuestion(question) {
  const response = await fetch('http://localhost:5000/api/chat', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ question })
  });

  const data = await response.json();
  console.log('Answer:', data.answer);
  console.log('Sources:', data.sources);
}

askQuestion("Quelles sont les technologies ?");
```

---

### 5. Statistiques

**GET** `/api/stats`

Récupère les statistiques du graphe de connaissances.

#### Response

**Success (200)**:
```json
{
  "status": "initialized",
  "documents": 5,
  "entities": 120,
  "relationships": 85,
  "graph_nodes": 120,
  "graph_edges": 85,
  "graph_density": 0.014,
  "avg_degree": 1.42
}
```

**Not Initialized**:
```json
{
  "status": "not_initialized"
}
```

#### Exemple cURL

```bash
curl -X GET http://localhost:5000/api/stats
```

#### Exemple Python

```python
import requests

response = requests.get('http://localhost:5000/api/stats')
stats = response.json()

if stats['status'] == 'initialized':
    print(f"Documents: {stats['documents']}")
    print(f"Entités: {stats['entities']}")
    print(f"Relations: {stats['relationships']}")
    print(f"Densité du graphe: {stats['graph_density']:.2%}")
```

---

### 6. Réinitialisation

**POST** `/api/reset`

Réinitialise complètement le système (supprime uploads et output).

#### Response

**Success (200)**:
```json
{
  "message": "Système réinitialisé avec succès"
}
```

**Error (500)**:
```json
{
  "error": "Erreur lors de la réinitialisation: ..."
}
```

#### Exemple cURL

```bash
curl -X POST http://localhost:5000/api/reset
```

---

## Workflow Complet

Voici un exemple de workflow complet pour utiliser l'API:

### Python

```python
import requests
import time

BASE_URL = "http://localhost:5000/api"

# 1. Upload des fichiers
files = [
    ('files[]', open('document1.txt', 'rb')),
    ('files[]', open('document2.txt', 'rb'))
]
response = requests.post(f"{BASE_URL}/upload", files=files)
print("Upload:", response.json()['message'])

# 2. Traiter avec GraphRAG
response = requests.post(f"{BASE_URL}/process")
result = response.json()['result']
print(f"Traitement terminé: {result['entities_extracted']} entités")

# 3. Récupérer le graphe
response = requests.get(f"{BASE_URL}/graph")
graph = response.json()
print(f"Graphe: {graph['stats']['total_nodes']} nœuds")

# 4. Interroger le chatbot
questions = [
    "Quels sont les concepts principaux ?",
    "Quelles technologies sont utilisées ?",
    "Qui sont les acteurs mentionnés ?"
]

for question in questions:
    response = requests.post(
        f"{BASE_URL}/chat",
        json={'question': question}
    )
    data = response.json()
    print(f"\nQ: {question}")
    print(f"R: {data['answer']}")

# 5. Statistiques
response = requests.get(f"{BASE_URL}/stats")
stats = response.json()
print(f"\nStats: {stats}")

# 6. Réinitialiser (si nécessaire)
# response = requests.post(f"{BASE_URL}/reset")
# print(response.json()['message'])
```

### JavaScript (Node.js)

```javascript
const axios = require('axios');
const FormData = require('form-data');
const fs = require('fs');

const BASE_URL = 'http://localhost:5000/api';

async function graphragWorkflow() {
  // 1. Upload
  const formData = new FormData();
  formData.append('files[]', fs.createReadStream('document1.txt'));
  formData.append('files[]', fs.createReadStream('document2.txt'));

  const upload = await axios.post(`${BASE_URL}/upload`, formData, {
    headers: formData.getHeaders()
  });
  console.log('Upload:', upload.data.message);

  // 2. Process
  const process = await axios.post(`${BASE_URL}/process`);
  console.log('Entities:', process.data.result.entities_extracted);

  // 3. Get graph
  const graph = await axios.get(`${BASE_URL}/graph`);
  console.log('Graph nodes:', graph.data.stats.total_nodes);

  // 4. Chat
  const chat = await axios.post(`${BASE_URL}/chat`, {
    question: 'Quels sont les concepts principaux ?'
  });
  console.log('Answer:', chat.data.answer);

  // 5. Stats
  const stats = await axios.get(`${BASE_URL}/stats`);
  console.log('Stats:', stats.data);
}

graphragWorkflow();
```

---

## Codes d'Erreur

| Code | Description |
|------|-------------|
| 200  | Succès |
| 400  | Requête invalide (paramètres manquants/invalides) |
| 404  | Ressource non trouvée (graphe non disponible) |
| 500  | Erreur serveur interne |

---

## Rate Limiting

Par défaut, aucune limite n'est appliquée en développement.

Pour la production, il est recommandé d'implémenter:
- Max 60 requêtes/minute par IP
- Max 10 uploads/heure par IP
- Max 100 requêtes chat/heure par IP

---

## Bonnes Pratiques

1. **Toujours vérifier les codes de statut HTTP**
2. **Gérer les erreurs et timeouts**
3. **Fermer les fichiers après upload en Python**
4. **Utiliser async/await en JavaScript**
5. **Logger les requêtes importantes**
6. **Ne pas uploader de fichiers sensibles sans encryption**

---

## Support

Pour toute question sur l'API:
- Consultez le README.md
- Ouvrez une issue sur GitHub
- Consultez les logs du serveur Flask

---

**Version**: 1.0.0
**Dernière mise à jour**: 2024
