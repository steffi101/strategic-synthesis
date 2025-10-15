from fastapi import FastAPI, UploadFile, File
from pathlib import Path
import shutil
from embeddings import embed_text, calculate_similarity
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Strategic Synthesis API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create uploads directory
UPLOAD_DIR = Path("../data/sample_docs")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

@app.get("/")
def root():
    return {"status": "alive", "message": "Strategic Synthesis API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """Upload a PRD, meeting note, or strategy doc"""
    
    # Save file to disk
    file_path = UPLOAD_DIR / file.filename
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    return {
        "filename": file.filename,
        "saved_to": str(file_path),
        "status": "uploaded"
    }

@app.get("/documents")
def list_documents():
    """List all uploaded documents"""
    files = list(UPLOAD_DIR.glob("*.txt"))
    return {
        "count": len(files),
        "documents": [f.name for f in files]
    }

@app.get("/documents/{filename}")
def read_document(filename: str):
    """Read content of a specific document"""
    file_path = UPLOAD_DIR / filename
    
    if not file_path.exists():
        return {"error": "File not found"}
    
    content = file_path.read_text()
    return {
        "filename": filename,
        "content": content,
        "length": len(content)
    }
    
@app.get("/analyze/similarity")
def find_similar_documents():
    """Find which documents are most similar to each other"""
    
    # Get all documents
    files = list(UPLOAD_DIR.glob("*.txt"))
    
    if len(files) < 2:
        return {"message": "Need at least 2 documents to compare"}
    
    # Read and embed each document
    docs = []
    for file_path in files:
        content = file_path.read_text()
        embedding = embed_text(content)
        docs.append({
            "filename": file_path.name,
            "content": content[:100] + "...",  # Preview
            "embedding": embedding
        })
    
    # Calculate similarity between all pairs
    similarities = []
    for i in range(len(docs)):
        for j in range(i + 1, len(docs)):
            sim_score = calculate_similarity(
                docs[i]["embedding"], 
                docs[j]["embedding"]
            )
            similarities.append({
                "doc1": docs[i]["filename"],
                "doc2": docs[j]["filename"],
                "similarity": round(sim_score, 3)
            })
    
    # Sort by similarity (highest first)
    similarities.sort(key=lambda x: x["similarity"], reverse=True)
    
    return {
        "total_documents": len(docs),
        "comparisons": len(similarities),
        "results": similarities
    }