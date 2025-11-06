from server import download_mp3_from_youtube

mp3_download_path = download_mp3_from_youtube(
    "https://www.youtube.com/watch?v=rrqFdwg58BY"
)
print(mp3_download_path)
