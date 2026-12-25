import threading
from pathlib import Path
import faiss
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from ..core import config

faiss.omp_set_num_threads(1)
lock = threading.Lock()
store = FAISS.load_local(config.INDEX_PATH, HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL),
                         allow_dangerous_deserialization=True)
llm = ChatGroq(model_name=config.GROQ_MODEL, temperature=0.1, groq_api_key=config.GROQ_API_KEY,
               timeout=30, max_retries=1)

REWRITE = """Rewrite the latest question as one short, standalone English medical search query.
Use the history only to resolve words like "it". Reply with the query only.
History:
{history}
Latest question: {question}"""

ANSWER = """You are a healthcare assistant for ordinary people.
- Reply in the same language and script as the latest question (English, Hindi or Marathi).
- Use very simple everyday words and short sentences. Explain any medical word.
- Plain text only, with "•" for lists. Keep it short.
- Use the medical information below. If it does not answer the question, say you do not know.
- Do not diagnose or promise a cure. Advise seeing a doctor when needed.

Medical information:
{context}

History:
{history}

Latest question: {question}"""

def answer_stream(question, history):
    """Returns (sources, generator of text pieces)."""
    query = llm.invoke(REWRITE.format(history=history, question=question)).content.strip() or question
    with lock:
        docs = store.similarity_search(query, k=3)
    sources = []
    for d in docs:
        name = Path(d.metadata.get("source", "Unknown")).name
        if "page" in d.metadata:
            name += f" (page {d.metadata['page'] + 1})"
        if name not in sources:
            sources.append(name)
    prompt = ANSWER.format(context="\n\n".join(d.page_content for d in docs),
                           history=history, question=question)
    return sources, (chunk.content for chunk in llm.stream(prompt))
