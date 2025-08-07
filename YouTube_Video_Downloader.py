from pytube import YouTube
import os

print("📥 YouTube Video Downloader")

# Ask user for input
video_url = input("Enter the YouTube video URL: ")
destination = input("Enter the destination folder path (leave blank for current folder): ")

# Default to current folder if blank
destination = destination.strip() or os.getcwd()

try:
    # Create YouTube object
    yt = YouTube(video_url)
    print(f"Downloading: {yt.title}")

    # Download the highest resolution
    stream = yt.streams.get_highest_resolution()
    stream.download(output_path=destination)

    print("✅ Download complete!")
    print(f"Saved to: {destination}")

except Exception as e:
    print("❌ An error occurred:", e)
    print("Please check the URL and your internet connection.")
