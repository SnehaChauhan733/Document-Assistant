import logging
import re
import requests
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound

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

def get_video_title(video_url: str) -> str:
    """
    Fetches the video title using a simple HTML scrape to avoid heavy dependencies.
    """
    try:
        response = requests.get(video_url)
        if response.status_code == 200:
            matches = re.findall(r'<title>(.*?)</title>', response.text)
            if matches:
                 # YouTube titles usually end with " - YouTube"
                return matches[0].replace(" - YouTube", "")
        return "Unknown Title"
    except Exception as e:
        logger.warning(f"Failed to extract title: {e}")
        return "Unknown Title"

def get_transcript(video_url: str):
    """
    Fetches transcript using youtube_transcript_api directly.
    """
    try:
        video_id = extract_video_id(video_url)
        logger.info(f"Fetching transcript for video ID: {video_id}")

        # Fetch transcript
        try:
            transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
        except (TranscriptsDisabled, NoTranscriptFound):
            # Requirement: Return specific error message
            raise Exception("This video doesn’t have captions enabled. Please try a video with subtitles.")
        except Exception as e:
            logger.error(f"YouTubeTranscriptApi error: {e}")
            raise Exception("Failed to fetch transcript. The video might be private or unavailable.")

        # Combine text
        full_text = " ".join([item['text'] for item in transcript_list])
        
        # Get metadata (Best effort)
        title = get_video_title(video_url)

        metadata = {
            "title": title,
            "uploader": "Unknown", # youtube_transcript_api doesn't provide this
            "video_id": video_id,
            "source": video_url
        }

        return {
            "text": full_text.strip(),
            "metadata": metadata
        }

    except ValueError as ve:
         raise Exception(f"Invalid URL: {str(ve)}")
    except Exception as e:
        logger.error(f"Transcript processing error: {e}")
        # Re-raise nicely formatted exceptions
        raise e


