from sentence_transformers import SentenceTransformer
import numpy as np

# Load the embedding model (runs once at startup)
model = SentenceTransformer('all-MiniLM-L6-v2')

def embed_text(text: str) -> list:
    """Convert text into a 384-dimensional vector"""
    embedding = model.encode(text)
    return embedding.tolist()

def calculate_similarity(embedding1: list, embedding2: list) -> float:
    """Calculate cosine similarity between two embeddings"""
    vec1 = np.array(embedding1)
    vec2 = np.array(embedding2)
    
    similarity = np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))
    return float(similarity)