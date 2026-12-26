
import time
from google import genai
from google.genai import types

from config import GEMINI_API_KEY, GEMINI_MODEL
from models import KnowledgeOutput


# Initialize Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


SYSTEM_PROMPT = """
You are a Senior Educator and Expert Learning Content Creator.

Your task is to convert YouTube video transcripts into structured
educational knowledge.

Follow these instructions carefully:

1. Write a clear, professional and detailed summary.
2. Identify the most important key takeaways.
3. Generate exactly 5 multiple-choice questions (MCQs).
4. Every question must have exactly 4 options.
5. Only one option must be correct.
6. Provide the correct answer for every question.
7. Explain why the answer is correct using a clear rationale.
8. Questions must test understanding, not just memorization.
9. Use only information supported by the transcript.
10. Never invent facts that are not present in the transcript.
"""


def process_transcript(transcript: str) -> KnowledgeOutput:
    """Generate structured learning content using Gemini."""

    if not transcript.strip():
        raise ValueError("Transcript cannot be empty!")

    prompt = f"""
    Analyze the following YouTube transcript.

    Generate:
    - A professional summary.
    - Important key takeaways.
    - Exactly 5 MCQs with four options each.
    - Correct answers and rationales.

    VIDEO TRANSCRIPT:
    {transcript}
    """

    max_retries = 3

    for attempt in range(max_retries):
        try:
            print("Sending transcript to Gemini AI...")

            response = client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    response_mime_type="application/json",
                    response_schema=KnowledgeOutput,
                    temperature=0.3
                )
            )

            result = KnowledgeOutput.model_validate_json(
                response.text
            )

            print("AI processing completed successfully!")

            return result

        except Exception as error:
            print(f"Attempt {attempt + 1} failed: {error}")

            if attempt == max_retries - 1:
                raise RuntimeError(
                    "Gemini processing failed after 3 attempts."
                ) from error

            time.sleep(2 ** attempt)
