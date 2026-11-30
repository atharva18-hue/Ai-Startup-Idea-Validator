# 🚀 AI Startup Idea Validator

**Get an instant, AI-powered first verdict on any startup idea — SWOT analysis, sentiment score, competitors, and a visual breakdown in seconds.**

Founders usually validate ideas with slow, manual research: SWOT tables, surveys, and gut feel. This app automates the first pass — type an idea, and it returns structured strengths, weaknesses, opportunities, threats, a sentiment score, and competitor cards in one dark, focused dashboard.

## ✨ What it does

- **SWOT analysis** — Generates Strengths, Weaknesses, Opportunities, and Threats for the idea, shown as color-coded cards (green / red / blue / orange).
- **Sentiment score** — Scores the idea 0–1 and labels it Positive, Neutral, or Negative.
- **Competitor cards** — Shows relevant competitors with name and website link.
- **Radar chart** — A polar chart comparing how many points each SWOT category has, so strengths vs. weaknesses are visible at a glance.
- **Example ideas** — One click loads a preset idea: AI Mental Health Companion, Personalized Nutrition Planner, Smart Waste Management, AI Tutor for Programming, or Virtual AI Travel Guide.

## 🧠 How it works

1. You type an idea (or pick an example) and click **Analyze Idea**.
2. `utils.analyze_idea()` matches the idea against a keyword map (AI, Health, Nutrition, Education, Travel) using **word-boundary-aware, case-insensitive matching** — so "AI" never misfires inside words like "said". Results are **deterministic**: the same idea always returns the same SWOT. Ideas with no keyword match get a generic fallback SWOT.
3. `sentiment_model.get_sentiment()` scores the idea from positive/negative keyword signals (0–1, centered at 0.5).
4. `competitor_fetcher.fetch_competitors()` returns competitor cards.
5. Streamlit renders SWOT cards, the sentiment card, competitor cards, and a Matplotlib radar chart.

> **Honest status:** SWOT matching and sentiment scoring are keyword-based today. A BERT model via Hugging Face Transformers is the planned upgrade for sentiment (the `transformers` dependency is already declared), and live competitor lookup via SerpAPI / Google API is on the roadmap — the competitor list is currently a fixed placeholder set.

## 🛠 Tech stack

| Layer | Technology |
|---|---|
| UI | Streamlit (full dark theme, custom CSS) |
| Analysis | Python — keyword-based SWOT engine |
| Sentiment | Keyword scoring (BERT / Hugging Face Transformers — planned) |
| Pipeline | LangChain (declared dependency, pipeline work in progress) |
| Visualisation | Matplotlib (radar chart), NumPy |
| Language | Python 3.11+ |

## 🚀 Quick start

```bash
# 1. Clone the repo
git clone https://github.com/atharva18-hue/Ai-Startup-Idea-Validator.git
cd Ai-Startup-Idea-Validator

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Linux / Mac
# venv\Scripts\activate        # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
```

Open **http://localhost:8501** — pick an example idea (or type your own) and click **Analyze Idea**.

## 📁 Project structure

| File | What it does |
|---|---|
| `app.py` | Streamlit entry point — dark-theme UI, sidebar input, SWOT cards, radar chart, sentiment + competitor cards |
| `utils.py` | SWOT engine — keyword map, word-boundary-aware matching, deterministic results, generic fallback |
| `sentiment_model.py` | Keyword-based sentiment scorer (0–1, Positive / Neutral / Negative) |
| `competitor_fetcher.py` | Competitor lookup (currently a fixed placeholder set) |
| `requirements.txt` | `streamlit`, `transformers`, `langchain`, `scikit-learn`, `matplotlib` |

## 🔮 Roadmap

- BERT-based sentiment via Hugging Face Transformers (replacing keyword scoring)
- Live competitor fetching (SerpAPI / Google API)
- LangChain agent pipeline for idea scoring and recommendations
- Market-trend analytics and an investor-suitability score
- Multi-language support for non-English ideas

## 👤 Author

**Atharva Chavhan** — B.E. Computer Science, 2026 · GenAI / LLM / Python

- GitHub: https://github.com/atharva18-hue
- LinkedIn: https://www.linkedin.com/in/atharva-chavhan-b5742b259
- Email: atharvachavhan18@gmail.com

© 2025 Atharva Chavhan
