"""Pitch Deck Roaster: upload a startup pitch deck (PDF) and Grok critiques it like a VC partner."""
import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader

load_dotenv()
MODEL = os.getenv("GROK_MODEL", "grok-4.7")

SYSTEM_PROMPT = """You are a blunt but fair partner at a top-tier venture capital firm.
You are reviewing a startup pitch deck. Be specific and reference what the deck actually says.

Respond in Markdown with exactly these sections:
## Verdict
One sentence, then a score out of 10.
## Scorecard
A table rating Problem, Solution, Market, Traction, Team, Business Model and The Ask, each 1-10 with a one-line reason.
## What's strong
3 bullets.
## Red flags
3-5 bullets. Be direct.
## Questions I'd ask in the meeting
5 sharp questions.
## How to fix the deck
3 concrete edits."""


def read_pdf(file) -> str:
    reader = PdfReader(file)
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        pages.append(f"--- Slide {i} ---\n{text.strip()}")
    return "\n\n".join(pages)


def roast(deck_text: str, stage: str, api_key: str) -> str:
    client = OpenAI(api_key=api_key, base_url="https://api.x.ai/v1")
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Stage: {stage}\n\nDeck content:\n{deck_text[:60000]}"},
        ],
    )
    return response.choices[0].message.content


st.set_page_config(page_title="Pitch Deck Roaster", page_icon="🔥")
st.title("🔥 Pitch Deck Roaster")
st.caption("Upload a pitch deck. Get the feedback a VC would give you behind closed doors.")

with st.sidebar:
    api_key = st.text_input("xAI API key", value=os.getenv("XAI_API_KEY", ""), type="password")
    st.markdown("Get a key at [console.x.ai](https://console.x.ai)")

stage = st.selectbox("Company stage", ["Pre-seed", "Seed", "Series A", "Series B+"])
uploaded = st.file_uploader("Pitch deck (PDF)", type="pdf")

if uploaded and st.button("Roast it", type="primary"):
    if not api_key:
        st.error("Add your xAI API key in the sidebar first.")
        st.stop()
    deck_text = read_pdf(uploaded)
    if len(deck_text.strip()) < 50:
        st.error("Couldn't read text from this PDF. It may be all images. Try a deck exported with real text.")
        st.stop()
    with st.spinner("Partner meeting in progress..."):
        try:
            st.markdown(roast(deck_text, stage, api_key))
        except Exception as e:
            st.error(f"Grok API error: {e}")
    with st.expander("Text extracted from the deck"):
        st.text(deck_text)
