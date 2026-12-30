from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import Base, engine, get_db
from app.models import Note, AIHistory
from app.schemas import (
    NoteCreate,
    NoteUpdate,
    NoteResponse,
    AIRequest,
    AIResponse
)
from app.ai import ask_ai

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Local AI-Powered CRUD API",
    description="Notes management API with local Ollama AI integration",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Local AI-Powered CRUD API is running"}


# CREATE NOTE
@app.post("/notes/", response_model=NoteResponse)
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    new_note = Note(title=note.title, content=note.content)
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return new_note


# GET ALL NOTES
@app.get("/notes/", response_model=List[NoteResponse])
def get_notes(db: Session = Depends(get_db)):
    return db.query(Note).all()


# GET NOTE BY ID
@app.get("/notes/{note_id}", response_model=NoteResponse)
def get_note(note_id: int, db: Session = Depends(get_db)):
    note = db.query(Note).filter(Note.id == note_id).first()

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    return note


# UPDATE NOTE
@app.put("/notes/{note_id}", response_model=NoteResponse)
def update_note(
    note_id: int,
    updated_note: NoteUpdate,
    db: Session = Depends(get_db)
):
    note = db.query(Note).filter(Note.id == note_id).first()

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    if updated_note.title is not None:
        note.title = updated_note.title

    if updated_note.content is not None:
        note.content = updated_note.content

    db.commit()
    db.refresh(note)
    return note


# DELETE NOTE
@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    note = db.query(Note).filter(Note.id == note_id).first()

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    db.delete(note)
    db.commit()

    return {"message": "Note deleted successfully"}


# ASK LOCAL AI
@app.post("/ai/ask", response_model=AIResponse)
def ai_ask(request: AIRequest, db: Session = Depends(get_db)):
    try:
        answer = ask_ai(request.question)
    except RuntimeError:
        raise HTTPException(
            status_code=503,
            detail="Ollama is unavailable. Please check the Ollama service."
        )

    history = AIHistory(
        question=request.question,
        answer=answer
    )

    db.add(history)
    db.commit()
    db.refresh(history)

    return history


# GET AI HISTORY
@app.get("/ai/history", response_model=List[AIResponse])
def ai_history(db: Session = Depends(get_db)):
    return db.query(AIHistory).order_by(AIHistory.id.desc()).all()
