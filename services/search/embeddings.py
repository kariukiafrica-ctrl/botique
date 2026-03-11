import os
import numpy as np

USE_ST_MODEL = True
try:
    from sentence_transformers import SentenceTransformer
except Exception:
    USE_ST_MODEL = False

_model = None

def _ensure_model():
    global _model
    if _model is None:
        if USE_ST_MODEL:
            _model = SentenceTransformer(os.getenv('EMBEDDING_MODEL', 'all-MiniLM-L6-v2'))
        else:
            _model = None

def embed(text: str):
    """Return a 1D float vector embedding for `text`.

    Uses `sentence-transformers` if installed; otherwise returns a stable hash-based vector.
    """
    _ensure_model()
    if _model is not None:
        vec = _model.encode(text)
        return np.array(vec, dtype=float).tolist()
    # fallback deterministic stub
    h = abs(hash(text))
    rng = np.random.default_rng(h % (2**32))
    vec = rng.standard_normal(384)
    return vec.tolist()
