import os
import json
from dotenv import load_dotenv
from llama_index.core import (
    VectorStoreIndex,
    Document,
    StorageContext,
    load_index_from_storage,
    Settings,
)
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("Missing OPENAI_API_KEY in .env file")

DATA_FILE = "data/products-sample.json"
INDEX_DIR = "storage/index"


# Configure global LlamaIndex settings
Settings.llm = OpenAI(model="gpt-3.5-turbo", api_key=OPENAI_API_KEY)
Settings.embed_model = OpenAIEmbedding(
    model="text-embedding-3-small", api_key=OPENAI_API_KEY
)


def build_documents(json_path: str):
    """Load JSON data and convert to LlamaIndex documents."""
    with open(json_path, "r", encoding="utf-8") as f:
        items = json.load(f)

    docs = []
    for p in items:
        content = (
            f"{p['title']} ({p['category']})\n"
            f"Manufactured: {p['manufactured_from']}–{p['manufactured_to']}\n\n"
            f"{p['description']}"
        )
        metadata = {
            "category": p["category"],
            "manufactured_from": p["manufactured_from"],
            "manufactured_to": p["manufactured_to"],
        }
        docs.append(Document(text=content, metadata=metadata))
    return docs


def get_or_build_index():
    """Load persisted index if available, otherwise build and store new one."""
    if os.path.exists(INDEX_DIR):
        print("Loading existing index from disk...")
        storage_context = StorageContext.from_defaults(persist_dir=INDEX_DIR)
        index = load_index_from_storage(storage_context)
    else:
        print("Building new index (first run)...")
        docs = build_documents(DATA_FILE)
        index = VectorStoreIndex.from_documents(docs)
        index.storage_context.persist(persist_dir=INDEX_DIR)
        print(f"Index built and saved to {INDEX_DIR}")
    return index
