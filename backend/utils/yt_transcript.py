import logging
import re
from youtube_transcript_api import (
    YouTubeTranscriptApi,
    TranscriptsDisabled,
    NoTranscriptFound,
)

logger = logging.getLogger(__name__)


def extract_video_id(url: str) -> str:
    pattern = r"(?:v=|youtu\.be/)([a-zA-Z0-9_-]{11})"
    match = re.search(pattern, url)
    if not match:
        raise ValueError("Invalid YouTube URL")
    return match.group(1)


def get_transcript(video_url: str):
    """
    Stable + production-safe transcript fetcher.
    Works for:
    - English captions
    - Auto-generated captions
    - Other languages (no private API usage)
    """
    try:
        video_id = extract_video_id(video_url)
        logger.info(f"Fetching transcript for video ID: {video_id}")

        transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)

        transcript = None

        # 1️⃣ Try manual English captions
        try:
            transcript = transcript_list.find_transcript(["en"])
            logger.info("Using manual English transcript")
        except:
            pass

        # 2️⃣ Try auto-generated English captions
        if transcript is None:
            try:
                transcript = transcript_list.find_generated_transcript(["en"])
                logger.info("Using auto-generated English transcript")
            except:
                pass

        # 3️⃣ Fallback: use FIRST available transcript (OFFICIAL WAY)
        if transcript is None:
            for t in transcript_list:
                transcript = t
                logger.info(f"Using fallback transcript language: {t.language}")
                break

        if transcript is None:
            raise Exception(
                "This video doesn’t have captions enabled. Please try a video with subtitles."
            )

        transcript_data = transcript.fetch()
        full_text = " ".join(item["text"] for item in transcript_data)

        return {
            "text": full_text.strip(),
            "metadata": {
                "video_id": video_id,
                "source": video_url,
                "language": transcript.language,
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
        raise Exception(str(ve))

    except Exception as e:
        logger.error(f"Transcript processing error: {e}")
        raise Exception("Transcript not available for this video.")
