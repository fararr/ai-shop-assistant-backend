from fastapi import FastAPI, Query
from retriever import get_or_build_index
from llama_index.core import PromptTemplate

LANG_PROMPTS = {
    "cs": "Odpověz stručně a přirozeně v češtině na otázku o produktech z katalogu Hi-Fi. Pokud nemáš přesné údaje, odhadni realisticky.\n\nOtázka: {question}",
    "en": "Answer clearly in English about Hi-Fi products. If uncertain, make a reasonable assumption.\n\nQuestion: {question}",
}

DEFAULT_LANG = "cs"

app = FastAPI(title="AI Asistent Hi-Fi bazaru")

index = get_or_build_index()
query_engine = index.as_query_engine(similarity_top_k=8)  # top-k tuned for medium set


def query_with_language(question: str, lang: str = DEFAULT_LANG) -> str:
    """Ask the query engine with preferred language, fallback to English if needed."""
    # Handle the right language prompt
    prompt_text = LANG_PROMPTS.get(lang, LANG_PROMPTS["en"])
    template = PromptTemplate(prompt_text)

    try:
        response = query_engine.query(template.format(question=question))
        text = str(response).strip()
        if not text:
            raise ValueError("Empty response")
        return text
    except Exception as e:
        print(f"[WARN] Query failed in {lang}: {e}")
        # fallback
        fallback_template = PromptTemplate(LANG_PROMPTS["en"])
        response = query_engine.query(fallback_template.format(question=question))
        return str(response).strip()


@app.get("/api/ask")
def ask(
    question: str = Query(..., description="Zadejte otázku"),
    lang: str = Query("cs", description="Preferovaný jazyk odpovědi (cs/en)")
):
    answer = query_with_language(question, lang)
    return {"answer": answer, "language": lang}
