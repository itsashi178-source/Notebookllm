# 📓 Marginalia

A NotebookLM-inspired study notebook built with Streamlit and the Google Gemini API.

## Features
- AI Chat, flip Flashcards, Mind Map and Study Planner
- Sources panel: upload PDFs, paste text, select or remove sources, multiple notebooks
- Video Overview: narrated MP4 with slides
- YouTube Summarizer: summary and key takeaways, with timestamps, and transcript paste or .txt/.srt upload
- Quiz Generator: multiple choice with scores and explanations
- PDF Short Notes: headed notes, downloadable as Markdown

## Run locally (Python 3.10+)
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .streamlit/secrets.toml.example .streamlit/secrets.toml   # Windows: copy
streamlit run app.py
```
Create an API key at https://aistudio.google.com/apikey (free tier) and put it
in `.streamlit/secrets.toml`.

## Upload to GitHub
1. On github.com choose **New repository**, name it and click **Create**.
2. Click **uploading an existing file**, drag in `app.py`, `requirements.txt` and
   `README.md`, then **Commit changes**.
3. Hidden files are easy to lose when dragging. Use **Add file > Create new file**,
   type each name exactly, paste its contents and commit:
   - `.gitignore`
   - `.streamlit/config.toml`
   - `.streamlit/secrets.toml.example`
4. Never upload `.streamlit/secrets.toml`.

With Git instead:
```bash
git init
git add .
git commit -m "Initial app"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git push -u origin main
```

## Deploy on Streamlit Community Cloud
1. Sign in at https://share.streamlit.io with GitHub.
2. Click **Create app** and choose to deploy from GitHub.
3. Select your repository, branch `main`, main file `app.py`.
4. Open **Advanced settings**, pick Python 3.12 and paste your `secrets.toml`
   contents into **Secrets**.
5. Click **Deploy**.

## Limitations
- Data lives only in the browser session.
- YouTube often blocks cloud server IPs; paste the transcript if fetching fails.
- Scanned PDFs need OCR first.
- Narration and slides are English only. Narration text is sent to Google's
  text-to-speech service through gTTS; source text is sent to Google (free-tier data may be used to improve its products).
- AI output can be wrong, so check important facts.
- On a public app, set `APP_PASSWORD` so strangers cannot spend your free quota.

## Video generation dependencies
Gemini writes the script, gTTS (online, no key) narrates it, Pillow draws the slides
and imageio-ffmpeg supplies FFmpeg to build the MP4. No `packages.txt` is needed.
