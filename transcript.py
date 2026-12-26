
import re
from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(video_url: str) -> str:
    """Extract YouTube video ID from a URL."""

    patterns = [
        r"(?:v=)([a-zA-Z0-9_-]{11})",
        r"youtu\.be/([a-zA-Z0-9_-]{11})",
        r"youtube\.com/shorts/([a-zA-Z0-9_-]{11})",
        r"youtube\.com/embed/([a-zA-Z0-9_-]{11})"
    ]

    for pattern in patterns:
        match = re.search(pattern, video_url)

        if match:
            return match.group(1)

    raise ValueError("Invalid YouTube URL!")


def get_transcript(video_url: str) -> str:
    """Fetch and clean YouTube video transcript."""

    video_id = extract_video_id(video_url)

    api = YouTubeTranscriptApi()

    try:
        transcript = api.fetch(
            video_id,
            languages=["en", "hi"]
        )

        transcript_text = " ".join(
            snippet.text for snippet in transcript
        )

        cleaned_text = re.sub(
            r"\s+",
            " ",
            transcript_text
        ).strip()

        if not cleaned_text:
            raise ValueError("Transcript is empty!")

        print("Transcript extracted successfully!")

        return cleaned_text

    except Exception as error:
        raise RuntimeError(
            f"Transcript extraction failed: {error}"
        ) from error
