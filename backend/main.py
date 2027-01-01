# =============================================================
# MAIN.PY — Servidor FastAPI
# Para rodar: python -m uvicorn main:app --reload --port 8000
# =============================================================

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel
import sqlite3
import os
import io
from pathlib import Path
from gtts import gTTS

from case_data import CASE, SUSPECTS, EVIDENCE
from ai_suspect import ask_suspect

app = FastAPI(title="Interrogatório — API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

FRONTEND_DIR = Path(__file__).parent.parent / "frontend"
DB_PATH      = Path(__file__).parent / "investigation.db"

# ——— BANCO DE DADOS ——————————————————————————————————————
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            suspect_id TEXT NOT NULL,
            role       TEXT NOT NULL,
            content    TEXT NOT NULL,
            timestamp  DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS viewed_evidence (
            evidence_id TEXT PRIMARY KEY,
            viewed_at   DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

init_db()

def get_history(suspect_id: str) -> list[dict]:
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT role, content FROM conversations WHERE suspect_id = ? ORDER BY id", (suspect_id,))
    rows = c.fetchall()
    conn.close()
    return [{"role": r[0], "content": r[1]} for r in rows]

def save_message(suspect_id: str, role: str, content: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO conversations (suspect_id, role, content) VALUES (?, ?, ?)", (suspect_id, role, content))
    conn.commit()
    conn.close()

# ——— MODELOS ——————————————————————————————————————————————
class QuestionRequest(BaseModel):
    question: str
    evidence_id: str | None = None

class ConclusionRequest(BaseModel):
    accused_id: str
    motive: str
    evidence_ids: list[str]

# ——— ROTAS API ————————————————————————————————————————————

@app.get("/api/tts")
def text_to_speech(text: str):
    """Converte texto em áudio MP3 via gTTS."""
    tts = gTTS(text=text, lang="pt", slow=False)
    buf = io.BytesIO()
    tts.write_to_fp(buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="audio/mpeg")

@app.get("/api/case")
def get_case():
    return {
        "title": CASE["title"],
        "description": CASE["description"],
        "victim": CASE["victim"],
        "timeline": CASE["true_timeline"],
        "suspect_count": len(SUSPECTS),
        "evidence_count": len(EVIDENCE),
    }

@app.get("/api/suspects")
def get_suspects():
    return [
        {
            "id": s["id"],
            "name": s["name"],
            "age": s["age"],
            "job": s["job"],
            "photo": s["photo"],
            "relation_to_victim": s["relation_to_victim"],
            "initial_statement": s["initial_statement"],
        }
        for s in SUSPECTS.values()
    ]

@app.get("/api/suspects/{suspect_id}")
def get_suspect(suspect_id: str):
    if suspect_id not in SUSPECTS:
        raise HTTPException(status_code=404, detail="Suspeito não encontrado")
    s = SUSPECTS[suspect_id]
    return {
        "id": s["id"],
        "name": s["name"],
        "age": s["age"],
        "job": s["job"],
        "photo": s["photo"],
        "relation_to_victim": s["relation_to_victim"],
        "initial_statement": s["initial_statement"],
    }

@app.get("/api/evidence")
def get_evidence():
    return EVIDENCE

@app.get("/api/evidence/{evidence_id}")
def get_evidence_detail(evidence_id: str):
    ev = next((e for e in EVIDENCE if e["id"] == evidence_id), None)
    if not ev:
        raise HTTPException(status_code=404, detail="Evidência não encontrada")
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT OR IGNORE INTO viewed_evidence (evidence_id) VALUES (?)", (evidence_id,))
    conn.commit()
    conn.close()
    return ev

@app.get("/api/interrogation/{suspect_id}/history")
def get_conversation_history(suspect_id: str):
    if suspect_id not in SUSPECTS:
        raise HTTPException(status_code=404, detail="Suspeito não encontrado")
    return {"suspect_id": suspect_id, "history": get_history(suspect_id)}

@app.post("/api/interrogation/{suspect_id}/ask")
async def ask_question(suspect_id: str, body: QuestionRequest):
    if suspect_id not in SUSPECTS:
        raise HTTPException(status_code=404, detail="Suspeito não encontrado")

    evidence_text = None
    if body.evidence_id:
        ev = next((e for e in EVIDENCE if e["id"] == body.evidence_id), None)
        if ev:
            evidence_text = f"{ev['title']}: {ev['content']}"

    history = get_history(suspect_id)
    answer = await ask_suspect(
        suspect_id=suspect_id,
        history=history,
        new_message=body.question,
        evidence_presented=evidence_text
    )

    save_message(suspect_id, "user", body.question)
    save_message(suspect_id, "assistant", answer)

    return {
        "suspect_id": suspect_id,
        "question": body.question,
        "answer": answer,
        "evidence_used": evidence_text is not None,
    }

@app.delete("/api/interrogation/{suspect_id}/reset")
def reset_conversation(suspect_id: str):
    if suspect_id not in SUSPECTS:
        raise HTTPException(status_code=404, detail="Suspeito não encontrado")
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM conversations WHERE suspect_id = ?", (suspect_id,))
    conn.commit()
    conn.close()
    return {"message": "Histórico limpo"}

@app.post("/api/conclusion")
def submit_conclusion(body: ConclusionRequest):
    if body.accused_id not in SUSPECTS:
        raise HTTPException(status_code=404, detail="Suspeito não encontrado")

    accused      = SUSPECTS[body.accused_id]
    is_correct   = body.accused_id == CASE["true_culprit_id"]
    true_culprit = SUSPECTS[CASE["true_culprit_id"]]

    relevant = ["ev_03", "ev_05", "ev_06", "ev_07", "ev_10", "ev_11"]
    evidence_score = sum(1 for eid in body.evidence_ids if eid in relevant)

    if is_correct:
        if evidence_score >= 4:
            verdict = "Excelente investigação. Você identificou o culpado com provas sólidas."
        elif evidence_score >= 2:
            verdict = "Acusação correta, mas sua base de evidências poderia ser mais robusta."
        else:
            verdict = "Você chegou ao culpado certo, mas sem evidências suficientes."
    else:
        verdict = f"Acusação incorreta. {accused['name']} não cometeu o crime. A investigação apontava para {true_culprit['name']}."

    return {
        "is_correct": is_correct,
        "accused_name": accused["name"],
        "verdict": verdict,
        "true_culprit": true_culprit["name"] if not is_correct else None,
        "true_motive": CASE["true_motive"],
        "evidence_score": evidence_score,
        "max_evidence_score": len(relevant),
    }

@app.get("/api/progress")
def get_progress():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT DISTINCT suspect_id FROM conversations")
    interrogated = [r[0] for r in c.fetchall()]
    c.execute("SELECT COUNT(*) FROM conversations WHERE role = 'user'")
    total_questions = c.fetchone()[0]
    c.execute("SELECT evidence_id FROM viewed_evidence")
    viewed_evidence = [r[0] for r in c.fetchall()]
    conn.close()

    return {
        "suspects_interrogated": interrogated,
        "suspects_interrogated_count": len(interrogated),
        "total_suspects": len(SUSPECTS),
        "total_questions": total_questions,
        "viewed_evidence": viewed_evidence,
        "viewed_evidence_count": len(viewed_evidence),
        "total_evidence": len(EVIDENCE),
    }

# ——— FRONTEND ————————————————————————————————————————————
@app.get("/")
def serve_index():
    return FileResponse(str(FRONTEND_DIR / "index.html"))

@app.get("/style.css")
def serve_css():
    return FileResponse(str(FRONTEND_DIR / "style.css"), media_type="text/css")

@app.get("/app.js")
def serve_js():
    return FileResponse(str(FRONTEND_DIR / "app.js"), media_type="application/javascript")

@app.get("/{page}.html")
def serve_page(page: str):
    f = FRONTEND_DIR / f"{page}.html"
    if f.exists():
        return FileResponse(str(f))
    raise HTTPException(status_code=404)


