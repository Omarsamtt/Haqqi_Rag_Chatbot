"""Streamlit chat UI.  Run:  streamlit run app.py"""
import streamlit as st

from rag import config
from rag.pipeline import RAGPipeline

st.set_page_config(page_title="Haqqi - Egyptian Labour Law Helper", page_icon="⚖️")


@st.cache_resource(show_spinner="Loading models and knowledge base (first run downloads ~3 GB)...")
def get_pipeline():
    return RAGPipeline()


with st.sidebar:
    st.header("Settings")
    mode = st.radio("Answer mode", ["RAG (uses documents)", "No RAG (LLM only)", "Compare both"])
    k = st.slider("Top-K chunks to retrieve", 1, 8, config.TOP_K)
    show_ctx = st.checkbox("Show retrieved chunks", value=True)
    st.caption(f"Embeddings: `{config.EMBED_MODEL}`  \nLLM: `{config.LLM_MODEL}`")
    if st.button("Clear chat"):
        st.session_state.messages = []
    st.divider()
    st.caption("General information only, not legal advice. For your case, contact "
               "the labour office or a lawyer.")

st.title("⚖️ Haqqi (حقي) – Egyptian Labour Law Helper")
st.write("Ask about your rights under Egypt's Labour Law No. 14 of 2025: leave, wages, "
         "overtime, dismissal, resignation, maternity, and more. English or Arabic.")

pipe = get_pipeline()
st.session_state.setdefault("messages", [])

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

examples = ["How many days of annual leave do I get after 10 years?",
            "My boss made me sign a resignation letter when I was hired. Is that legal?",
            "How much is overtime paid?"]
cols = st.columns(len(examples))
clicked = next((q for c, q in zip(cols, examples) if c.button(q, use_container_width=True)), None)

question = st.chat_input("Type your question...") or clicked
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        parts = []
        with st.spinner("Thinking..."):
            if mode != "No RAG (LLM only)":
                rag_answer, hits = pipe.answer_with_rag(question, k)
                sources = sorted({h.chunk.title for h in hits})
                block = rag_answer + ("\n\n**Sources:** " + "; ".join(sources) if sources else "")
                parts.append(("**With RAG:**\n\n" if mode == "Compare both" else "") + block)
            if mode != "RAG (uses documents)":
                plain = pipe.answer_without_rag(question)
                parts.append(("**Without RAG:**\n\n" if mode == "Compare both" else "") + plain)
        reply = "\n\n---\n\n".join(parts)
        st.markdown(reply)
        if mode != "No RAG (LLM only)" and show_ctx and hits:
            with st.expander(f"Retrieved chunks (top {len(hits)})"):
                for h in hits:
                    st.markdown(f"**{h.score:.3f}** · `{h.chunk.source}`\n\n> {h.chunk.text}")
    st.session_state.messages.append({"role": "assistant", "content": reply})
