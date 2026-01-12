import asyncio
import streamlit as st
from client_agent import run_agent

st.set_page_config(page_title="MCP Tavily + HF Agent", layout="centered")
st.title("🔎 Tavily Web Search via MCP (Hugging Face Agent)")

prompt = st.text_area(
    "Enter your prompt",
    placeholder="e.g. Find latest FastAPI security best practices and summarize in 6 bullets.",
    height=140,
)

if st.button("Run"):
    if not prompt.strip():
        st.warning("Please enter a prompt.")
    else:
        with st.spinner("Running agent..."):
            try:
                answer = asyncio.run(run_agent(prompt))
                st.subheader("Answer")
                st.write(answer)
            except Exception as e:
                st.error(f"Error: {e}")
