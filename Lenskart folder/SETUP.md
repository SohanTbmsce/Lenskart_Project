# Setup and Run Commands

## Quick Setup Guide

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or if you have multiple Python versions:

```bash
python -m pip install -r requirements.txt
```

Or with pip3:

```bash
pip3 install -r requirements.txt
```

### Step 2: Set OpenAI API Key

**Option A: Create a `.env` file** (Recommended)

Create a file named `.env` in the project root with:

```
OPENAI_API_KEY=your_actual_api_key_here
```

**Option B: Set Environment Variable**

**Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY="your_actual_api_key_here"
```

**Windows (Command Prompt):**
```cmd
set OPENAI_API_KEY=your_actual_api_key_here
```

**Linux/Mac:**
```bash
export OPENAI_API_KEY="your_actual_api_key_here"
```

### Step 3: Run the Backend Server

**Option A: Using the run script** (Easiest)
```bash
python run_server.py
```

**Option B: Using uvicorn directly**
```bash
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

**Option C: From backend directory**
```bash
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The backend will be available at: `http://localhost:8000`

### Step 4: Open the Frontend

**Option A: Direct file open**
Simply open `frontend/index.html` in your web browser.

**Option B: Using Python HTTP server** (Recommended for CORS)
```bash
cd frontend
python -m http.server 8080
```

Then open: `http://localhost:8080` in your browser.

**Option C: Using Python HTTP server from root**
```bash
python -m http.server 8080 --directory frontend
```

## Complete Command Sequence (Windows PowerShell)

```powershell
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set API key (replace with your actual key)
$env:OPENAI_API_KEY="your_actual_api_key_here"

# 3. Start backend (in one terminal)
python run_server.py

# 4. Start frontend server (in another terminal)
cd frontend
python -m http.server 8080
```

Then open `http://localhost:8080` in your browser.

## Complete Command Sequence (Linux/Mac)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set API key (replace with your actual key)
export OPENAI_API_KEY="your_actual_api_key_here"

# 3. Start backend (in one terminal)
python run_server.py

# 4. Start frontend server (in another terminal)
cd frontend
python -m http.server 8080
```

Then open `http://localhost:8080` in your browser.

## Verify Installation

Check if the backend is running:
```bash
curl http://localhost:8000/health
```

Or open in browser: `http://localhost:8000/health`

## Troubleshooting

**If pip install fails:**
- Try: `python -m pip install --upgrade pip`
- Then: `python -m pip install -r requirements.txt`

**If backend won't start:**
- Check that port 8000 is not in use
- Verify OPENAI_API_KEY is set correctly
- Check Python version: `python --version` (should be 3.8+)

**If frontend can't connect:**
- Ensure backend is running on port 8000
- Check browser console for errors
- Try using the HTTP server instead of opening file directly

