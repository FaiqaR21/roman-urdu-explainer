"""
Roman Urdu Explainer - backend (FastAPI).

Simple words mein yeh file kya karti hai:
1. Ek chhota web server chalati hai (FastAPI).
2. ../frontend folder se web page dikhati hai.
3. Do API routes:
     POST /api/explain      -> English text lo, Roman Urdu explanation + quiz do
     POST /api/explain-pdf  -> PDF lo, text nikalo, phir wahi explanation + quiz do
4. Lambi lecture ko hisson (parts) mein todti hai, har hissa alag explain hota hai.

Agar GEMINI_API_KEY set nahi hai to "demo mode" chalta hai (sample jawab).
"""

import asyncio
import io
import json
import os
from pathlib import Path

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from pypdf import PdfReader

BACKEND_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BACKEND_DIR.parent / "frontend"
load_dotenv(BACKEND_DIR / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()

PART_CHARS = 9000   # ek hissa (part) kitna lamba ho
MAX_PARTS = 6       # zyada se zyada kitne hisse (free tier ki limit ka khayal)
MAX_PDF_MB = 15

app = FastAPI(title="Roman Urdu Explainer")


class ExplainRequest(BaseModel):
    text: str = Field(..., min_length=20, description="English lecture text")
    level: str = Field("simple", description="simple | detailed")


PROMPT = """You are a friendly university teacher in Pakistan.
Explain the lecture text below to a student in ROMAN URDU
(Urdu written with English letters, e.g. "Yeh concept bohat simple hai").

Rules:
- Use easy, everyday Roman Urdu. Keep technical terms in English
  (e.g. "database", "algorithm") but explain what they mean.
- Do not invent facts that are not in the text.
- The text may come from PDF slides: ignore page numbers, headers,
  footers and broken line breaks.
- Style: {style}
{part_note}
Also write {n_quiz} multiple-choice quiz questions (in Roman Urdu) that
check understanding of THIS text. Each has exactly 4 options and one
correct answer.

Return ONLY valid JSON with exactly these keys:
{{
  "title": "short topic title in English",
  "summary": "3-5 line Roman Urdu summary",
  "key_points": ["Roman Urdu bullet", "..."],
  "examples": ["real-life example in Roman Urdu", "..."],
  "glossary": [{{"term": "English term", "meaning": "Roman Urdu meaning"}}],
  "quiz": [{{"question": "...", "options": ["A", "B", "C", "D"],
            "answer_index": 0, "explanation": "short reason why this is correct, in Roman Urdu"}}]
}}

Lecture text:
\"\"\"{text}\"\"\"
"""

STYLES = {
    "simple": "very short and simple, like explaining to a friend before the exam",
    "detailed": "detailed, step by step, with more points and examples",
}


def demo_part() -> dict:
    return {
        "title": "Demo mode (API key nahi mili)",
        "summary": (
            "Yeh demo jawab hai. backend/.env file mein GEMINI_API_KEY set nahi hai, "
            "is liye asli explanation nahi ban rahi. README ka Step 3 dekhein."
        ),
        "key_points": [
            "Aap English lecture paste ya PDF upload karte hain.",
            "AI usay asaan Roman Urdu mein samjhata hai.",
            "Aakhir mein quiz se check karein ke samajh aaya ya nahi.",
        ],
        "examples": ["Jaise dost exam se pehle 5 minute mein chapter samjha deta hai."],
        "glossary": [{"term": "API key", "meaning": "Secret password jis se app AI se baat karti hai"}],
        "quiz": [
            {
                "question": "Is app mein lecture kis zabaan mein samjhaya jata hai?",
                "options": ["French", "Roman Urdu", "Chinese", "Arabic"],
                "answer_index": 1,
                "explanation": "App ka naam hi Roman Urdu Explainer hai!",
            }
        ],
    }


# ---------- Text helpers ----------

def split_into_parts(text: str) -> list[str]:
    """Lambe text ko ~PART_CHARS ke hisson mein todo, paragraph pe break karke."""
    text = text.strip()
    if len(text) <= PART_CHARS:
        return [text]
    parts, current = [], ""
    for para in text.split("\n\n"):
        while len(para) > PART_CHARS:  # bohat lamba paragraph: seedha kaat do
            if current:
                parts.append(current)
                current = ""
            parts.append(para[:PART_CHARS])
            para = para[PART_CHARS:]
        if current and len(current) + len(para) + 2 > PART_CHARS:
            parts.append(current)
            current = para
        else:
            current = f"{current}\n\n{para}" if current else para
    if current.strip():
        parts.append(current)
    return [p for p in parts if p.strip()]


def pdf_to_text(data: bytes) -> tuple[str, int]:
    """PDF ke har page se text nikalo. Returns (text, page_count)."""
    try:
        reader = PdfReader(io.BytesIO(data))
    except Exception:
        raise HTTPException(400, "Yeh PDF khul nahi rahi. Koi aur file try karein.")
    if reader.is_encrypted:
        raise HTTPException(400, "Yeh PDF password se locked hai.")
    pages = [(page.extract_text() or "").strip() for page in reader.pages]
    return "\n\n".join(p for p in pages if p), len(reader.pages)


# ---------- Gemini ----------

async def ask_gemini(client: httpx.AsyncClient, prompt: str) -> dict:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.4, "responseMimeType": "application/json"},
    }
    if GEMINI_MODEL.startswith("gemini-2.5-flash"):
        body["generationConfig"]["thinkingConfig"] = {"thinkingBudget": 0}  # tez aur sasta

    for attempt in range(3):
        r = await client.post(url, headers={"x-goog-api-key": GEMINI_API_KEY}, json=body)
        if r.status_code in (429, 503) and attempt < 2:
            await asyncio.sleep(15 * (attempt + 1))  # free limit: thora ruk kar dobara
            continue
        break

    if r.status_code == 429:
        raise HTTPException(429, "Free limit poori ho gayi. 1-2 minute baad dobara try karein.")
    if r.status_code in (400, 401, 403):
        raise HTTPException(502, "API key ghalat hai ya kaam nahi kar rahi. backend/.env check karein.")
    if r.status_code != 200:
        raise HTTPException(502, f"Gemini error {r.status_code}. Thori der baad try karein.")

    try:
        parts = r.json()["candidates"][0]["content"]["parts"]
        raw = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        return json.loads(raw)
    except (KeyError, IndexError, json.JSONDecodeError):
        raise HTTPException(502, "AI ka jawab samajh nahi aaya. Dobara try karein.")


def clean_quiz(quiz) -> list[dict]:
    """Sirf theek bane hue sawal rakho (4 options, sahi answer index)."""
    good = []
    for q in quiz or []:
        try:
            opts = [str(o) for o in q["options"]][:4]
            idx = int(q["answer_index"])
            if len(opts) == 4 and 0 <= idx < 4 and q.get("question"):
                why = str(q.get("explanation", "")).removeprefix("Roman Urdu:").strip()
                good.append({"question": str(q["question"]), "options": opts,
                             "answer_index": idx, "explanation": why})
        except (KeyError, TypeError, ValueError):
            continue
    return good


async def explain_text(text: str, level: str) -> dict:
    parts = split_into_parts(text)
    trimmed = len(parts) > MAX_PARTS
    parts = parts[:MAX_PARTS]
    total = len(parts)
    style = STYLES.get(level, STYLES["simple"])
    n_quiz = 5 if total == 1 else (3 if total <= 3 else 2)

    if not GEMINI_API_KEY:
        results, demo = [demo_part() for _ in parts], True
    else:
        results, demo = [], False
        async with httpx.AsyncClient(timeout=120) as client:
            for i, part in enumerate(parts, start=1):  # ek ek kar ke (free limit ke liye)
                note = (f"\nThis is part {i} of {total} of a longer lecture. Explain only this part.\n"
                        if total > 1 else "")
                prompt = PROMPT.format(style=style, part_note=note, n_quiz=n_quiz, text=part)
                results.append(await ask_gemini(client, prompt))

    quiz, sections = [], []
    for r in results:
        quiz.extend(clean_quiz(r.get("quiz")))
        sections.append({
            "title": r.get("title", ""),
            "summary": r.get("summary", ""),
            "key_points": r.get("key_points", []),
            "examples": r.get("examples", []),
            "glossary": r.get("glossary", []),
        })

    return {
        "title": sections[0]["title"],
        "sections": sections,
        "quiz": quiz[:10],
        "parts": total,
        "trimmed": trimmed,
        "demo": demo,
    }


# ---------- Routes ----------

@app.post("/api/explain")
async def explain(req: ExplainRequest):
    return await explain_text(req.text, req.level)


@app.post("/api/explain-pdf")
async def explain_pdf(file: UploadFile = File(...), level: str = Form("simple")):
    if not (file.filename or "").lower().endswith(".pdf"):
        raise HTTPException(400, "Sirf PDF file upload karein.")
    data = await file.read()
    if len(data) > MAX_PDF_MB * 1024 * 1024:
        raise HTTPException(400, f"PDF bohat bari hai. Max {MAX_PDF_MB} MB.")

    text, page_count = pdf_to_text(data)
    if len(text) < 20:
        raise HTTPException(400, "Is PDF mein text nahi mila. Shayad yeh scanned images hain, "
                                 "aisi PDF abhi support nahi hai.")

    answer = await explain_text(text, level)
    answer["source"] = {"filename": file.filename, "pages": page_count}
    return answer


@app.get("/api/health")
def health():
    return {"ok": True, "model": GEMINI_MODEL, "demo_mode": not GEMINI_API_KEY}


@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")
