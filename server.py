# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "mcp[cli]>=1.12.3",
#     "pydantic>=2.11.7",
#     "python-dotenv>=1.1.1",
#     "requests>=2.32.4",
#     "youtube-transcript-api>=1.2.2",
#     "yt-dlp>=2025.10.22"
# ]
# ///


from mcp.server.fastmcp import FastMCP
from src.service import YouTubeTranscriptService

mcp = FastMCP(
    name="YouTube",
    stateless_http=False,
)

_service = YouTubeTranscriptService()


@mcp.tool()
def get_transcript(
    video_url_or_id: str,
) -> str:
    """Get transcript as plain text."""
    try:
        return _service.get_transcript_text(video_url_or_id)
    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool()
def download_mp3_from_youtube(
    video_url: str,
) -> str:
    """Download MP3 from YouTube and return the file path."""
    try:
        file_path = _service.download_mp3(video_url)
        return file_path
    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool()
def soma_dois_inteiros(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
