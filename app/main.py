from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import SessionLocal, engine

# Create all database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Quiz API")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Root endpoint
@app.get("/")
def root():
    return {"message": "Quiz API is running"}

# Create a new quiz
@app.post("/quizzes/", response_model=schemas.QuizOut)
def create_quiz(quiz: schemas.QuizCreate, db: Session = Depends(get_db)):
    return crud.create_quiz(db=db, quiz=quiz)

# Get all quizzes
@app.get("/quizzes/", response_model=list[schemas.QuizOut])
def read_quizzes(db: Session = Depends(get_db)):
    return crud.get_quizzes(db=db)

# Create a question
@app.post("/questions/", response_model=schemas.QuestionOut)
def create_question(question: schemas.QuestionCreate, db: Session = Depends(get_db)):
    return crud.create_question(db=db, question=question)

# Get questions for a quiz
@app.get("/quizzes/{quiz_id}/questions/", response_model=list[schemas.QuestionOut])
def get_questions(quiz_id: int, db: Session = Depends(get_db)):
    return crud.get_questions(db=db, quiz_id=quiz_id)

# Submit answers and grade quiz
@app.post("/quizzes/{quiz_id}/submit/", response_model=schemas.ScoreOut)
def submit_quiz(quiz_id: int, submission: schemas.QuizSubmission, db: Session = Depends(get_db)):
    return crud.grade_quiz(db=db, submission=submission)

# Optional: get quiz result by submission id
@app.get("/submissions/{submission_id}/score/", response_model=schemas.ScoreOut)
def get_score(submission_id: int, db: Session = Depends(get_db)):
    return crud.get_score(db=db, submission_id=submission_id)
