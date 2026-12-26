
from pydantic import BaseModel, Field
from typing import List


class QuizQuestion(BaseModel):
    question: str = Field(description="The MCQ question")

    options: List[str] = Field(
        min_length=4,
        max_length=4,
        description="Exactly four answer options"
    )

    correct_answer: str = Field(
        description="The correct answer"
    )

    rationale: str = Field(
        description="Explanation of why the answer is correct"
    )


class KnowledgeOutput(BaseModel):
    summary: str = Field(
        description="Professional summary of the YouTube video"
    )

    key_takeaways: List[str] = Field(
        description="Important learning points from the video"
    )

    quiz: List[QuizQuestion] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five multiple-choice questions"
    )
