import logging
import re
import requests
import yt_dlp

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
    Fetches transcript using yt-dlp (Fallback due to youtube-transcript-api issues).
    """
    try:
        logger.info(f"Fetching transcript using yt-dlp for: {video_url}")
        
        ydl_opts = {
            'quiet': True,
            'skip_download': True,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            try:
                info = ydl.extract_info(video_url, download=False)
            except Exception as e:
                # If yt-dlp fails validation or network, try just generic extract
                logger.warning(f"yt-dlp extract failed fast: {e}")
                raise e

            metadata = {
                "title": info.get("title", "Unknown Title"),
                "uploader": info.get("uploader", "Unknown Uploader"),
                "video_id": info.get("id"),
                "source": video_url
            }
            
            # Find caption URL
            caption_url = None
            
            # 1. Check manual English subs
            if 'subtitles' in info and 'en' in info['subtitles']:
                 for sub in info['subtitles']['en']:
                     if sub['ext'] == 'json3':
                         caption_url = sub['url']
                         break
            
            # 2. Check auto-generated English subs
            if not caption_url and 'automatic_captions' in info and 'en' in info['automatic_captions']:
                for sub in info['automatic_captions']['en']:
                     if sub['ext'] == 'json3':
                         caption_url = sub['url']
                         break
            
            if not caption_url:
                 raise Exception("No English captions found for this video.")
                 
            logger.info("Found caption URL, downloading...")
            res = requests.get(caption_url)
            if res.status_code != 200:
                raise Exception("Failed to download captions from YouTube.")

            data = res.json()
            
            # Parse JSON3 (events -> segs -> utf8)
            full_text = ""
            if 'events' in data:
                for event in data['events']:
                    if 'segs' in event:
                        for seg in event['segs']:
                            if 'utf8' in seg:
                                full_text += seg['utf8'] + " "
            
            return {
                "text": full_text.strip(),
                "metadata": metadata
            }

    except Exception as e:
        logger.error(f"Transcript fetch error: {e}")
        raise Exception(f"Failed to fetch transcript: {str(e)}")

