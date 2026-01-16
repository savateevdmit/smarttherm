from typing import List, Optional
import numpy as np
import os

from app.config import settings

_model = None


def _ensure_hf_login():
    if os.getenv("HF_TOKEN", "").strip():
        return
    if not settings.hf_token:
        raise RuntimeError("HF_TOKEN не задан. Добавьте HF_TOKEN в .env или окружение.")
    from huggingface_hub import login
    login(token=settings.hf_token)


def _load_model():
    global _model
    if _model is not None:
        return _model

    _ensure_hf_login()

    from sentence_transformers import SentenceTransformer

    _model = SentenceTransformer(
        settings.embed_model_id,
        device=settings.embed_device,
        truncate_dim=settings.embed_truncate_dim,
    )
    return _model


def clean_text(s: str) -> str:
    return (s or "").strip()


def encode_question_embedding(text: str) -> Optional[List[float]]:
    # Demo mode or embeddings disabled -> return None quickly
    if settings.demo_mode or not settings.embed_enabled:
        return None

    text = clean_text(text)
    if not text:
        return None

    model = _load_model()

    emb = model.encode(
        [text],
        batch_size=1,
        prompt_name="Retrieval-document",
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=False,
    )
    emb = emb.astype(np.float32)[0]
    return emb.tolist()