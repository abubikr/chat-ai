"""
محرك التوليد المعزز بالاسترجاع (RAG Engine)
يقوم بتحويل النصوص إلى متجهات، تخزينها في FAISS، واسترجاع الأكثر صلة.
"""
import os
import pickle
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import config


class RAGEngine:
    """نظام RAG كامل: تضمين + تخزين متجهي + استرجاع دلالي"""

    def __init__(self):
        print("[*] جاري تحميل نموذج التضمين (اول مرة قد يستغرق دقائق)...")
        self.embedder = SentenceTransformer(config.EMBEDDING_MODEL)
        self.dimension = self.embedder.get_sentence_embedding_dimension()
        self.index = None
        self.documents = []
        self.metadata = []  # بيانات وصفية للمقاطع
        self._load_or_create_index()
        print(f"[OK] نظام RAG جاهز -- {len(self.documents)} مقطع في القاعدة")

    def _load_or_create_index(self):
        """تحميل الفهرس من القرص أو إنشاء فهرس جديد"""
        index_path = f"{config.FAISS_INDEX_PATH}.faiss"
        docs_path = f"{config.FAISS_INDEX_PATH}_docs.pkl"

        if os.path.exists(index_path) and os.path.exists(docs_path):
            self.index = faiss.read_index(index_path)
            with open(docs_path, "rb") as f:
                data = pickle.load(f)
                if isinstance(data, dict):
                    self.documents = data.get("documents", [])
                    self.metadata = data.get("metadata", [])
                else:
                    self.documents = data
                    self.metadata = [{}] * len(data)
        else:
            self.index = faiss.IndexFlatIP(self.dimension)
            self.documents = []
            self.metadata = []

    def save(self):
        """حفظ الفهرس إلى القرص"""
        os.makedirs(os.path.dirname(config.FAISS_INDEX_PATH), exist_ok=True)
        faiss.write_index(self.index, f"{config.FAISS_INDEX_PATH}.faiss")
        with open(f"{config.FAISS_INDEX_PATH}_docs.pkl", "wb") as f:
            pickle.dump({
                "documents": self.documents,
                "metadata": self.metadata,
            }, f)

    def add_documents(self, texts: list[str], meta: list[dict] = None):
        """إضافة نصوص إلى قاعدة المعرفة"""
        if not texts:
            return 0
        prefixed = [f"passage: {t}" for t in texts]
        embeddings = self.embedder.encode(prefixed, normalize_embeddings=True)
        self.index.add(embeddings.astype("float32"))
        self.documents.extend(texts)
        if meta:
            self.metadata.extend(meta)
        else:
            self.metadata.extend([{}] * len(texts))
        self.save()
        return len(texts)

    def search(self, query: str, top_k: int = None) -> list[dict]:
        """البحث الدلالي — إيجاد المقاطع الأكثر صلة بالسؤال"""
        if self.index.ntotal == 0:
            return []
        top_k = top_k or config.RAG_TOP_K
        query_emb = self.embedder.encode(
            f"query: {query}", normalize_embeddings=True
        ).reshape(1, -1).astype("float32")

        scores, indices = self.index.search(query_emb, min(top_k, self.index.ntotal))
        results = []
        for j, i in enumerate(indices[0]):
            if i != -1 and scores[0][j] > 0.2:  # عتبة جودة أعلى
                results.append({
                    "text": self.documents[i],
                    "score": float(scores[0][j]),
                    "index": int(i),
                })
        return results

    def get_context(self, query: str) -> str:
        """استرجاع السياق المنسق لتمريره للنموذج"""
        results = self.search(query)
        if not results:
            return ""
        context_parts = [f"[{i+1}] {r['text']}" for i, r in enumerate(results)]
        return "\n\n".join(context_parts)

    def get_stats(self) -> dict:
        """إحصائيات قاعدة المعرفة"""
        return {
            "total_chunks": len(self.documents),
            "index_size": self.index.ntotal if self.index else 0,
            "dimension": self.dimension,
        }

    @staticmethod
    def chunk_text(text: str) -> list[str]:
        """تقسيم نص طويل إلى مقاطع صغيرة مع تداخل"""
        chunks = []
        current_chunk = ""

        sentences = text.replace("\r\n", "\n").split("\n")
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
            if len(current_chunk) + len(sentence) <= config.CHUNK_SIZE:
                current_chunk += (" " + sentence) if current_chunk else sentence
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence

        if current_chunk.strip():
            chunks.append(current_chunk.strip())

        return [c for c in chunks if len(c) > 20]
