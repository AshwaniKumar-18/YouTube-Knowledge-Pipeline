
import os

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from config import GOOGLE_CREDENTIALS_FILE, GOOGLE_TOKEN_FILE
from models import KnowledgeOutput


# Permissions required to create and edit Google Docs
SCOPES = [
    "https://www.googleapis.com/auth/documents",
    "https://www.googleapis.com/auth/drive.file"
]


def authenticate_google():
    """Authenticate user through Google OAuth."""

    creds = None

    # Load existing token if available
    if os.path.exists(GOOGLE_TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(
            GOOGLE_TOKEN_FILE,
            SCOPES
        )

    # Refresh expired credentials or request login
    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                GOOGLE_CREDENTIALS_FILE,
                SCOPES
            )

            creds = flow.run_local_server(port=0)

        # Save authentication token
        with open(GOOGLE_TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    print("Google authentication successful!")

    return creds


def create_google_doc(content: KnowledgeOutput, video_title: str):
    """Create and format a Google Doc."""

    creds = authenticate_google()

    service = build(
        "docs",
        "v1",
        credentials=creds
    )

    # Create a new document
    document = service.documents().create(
        body={
            "title": f"YouTube Knowledge - {video_title}"
        }
    ).execute()

    document_id = document["documentId"]

    requests = []
    text_content = ""
    formatting = []

    def add_text(text, style=None):
        global_dummy = None

        start = len(text_content) + 1
        text_content_local = text + "\n"

        formatting.append(
            (start, start + len(text_content_local), style)
        )

        return text_content_local

    # Build document content
    text_content += add_text("VIDEO SUMMARY", "HEADING_1")

    text_content += content.summary + "\n\n"

    text_content += add_text("KEY TAKEAWAYS", "HEADING_1")

    for point in content.key_takeaways:
        text_content += "• " + point + "\n"

    text_content += "\n"

    text_content += add_text("QUIZ - 5 MCQs", "HEADING_1")

    for index, question in enumerate(content.quiz, start=1):

        text_content += f"\n{index}. {question.question}\n"

        for option_index, option in enumerate(question.options):
            text_content += (
                f"   {chr(65 + option_index)}. {option}\n"
            )

        text_content += (
            f"Correct Answer: {question.correct_answer}\n"
        )

        text_content += (
            f"Rationale: {question.rationale}\n"
        )

    # Insert text into Google Doc
    requests.append({
        "insertText": {
            "location": {"index": 1},
            "text": text_content
        }
    })

    # Apply heading styles
    for start, end, style in formatting:

        if style:
            requests.append({
                "updateParagraphStyle": {
                    "range": {
                        "startIndex": start,
                        "endIndex": end
                    },
                    "paragraphStyle": {
                        "namedStyleType": style
                    },
                    "fields": "namedStyleType"
                }
            })

    service.documents().batchUpdate(
        documentId=document_id,
        body={"requests": requests}
    ).execute()

    doc_url = (
        f"https://docs.google.com/document/d/{document_id}/edit"
    )

    print("Google Doc created successfully!")
    print("Document URL:", doc_url)

    return doc_url
