
from transcript import get_transcript
from ai_processor import process_transcript
from google_docs import create_google_doc


def main():

    print("=" * 50)
    print("YOUTUBE TO KNOWLEDGE PIPELINE")
    print("=" * 50)

    # Step 1: Get YouTube URL
    video_url = input("\nEnter YouTube video URL: ").strip()

    try:
        # Step 2: Extract transcript
        print("\n[1/4] Extracting YouTube transcript...")

        transcript = get_transcript(video_url)

        print(f"Transcript length: {len(transcript)} characters")

        # Step 3: Generate AI content
        print("\n[2/4] Generating learning content...")

        knowledge = process_transcript(transcript)

        print("\n[3/4] AI content generated successfully!")

        # Step 4: Create Google Doc
        print("\n[4/4] Saving content to Google Docs...")

        video_title = "YouTube Learning Notes"

        doc_url = create_google_doc(
            knowledge,
            video_title
        )

        print("\n" + "=" * 50)
        print("PROJECT COMPLETED SUCCESSFULLY!")
        print("=" * 50)

        print("\nYour Google Document:")
        print(doc_url)

    except Exception as error:
        print(f"\nERROR: {error}")


if __name__ == "__main__":
    main()
