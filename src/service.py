import os
import sys

from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api.formatters import (
    TextFormatter,
)

from .utils import extract_video_id, get_downloads_path
import yt_dlp


class YouTubeTranscriptService:
    """Service class for fetching YouTube video transcripts and downloading audio."""

    def __init__(self):
        self.api = YouTubeTranscriptApi()

    def fetch(
        self,
        video_url_or_id: str,
    ):
        """Fetch transcript."""
        video_id = extract_video_id(video_url_or_id)
        return self.api.fetch(video_id, languages=["en", "pt"])

    def get_transcript_text(
        self,
        video_url_or_id: str,
    ) -> str:
        """Get transcript as plain text."""
        transcript = self.fetch(video_url_or_id)
        formatter = TextFormatter()
        return formatter.format_transcript(transcript)

    def download_mp3(self, video_url: str) -> str:
        """Download MP3 from YouTube and return the file path."""

        if video_url is None or video_url.strip() == "":
            return "O URL do vídeo não pode ser vazio."

        try:
            out_path = get_downloads_path()

            outtmpl = os.path.join(out_path, "%(title)s.%(ext)s")

            ydl_opts = {
                "format": "bestaudio/best",
                "outtmpl": outtmpl,
                "postprocessors": [
                    {
                        "key": "FFmpegExtractAudio",
                        "preferredcodec": "mp3",
                        "preferredquality": "192",
                    }
                ],
                # Indicar caminho absoluto do ffmpeg.exe
                "ffmpeg_location": r"C:\Program Files\ffmpeg\bin\ffmpeg.exe",
            }

            # Redirecionar a saída de texto para um ficheiro
            sys.stdout = open("yt_dlp_output.txt", "w", encoding="utf-8")
            sys.stderr = open("yt_dlp_error.txt", "w", encoding="utf-8")

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([video_url])
                # ydl.extract_info(video_url, download=True)

            # Voltar a usar o stdout normal (agora seguro para o MCP)
            sys.stdout = sys.__stdout__
            sys.stderr = sys.__stderr__

            return out_path

        except Exception as e:
            return f"Erro ao baixar o MP3: {str(e)}"
