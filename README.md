# Strategic Synthesis Engine

AI-powered tool to help Product Managers identify overlapping initiatives and strategic gaps.

## Features
- 📤 Upload PRDs, meeting notes, and strategy documents
- 🧠 AI-powered semantic similarity analysis
- 🔗 Automatic detection of related projects
- 🎯 Simple web interface

## Setup

### Backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### Frontend
Open `frontend/index.html` in your browser

## Usage
1. Upload documents via the web interface
2. Click "Find Related Projects"
3. See which initiatives overlap (green = high similarity, gray = unrelated)

## Tech Stack
- FastAPI (backend)
- sentence-transformers (AI embeddings)
- Vanilla JS + Tailwind CSS (frontend)

## Example Use Case
Upload PRDs for "Search AI" and "Ads AI optimization" → System detects 57% similarity → PM realizes both teams need ML infrastructure → Opportunity to consolidate resources!
