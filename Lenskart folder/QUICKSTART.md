# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Set Your OpenAI API Key

**Option A: Create a `.env` file** (recommended)
```bash
# Create .env file in project root
OPENAI_API_KEY=your_actual_api_key_here
```

**Option B: Set environment variable**

Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_actual_api_key_here"
```

Linux/Mac:
```bash
export OPENAI_API_KEY="your_actual_api_key_here"
```

### Step 3: Run the Application

**Terminal 1 - Start Backend:**
```bash
python run_server.py
```
Or:
```bash
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Serve Frontend (optional):**
```bash
cd frontend
python -m http.server 8080
```

Then open `http://localhost:8080` in your browser.

Or simply open `frontend/index.html` directly in your browser.

## ✅ Verify It Works

1. Open the frontend in your browser
2. Upload a product image
3. Click "Analyze Images"
4. View the JSON results
5. Download the results if needed

## 🐛 Troubleshooting

**"Vision analyzer not initialized"**
- Make sure you set the OPENAI_API_KEY environment variable
- Check that the .env file is in the project root

**"Cannot connect to API"**
- Ensure the backend server is running on port 8000
- Check that no firewall is blocking the connection

**Import errors**
- Make sure you installed all requirements: `pip install -r requirements.txt`
- Verify you're using Python 3.8 or higher

## 📝 Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Add sample images to `sample_images/` folder
- Review `sample_output/example_output.json` for expected output format

