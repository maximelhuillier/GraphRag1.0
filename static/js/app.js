/**
 * GraphRAG Testing System - Frontend Application
 * Gère l'interface utilisateur, l'upload, la visualisation et le chatbot
 */

// Global variables
let selectedFiles = [];
let cy = null; // Cytoscape instance

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

function initializeApp() {
    console.log('Initializing GraphRAG Testing System...');

    // Initialize graph visualization
    initializeGraph();

    // Setup event listeners
    setupEventListeners();

    // Load initial stats
    loadStats();
}

/**
 * Initialize Cytoscape graph visualization
 */
function initializeGraph() {
    cy = cytoscape({
        container: document.getElementById('cy'),

        style: [
            {
                selector: 'node',
                style: {
                    'background-color': '#4f46e5',
                    'label': 'data(label)',
                    'width': 'mapData(frequency, 0, 100, 30, 80)',
                    'height': 'mapData(frequency, 0, 100, 30, 80)',
                    'color': '#1e293b',
                    'text-valign': 'center',
                    'text-halign': 'center',
                    'font-size': '12px',
                    'font-weight': 'bold',
                    'overlay-padding': '6px',
                    'z-index': 10
                }
            },
            {
                selector: 'node:selected',
                style: {
                    'background-color': '#ef4444',
                    'border-width': 3,
                    'border-color': '#dc2626'
                }
            },
            {
                selector: 'edge',
                style: {
                    'width': 'mapData(weight, 0, 1, 1, 5)',
                    'line-color': '#10b981',
                    'target-arrow-color': '#10b981',
                    'target-arrow-shape': 'triangle',
                    'curve-style': 'bezier',
                    'opacity': 0.7
                }
            },
            {
                selector: 'edge:selected',
                style: {
                    'line-color': '#0ea5e9',
                    'target-arrow-color': '#0ea5e9',
                    'width': 4
                }
            }
        ],

        layout: {
            name: 'cose',
            idealEdgeLength: 100,
            nodeOverlap: 20,
            refresh: 20,
            fit: true,
            padding: 30,
            randomize: false,
            componentSpacing: 100,
            nodeRepulsion: 400000,
            edgeElasticity: 100,
            nestingFactor: 5,
            gravity: 80,
            numIter: 1000,
            initialTemp: 200,
            coolingFactor: 0.95,
            minTemp: 1.0
        }
    });

    // Node click event
    cy.on('tap', 'node', function(evt) {
        const node = evt.target;
        const data = node.data();

        showAlert('info', `
            <strong>${data.label}</strong><br>
            Type: ${data.type}<br>
            Fréquence: ${data.frequency}<br>
            ${data.description}<br>
            Sources: ${data.sources ? data.sources.join(', ') : 'N/A'}
        `);
    });

    console.log('Graph initialized');
}

/**
 * Setup all event listeners
 */
function setupEventListeners() {
    // File upload zone
    const uploadZone = document.getElementById('uploadZone');
    const fileInput = document.getElementById('fileInput');

    uploadZone.addEventListener('click', () => fileInput.click());

    uploadZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadZone.classList.add('dragging');
    });

    uploadZone.addEventListener('dragleave', () => {
        uploadZone.classList.remove('dragging');
    });

    uploadZone.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadZone.classList.remove('dragging');
        handleFiles(e.dataTransfer.files);
    });

    fileInput.addEventListener('change', (e) => {
        handleFiles(e.target.files);
    });

    // Buttons
    document.getElementById('uploadBtn').addEventListener('click', uploadFiles);
    document.getElementById('processBtn').addEventListener('click', processData);
    document.getElementById('resetBtn').addEventListener('click', resetSystem);
    document.getElementById('sendBtn').addEventListener('click', sendMessage);
    document.getElementById('refreshGraphBtn').addEventListener('click', loadGraph);
    document.getElementById('fitBtn').addEventListener('click', () => cy.fit());
    document.getElementById('centerBtn').addEventListener('click', () => cy.center());

    // Chat input - send on Enter
    document.getElementById('chatInput').addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });
}

/**
 * Handle file selection
 */
function handleFiles(files) {
    selectedFiles = Array.from(files);

    if (selectedFiles.length === 0) {
        document.getElementById('uploadBtn').disabled = true;
        return;
    }

    // Display file list
    const fileListDiv = document.getElementById('fileList');
    fileListDiv.innerHTML = '';

    let totalSize = 0;

    selectedFiles.forEach((file, index) => {
        totalSize += file.size;

        const fileItem = document.createElement('div');
        fileItem.className = 'file-item';
        fileItem.innerHTML = `
            <span><i class="fas fa-file"></i> ${file.name}</span>
            <span class="text-muted">${formatBytes(file.size)}</span>
        `;
        fileListDiv.appendChild(fileItem);
    });

    // Check total size
    const maxSize = 100 * 1024 * 1024; // 100MB
    if (totalSize > maxSize) {
        showAlert('danger', `Taille totale (${formatBytes(totalSize)}) dépasse la limite de 100MB`);
        document.getElementById('uploadBtn').disabled = true;
    } else {
        showAlert('info', `${selectedFiles.length} fichier(s) sélectionné(s) (${formatBytes(totalSize)})`);
        document.getElementById('uploadBtn').disabled = false;
    }
}

/**
 * Upload files to server
 */
async function uploadFiles() {
    if (selectedFiles.length === 0) return;

    const formData = new FormData();
    selectedFiles.forEach(file => {
        formData.append('files[]', file);
    });

    try {
        showSpinner(true);
        const response = await fetch('/api/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (response.ok) {
            showAlert('success', `${data.message} (${data.total_size_mb} MB)`);
            document.getElementById('processBtn').disabled = false;
        } else {
            showAlert('danger', `Erreur: ${data.error}`);
        }
    } catch (error) {
        showAlert('danger', `Erreur réseau: ${error.message}`);
    } finally {
        showSpinner(false);
    }
}

/**
 * Process data with GraphRAG
 */
async function processData() {
    try {
        showSpinner(true);
        showAlert('info', 'Traitement GraphRAG en cours... Cela peut prendre quelques minutes.');

        const response = await fetch('/api/process', {
            method: 'POST'
        });

        const data = await response.json();

        if (response.ok) {
            showAlert('success', `
                Traitement terminé !<br>
                - ${data.result.documents_processed} documents traités<br>
                - ${data.result.entities_extracted} entités extraites<br>
                - ${data.result.relationships_found} relations trouvées
            `);

            // Load the graph
            await loadGraph();
            await loadStats();
        } else {
            showAlert('danger', `Erreur: ${data.error}`);
        }
    } catch (error) {
        showAlert('danger', `Erreur réseau: ${error.message}`);
    } finally {
        showSpinner(false);
    }
}

/**
 * Load and display the knowledge graph
 */
async function loadGraph() {
    try {
        const response = await fetch('/api/graph');
        const data = await response.json();

        if (response.ok) {
            // Clear existing graph
            cy.elements().remove();

            // Add new elements
            cy.add(data.elements.nodes);
            cy.add(data.elements.edges);

            // Run layout
            cy.layout({
                name: 'cose',
                idealEdgeLength: 100,
                nodeOverlap: 20,
                refresh: 20,
                fit: true,
                padding: 30,
                randomize: false,
                componentSpacing: 100,
                nodeRepulsion: 400000,
                edgeElasticity: 100,
                nestingFactor: 5,
                gravity: 80,
                numIter: 1000,
                initialTemp: 200,
                coolingFactor: 0.95,
                minTemp: 1.0
            }).run();

            showAlert('success', `Graphe chargé: ${data.stats.total_nodes} nœuds, ${data.stats.total_edges} liens`);
        } else {
            if (response.status === 404) {
                showAlert('warning', 'Aucun graphe disponible. Traitez d\'abord des données.');
            } else {
                showAlert('danger', `Erreur: ${data.error}`);
            }
        }
    } catch (error) {
        showAlert('danger', `Erreur réseau: ${error.message}`);
    }
}

/**
 * Load statistics
 */
async function loadStats() {
    try {
        const response = await fetch('/api/stats');
        const data = await response.json();

        if (response.ok && data.status === 'initialized') {
            document.getElementById('statNodes').textContent = data.entities || 0;
            document.getElementById('statEdges').textContent = data.relationships || 0;
            document.getElementById('statDocs').textContent = data.documents || 0;
        }
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

/**
 * Send message to chatbot
 */
async function sendMessage() {
    const input = document.getElementById('chatInput');
    const question = input.value.trim();

    if (!question) return;

    // Add user message
    addMessage('user', question);
    input.value = '';

    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ question })
        });

        const data = await response.json();

        if (response.ok) {
            // Add bot response
            addMessage('bot', data.answer, data.sources);
        } else {
            addMessage('bot', `Erreur: ${data.error}`);
        }
    } catch (error) {
        addMessage('bot', `Erreur réseau: ${error.message}`);
    }
}

/**
 * Add message to chat
 */
function addMessage(type, text, sources = null) {
    const chatMessages = document.getElementById('chatMessages');

    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}`;

    let html = `<strong>${type === 'user' ? 'Vous' : 'Bot'}:</strong><p>${text}</p>`;

    if (sources && sources.length > 0) {
        html += `<div class="sources"><i class="fas fa-book"></i> Sources: ${sources.join(', ')}</div>`;
    }

    messageDiv.innerHTML = html;
    chatMessages.appendChild(messageDiv);

    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

/**
 * Reset the system
 */
async function resetSystem() {
    if (!confirm('Voulez-vous vraiment réinitialiser le système ? Toutes les données seront supprimées.')) {
        return;
    }

    try {
        showSpinner(true);

        const response = await fetch('/api/reset', {
            method: 'POST'
        });

        const data = await response.json();

        if (response.ok) {
            showAlert('success', data.message);

            // Clear UI
            selectedFiles = [];
            document.getElementById('fileList').innerHTML = '';
            document.getElementById('uploadBtn').disabled = true;
            document.getElementById('processBtn').disabled = true;
            cy.elements().remove();

            // Reset stats
            document.getElementById('statNodes').textContent = '0';
            document.getElementById('statEdges').textContent = '0';
            document.getElementById('statDocs').textContent = '0';

            // Clear chat
            document.getElementById('chatMessages').innerHTML = `
                <div class="message bot">
                    <strong>Bot:</strong>
                    <p>Système réinitialisé. Uploadez de nouveaux documents pour commencer.</p>
                </div>
            `;
        } else {
            showAlert('danger', `Erreur: ${data.error}`);
        }
    } catch (error) {
        showAlert('danger', `Erreur réseau: ${error.message}`);
    } finally {
        showSpinner(false);
    }
}

/**
 * Show/hide spinner
 */
function showSpinner(show) {
    const spinner = document.getElementById('uploadSpinner');
    if (show) {
        spinner.classList.add('active');
    } else {
        spinner.classList.remove('active');
    }
}

/**
 * Show alert message
 */
function showAlert(type, message) {
    const alertContainer = document.getElementById('alertContainer');

    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;

    alertContainer.innerHTML = '';
    alertContainer.appendChild(alertDiv);

    // Auto-dismiss after 10 seconds
    setTimeout(() => {
        alertDiv.remove();
    }, 10000);
}

/**
 * Format bytes to human-readable string
 */
function formatBytes(bytes, decimals = 2) {
    if (bytes === 0) return '0 Bytes';

    const k = 1024;
    const dm = decimals < 0 ? 0 : decimals;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];

    const i = Math.floor(Math.log(bytes) / Math.log(k));

    return parseFloat((bytes / Math.pow(k, i)).toFixed(dm)) + ' ' + sizes[i];
}
