from pydantic import BaseModel, ConfigDict

# Base quiz/question model
class QuestionBase(BaseModel):
    question: str
    answer: str

# For creating a question
class QuestionCreate(QuestionBase):
    model_config = ConfigDict(from_attributes=True)

# For returning a question without answer
class QuestionOut(BaseModel):
    id: int
    question: str
    model_config = ConfigDict(from_attributes=True)

# For returning a quiz
class QuizBase(BaseModel):
    question: str
    answer: str

class QuizCreate(QuizBase):
    model_config = ConfigDict(from_attributes=True)

class QuizOut(QuizBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

# For submissions
class QuizSubmission(BaseModel):
    id: int
    user_answer: str
    model_config = ConfigDict(from_attributes=True)


# For returning quiz score/results
class ScoreOut(BaseModel):
    quiz_id: int
    correct_answers: int
    total_questions: int
    model_config = ConfigDict(from_attributes=True)

class AnswerSubmission(BaseModel):
    question_id: int
    selected_option: str  # or int if your options are numbered
    model_config = ConfigDict(from_attributes=True)