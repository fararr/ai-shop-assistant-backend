from fastapi import FastAPI, Query
from retriever import get_or_build_index
from llama_index.core import PromptTemplate
from llama_index.core.vector_stores.types import MetadataFilter, MetadataFilters

LANG_PROMPTS = {
    "cs": (
        "Odpověz stručně a přirozeně v češtině na otázku o produktech z katalogu Hi-Fi. "
        "Pokud nemáš přesné údaje, odhadni realisticky, ale zůstaň v rámci kategorií: {categories}.\n\n"
        "Otázka: {question}"
    ),
    "en": (
        "Answer clearly in English about Hi-Fi products. "
        "If uncertain, make a reasonable assumption, but stay within the categories: {categories}.\n\n"
        "Question: {question}"
    ),
}

DEFAULT_LANG = "cs"

app = FastAPI(title="AI Asistent Hi-Fi bazaru")

index = get_or_build_index()


def detect_categories(question: str) -> list[str]:
    """Detect category keywords mentioned in the question."""
    q = question.lower()
    categories = []

    if any(word in q for word in ["phono", "gramofon", "turntable", "vinyl"]):
        categories.append("turntable")
    if any(word in q for word in ["cd", "cd player", "discman", "compact disc"]):
        categories.append("cd_player")
    if any(word in q for word in ["mc", "tape deck", "tape", "kazeťák", "kazetový magnetofon", "cassette player", "cassette", "cassette recorder"]):
        categories.append("tape_deck")
    if any(word in q for word in ["amplifier", "zesilovač", "receiver", "amp"]):
        categories.append("amplifier")
    if any(word in q for word in ["speakers", "repro", "bedny", "repráky", "sound system", "subwoofer", "monitor"]):
        categories.append("speakers")
    if any(word in q for word in ["equalizer", "eq", "ekvalizér"]):
        categories.append("equalizer")

    return list(set(categories))


def query_with_language(question: str, lang: str = DEFAULT_LANG) -> dict:
    """Ask the query engine with preferred language and detected categories."""
    categories = detect_categories(question)
    prompt_text = LANG_PROMPTS.get(lang, LANG_PROMPTS["en"])
    template = PromptTemplate(prompt_text)

    filters = None
    if categories:
        filters = MetadataFilters(
            filters=[MetadataFilter(key="category", value=c) for c in categories],
            condition="or",
        )

    query_engine = index.as_query_engine(similarity_top_k=8, filters=filters)

    try:
        prompt = template.format(
            question=question,
            categories=", ".join(categories) if categories else "všechny kategorie",
        )
        response = query_engine.query(prompt)
        text = str(response).strip()
        if not text:
            raise ValueError("Empty response")
        return {"answer": text, "categories": categories or ["unknown"]}
    except Exception as e:
        print(f"[WARN] Query failed in {lang}: {e}")
        fallback_template = PromptTemplate(LANG_PROMPTS["en"])
        fallback_prompt = fallback_template.format(
            question=question,
            categories=", ".join(categories) if categories else "all categories",
        )
        response = query_engine.query(fallback_prompt)
        return {"answer": str(response).strip(), "categories": categories or ["unknown"]}


@app.get("/api/ask")
def ask(
    question: str = Query(..., description="Zadejte otázku"),
    lang: str = Query("cs", description="Preferovaný jazyk odpovědi (cs/en)")
):
    result = query_with_language(question, lang)
    return {
        "answer": result["answer"],
        "language": lang,
        "categories_detected": result["categories"],
    }
