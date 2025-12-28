/**
 * Frontend JavaScript for AI-Powered Visual Product Measurement System
 * Handles image upload, API communication, and result display
 */

// Global state
let selectedFiles = [];
let currentDescription = null;

// DOM elements
const fileInput = document.getElementById('fileInput');
const fileList = document.getElementById('fileList');
const previewImages = document.getElementById('previewImages');
const uploadSection = document.getElementById('uploadSection');
const analyzeBtn = document.getElementById('analyzeBtn');
const loading = document.getElementById('loading');
const resultsSection = document.getElementById('resultsSection');
const descriptionOutput = document.getElementById('descriptionOutput');
const downloadBtn = document.getElementById('downloadBtn');
const messageContainer = document.getElementById('messageContainer');

// API endpoint
const API_URL = 'http://localhost:8000';

/**
 * Display a message to the user
 */
function showMessage(message, type = 'error') {
    messageContainer.innerHTML = `
        <div class="${type}-message">
            ${message}
        </div>
    `;
    setTimeout(() => {
        messageContainer.innerHTML = '';
    }, 5000);
}


/**
 * Update file list display
 */
function updateFileList() {
    fileList.innerHTML = '';
    previewImages.innerHTML = '';
    
    if (selectedFiles.length === 0) {
        analyzeBtn.disabled = true;
        return;
    }
    
    analyzeBtn.disabled = false;
    
    selectedFiles.forEach((file, index) => {
        // File list item
        const fileItem = document.createElement('div');
        fileItem.className = 'file-item';
        fileItem.innerHTML = `
            <span>${file.name} (${(file.size / 1024).toFixed(2)} KB)</span>
            <button class="remove-btn" onclick="removeFile(${index})">Remove</button>
        `;
        fileList.appendChild(fileItem);
        
        // Preview image
        const reader = new FileReader();
        reader.onload = (e) => {
            const img = document.createElement('img');
            img.src = e.target.result;
            img.className = 'preview-image';
            img.alt = file.name;
            previewImages.appendChild(img);
        };
        reader.readAsDataURL(file);
    });
}

/**
 * Remove a file from selection
 */
function removeFile(index) {
    selectedFiles.splice(index, 1);
    updateFileList();
}

/**
 * Handle file selection
 */
fileInput.addEventListener('change', (e) => {
    const files = Array.from(e.target.files);
    selectedFiles = [...selectedFiles, ...files];
    updateFileList();
});

/**
 * Drag and drop handlers
 */
uploadSection.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadSection.classList.add('dragover');
});

uploadSection.addEventListener('dragleave', () => {
    uploadSection.classList.remove('dragover');
});

uploadSection.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadSection.classList.remove('dragover');
    
    const files = Array.from(e.dataTransfer.files).filter(file => 
        file.type.startsWith('image/')
    );
    
    if (files.length > 0) {
        selectedFiles = [...selectedFiles, ...files];
        updateFileList();
    } else {
        showMessage('Please drop image files only.', 'error');
    }
});

/**
 * Analyze images
 */
analyzeBtn.addEventListener('click', async () => {
    if (selectedFiles.length === 0) {
        showMessage('Please select at least one image file.', 'error');
        return;
    }
    
    // Show loading state
    analyzeBtn.disabled = true;
    loading.classList.add('active');
    resultsSection.classList.remove('active');
    messageContainer.innerHTML = '';
    
    try {
        // Prepare form data
        const formData = new FormData();
        selectedFiles.forEach(file => {
            formData.append('files', file);
        });
        
        // Make API request
        const response = await fetch(`${API_URL}/analyze`, {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        if (!data.description || !data.description.trim()) {
            throw new Error('Received empty description from server');
        }
        
        currentDescription = data.description;
        
        // Display results
        descriptionOutput.textContent = currentDescription;
        resultsSection.classList.add('active');
        showMessage('Successfully analyzed image(s)!', 'success');
        
    } catch (error) {
        console.error('Analysis error:', error);
        showMessage(`Analysis failed: ${error.message}`, 'error');
    } finally {
        analyzeBtn.disabled = false;
        loading.classList.remove('active');
    }
});

/**
 * Download description as text file
 */
downloadBtn.addEventListener('click', () => {
    if (!currentDescription) {
        showMessage('No description to download.', 'error');
        return;
    }
    
    const blob = new Blob([currentDescription], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `product_description_${new Date().toISOString().replace(/[:.]/g, '-')}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    
    showMessage('Description downloaded successfully!', 'success');
});

// Check API health on load
async function checkAPIHealth() {
    try {
        const response = await fetch(`${API_URL}/health`);
        if (response.ok) {
            console.log('API is healthy');
        } else {
            showMessage('Warning: API may not be running. Please start the backend server.', 'error');
        }
    } catch (error) {
        showMessage('Warning: Cannot connect to API. Please ensure the backend server is running on http://localhost:8000', 'error');
    }
}

// Check health on page load
checkAPIHealth();

