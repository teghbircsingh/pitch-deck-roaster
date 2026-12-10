# 🔥 Pitch Deck Roaster

Upload a startup pitch deck (PDF) and get the feedback a VC partner would give behind closed doors: a score, a scorecard across problem, market, team and traction, red flags, the questions they'd ask, and concrete fixes.

**Built with:** Python, Streamlit, xAI Grok API, pypdf

<!-- Run the app, take a screenshot, save it in this folder as screenshot.png, then replace this line with: ![screenshot](screenshot.png) -->

## Run it locally
1. Install [Python 3.10+](https://www.python.org/downloads/).
2. In this folder, run:
   ```bash
   pip install -r requirements.txt
   ```

3. Get a Grok API key at [console.x.ai](https://console.x.ai). Copy `.env.example` to a new file named `.env` and paste your key in. (Or paste it into the app's sidebar.) `.env` is git-ignored, so your key never goes to GitHub.
4. Start the app:
   ```bash
   streamlit run app.py
   ```
   It opens in your browser at http://localhost:8501.

## Notes
- Investors see thousands of decks; founders rarely hear honest reasons for a pass. This gives that feedback before the meeting.
- Works best with decks that contain real text (not image-only exports).

## Deploy for free
Push this repo to GitHub, then go to [share.streamlit.io](https://share.streamlit.io), connect the repo and pick `app.py`. Add `XAI_API_KEY` under the app's **Secrets**.

---
Built with Claude Code.
