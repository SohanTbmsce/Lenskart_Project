# AI-Powered Visual Product Measurement System

A complete web application that analyzes product images using AI vision models to extract structured visual measurements and attributes. The system focuses exclusively on observable visual properties without inferring business logic, intent, or brand information.

## 🏗️ Architecture

### Backend (Python + FastAPI)
- **`backend/main.py`**: FastAPI application with REST endpoints
- **`backend/vision_analyzer.py`**: Core vision analysis logic using OpenAI GPT-4o
- **`backend/schemas.py`**: Pydantic models for data validation and serialization

### Frontend (HTML + JavaScript)
- **`frontend/index.html`**: User interface with drag-and-drop image upload
- **`frontend/script.js`**: Client-side logic for API communication and result display

### Key Features
- Multi-image upload and analysis
- Structured JSON output with visual measurements (-5.0 to +5.0 scale)
- Additional visual attribute detection
- Averaged measurements across multiple images
- Graceful error handling

## 📊 Visual Measurements

The system analyzes images and produces scores on a scale from **-5.0 to +5.0** for:

1. **Gender Expression**: Masculine (-5.0) → Feminine (+5.0)
2. **Visual Weight**: Light (-5.0) → Heavy (+5.0)
3. **Embellishment**: Simple (-5.0) → Ornate (+5.0)
4. **Unconventionality**: Classic (-5.0) → Avant-garde (+5.0)
5. **Formality**: Casual (-5.0) → Formal (+5.0)

## 🎨 Visual Attributes

Additional attributes detected when visible:
- **Dominant Colors**: List of primary colors in the image
- **Transparency**: Opacity level (0.0 = transparent, 1.0 = opaque)
- **Textures**: Visible surface patterns or textures
- **Structural Geometry**: Shape description (rectangular, circular, organic, etc.)
- **Visible Wirecore**: Boolean if wirecore is clearly visible
- **Suitable for Kids**: Boolean only if visually obvious

**Important**: All attributes return `null` if uncertain or not clearly visible.

## 🚀 Setup and Installation

### Prerequisites
- Python 3.8 or higher
- OpenAI API key
- Modern web browser

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Set OpenAI API Key

Create a `.env` file in the project root:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

Or set it as an environment variable:

**Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY="your_openai_api_key_here"
```

**Linux/Mac:**
```bash
export OPENAI_API_KEY="your_openai_api_key_here"
```

### Step 3: Start the Backend Server

```bash
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Or run directly:

```bash
python backend/main.py
```

The API will be available at `http://localhost:8000`

### Step 4: Open the Frontend

Open `frontend/index.html` in your web browser, or serve it using a local web server:

```bash
# Using Python's built-in server
cd frontend
python -m http.server 8080
```

Then navigate to `http://localhost:8080` in your browser.

## 📖 API Endpoints

### `GET /`
Health check endpoint.

**Response:**
```json
{
  "status": "online",
  "service": "AI-Powered Visual Product Measurement System",
  "version": "1.0.0"
}
```

### `GET /health`
Detailed health check.

**Response:**
```json
{
  "status": "healthy"
}
```

### `POST /analyze`
Analyze one or more product images.

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`
- Body: `files` (one or more image files)

**Response:**
```json
{
  "total_images": 2,
  "individual_results": [
    {
      "image_filename": "product1.jpg",
      "measurements": {
        "gender_expression": 2.5,
        "visual_weight": -1.0,
        "embellishment": 3.0,
        "unconventionality": 1.5,
        "formality": 4.0
      },
      "attributes": {
        "dominant_colors": ["red", "gold"],
        "transparency": null,
        "textures": ["smooth", "glossy"],
        "structural_geometry": "rectangular",
        "visible_wirecore": null,
        "suitable_for_kids": null
      }
    }
  ],
  "averaged_measurements": {
    "gender_expression": 2.5,
    "visual_weight": -1.0,
    "embellishment": 3.0,
    "unconventionality": 1.5,
    "formality": 4.0
  },
  "combined_attributes": {
    "dominant_colors": ["red", "gold"],
    "transparency": null,
    "textures": ["smooth", "glossy"],
    "structural_geometry": "rectangular",
    "visible_wirecore": null,
    "suitable_for_kids": null
  }
}
```

## 📁 Project Structure

```
.
├── backend/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── vision_analyzer.py   # Vision analysis logic
│   └── schemas.py           # Data models
├── frontend/
│   ├── index.html           # User interface
│   └── script.js            # Client-side logic
├── sample_images/           # Sample input images
├── sample_output/           # Sample JSON outputs
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🔍 How It Works

1. **Image Upload**: User uploads one or more product images via the web interface
2. **Image Encoding**: Images are encoded to base64 for API transmission
3. **Vision Analysis**: Each image is sent to OpenAI GPT-4o with a strict prompt:
   - "Analyze ONLY what is visible in the image"
   - "Do NOT infer intent, brand, or usage"
   - "Return JSON only"
   - "If unsure, return null"
4. **Result Aggregation**: For multiple images:
   - Measurements are averaged
   - Attributes are combined (colors/textures merged, single values take first non-null)
5. **JSON Output**: Structured results returned to the frontend
6. **Display & Download**: Results displayed in formatted JSON with download option

## ⚙️ Assumptions

1. **API Key**: OpenAI API key is available and valid
2. **Image Format**: Supported formats: JPG, JPEG, PNG, GIF, WEBP
3. **Network**: Backend accessible at `http://localhost:8000` from frontend
4. **Browser**: Modern browser with JavaScript enabled
5. **Vision Model**: GPT-4o is used for vision analysis (requires API access)

## ⚠️ Limitations

1. **API Costs**: Each image analysis consumes OpenAI API credits
2. **Rate Limits**: Subject to OpenAI API rate limits
3. **Image Quality**: Analysis quality depends on image clarity and visibility
4. **Single Model**: Currently uses GPT-4o only (not configurable)
5. **CORS**: Frontend allows all origins (should be restricted in production)
6. **Error Handling**: Some errors may not be fully captured in user-friendly messages
7. **File Size**: No explicit file size limits (may fail on very large images)
8. **Concurrent Requests**: No rate limiting on backend (may overwhelm API)

## 🔮 Future Improvements

1. **Multiple Vision Models**: Support for other vision models (Claude, Gemini, etc.)
2. **Caching**: Cache analysis results for identical images
3. **Batch Processing**: Queue system for processing large batches
4. **Image Preprocessing**: Resize, enhance, or normalize images before analysis
5. **Progress Tracking**: Real-time progress updates for multiple images
6. **Result Visualization**: Charts and graphs for measurement scores
7. **Comparison Mode**: Compare measurements across different products
8. **Export Formats**: Support CSV, Excel, and other export formats
9. **Authentication**: User authentication and API key management
10. **Database**: Store analysis history and results
11. **Image Validation**: Better validation for image quality and format
12. **Error Recovery**: Retry logic for failed API calls
13. **Cost Tracking**: Track and display API usage costs
14. **Model Selection**: Allow users to choose different vision models
15. **Confidence Scores**: Include confidence levels for each measurement

## 🧪 Testing

### Test with Sample Images

1. Place test images in `sample_images/` folder
2. Upload via the web interface
3. Review JSON output in `sample_output/` for expected format

### Manual API Testing

Using `curl`:

```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "files=@sample_images/product1.jpg" \
  -F "files=@sample_images/product2.jpg"
```

Using Python:

```python
import requests

url = "http://localhost:8000/analyze"
files = [
    ('files', open('sample_images/product1.jpg', 'rb')),
    ('files', open('sample_images/product2.jpg', 'rb'))
]
response = requests.post(url, files=files)
print(response.json())
```

## 📝 License

This project is provided as-is for educational and development purposes.

## 🤝 Contributing

This is a complete, runnable project. Feel free to extend it with additional features or improvements.

## 📧 Support

For issues or questions:
1. Check that the OpenAI API key is set correctly
2. Verify the backend server is running
3. Check browser console for JavaScript errors
4. Review backend logs for API errors

---

**Built with**: FastAPI, OpenAI GPT-4o, HTML5, JavaScript

