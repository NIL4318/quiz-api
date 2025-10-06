from sqlalchemy.orm import Session
from . import models, schemas

def create_quiz(db: Session, quiz: schemas.QuizCreate):
    db_quiz = models.Quiz(title=quiz.title)
    db.add(db_quiz)
    db.commit()
    db.refresh(db_quiz)

    for q in quiz.questions:
        db_question = models.Question(
            quiz_id=db_quiz.id,
            question_text=q.question_text,
            answer=q.answer
        )
        db.add(db_question)
    db.commit()
    return db_quiz

def get_quizzes(db: Session):
    return db.query(models.Quiz).all()

def grade_quiz(db: Session, submission: schemas.QuizSubmission):
    correct_count = 0
    for ans in submission.answers:
        question = db.query(models.Question).filter(models.Question.id == ans.question_id).first()
        if question and question.answer.strip().lower() == ans.answer.strip().lower():
            correct_count += 1
    total_questions = db.query(models.Question).filter(models.Question.quiz_id == submission.quiz_id).count()
    return {
        "quiz_id": submission.quiz_id,
        "total_questions": total_questions,
        "correct_answers": correct_count
    }
