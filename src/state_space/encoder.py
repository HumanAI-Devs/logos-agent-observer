from sentence_transformers import SentenceTransformer
import numpy as np

class TextEncoder:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2") -> None:
        try:
            self._model = SentenceTransformer(model_name)
        except Exception as exc:
            raise RuntimeError(f"Model yüklenirken bir hata oluştu: {exc}") from exc


    def encode(self, text: str) -> list[float]: 

        if not text or not text.strip(): 
            raise ValueError("Boş metin girişi")
        
        v = self._model.encode(text)

        norm_sq = np.dot(v, v)

        if not np.isclose(norm_sq, 1.0):
            norm = np.sqrt(norm_sq)

            if norm > 0:
                v = v / norm

        return v.tolist()

