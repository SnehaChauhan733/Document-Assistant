import logging
import re
from youtube_transcript_api import (
    YouTubeTranscriptApi,
    TranscriptsDisabled,
    NoTranscriptFound,
)

logger = logging.getLogger(__name__)


def extract_video_id(url: str) -> str:
    """
    Extracts video ID from a YouTube URL.
    """
    pattern = r"(?:v=|youtu\.be/)([a-zA-Z0-9_-]{11})"
    match = re.search(pattern, url)
    if not match:
        raise ValueError("Invalid YouTube URL")
    return match.group(1)


def get_transcript(video_url: str):
    """
    Fetch transcript using YouTubeTranscriptAPI with:
    - English captions
    - Auto-generated English captions
    - Auto-translate any language to English
    """
    try:
        video_id = extract_video_id(video_url)
        logger.info(f"Fetching transcript for video ID: {video_id}")

        transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)

        transcript = None

        # 1️⃣ Try manual English captions
        try:
            transcript = transcript_list.find_transcript(["en"])
            logger.info("Found manual English transcript")
        except:
            pass

        # 2️⃣ Try auto-generated English captions
        if transcript is None:
            try:
                transcript = transcript_list.find_generated_transcript(["en"])
                logger.info("Found auto-generated English transcript")
            except:
                pass

        # 3️⃣ Translate first available transcript to English
        if transcript is None:
            for t in transcript_list:
                try:
                    transcript = t.translate("en")
                    logger.info("Translated transcript to English")
                    break
                except:
                    continue

        if transcript is None:
            raise Exception(
                "This video doesn’t have captions enabled. Please try a video with subtitles."
            )

        transcript_data = transcript.fetch()
        full_text = " ".join([item["text"] for item in transcript_data])

        return {
            "text": full_text.strip(),
            "metadata": {
                "title": "Unknown Title",
                "video_id": video_id,
                "source": video_url,
            },
        }

    except TranscriptsDisabled:
        raise Exception(
            "This video doesn’t have captions enabled. Please try a video with subtitles."
        )

    except NoTranscriptFound:
        raise Exception(
            "This video doesn’t have captions enabled. Please try a video with subtitles."
        )

    except ValueError as ve:
        raise Exception(f"Invalid URL: {str(ve)}")

    except Exception as e:
        logger.error(f"Transcript processing error: {e}")
        raise Exception("Transcript not available for this video.")
