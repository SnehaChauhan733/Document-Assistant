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
    try:
        video_id = extract_video_id(video_url)
        logger.info(f"Fetching transcript for video ID: {video_id}")

        transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)

        # 1️⃣ Try English (manual or auto)
        try:
            transcript = transcript_list.find_transcript(["en"])
        except:
            try:
                transcript = transcript_list.find_generated_transcript(["en"])
            except:
                transcript = None

        # 2️⃣ If English not found, take FIRST available transcript (no translate)
        if transcript is None:
            transcript = transcript_list._transcripts[list(transcript_list._transcripts.keys())[0]]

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

    except Exception as e:
        logger.error(f"Transcript processing error: {e}")
        raise Exception("Transcript not available for this video.")
