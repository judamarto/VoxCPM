import yt_dlp
from pydub import AudioSegment
import os

def download_and_convert_to_wav(youtube_url, start_time, end_time, output_filename="output.wav"):
    """
    Downloads the audio from a YouTube URL and converts it to WAV format.
    Supports downloading a specific time range.

    Args:
        youtube_url (str): The URL of the YouTube video.
        start_time (float): Start time in seconds.
        end_time (float): End time in seconds.
        output_filename (str): The desired name for the output WAV file.
    """
    try:
        # Download audio using yt-dlp
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',  # Download as MP3 first for easier conversion
                'preferredquality': '192',
            }],
            'outtmpl': 'temp_audio.%(ext)s', # Temporary file name
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(youtube_url, download=True)

        # The postprocessor creates temp_audio.mp3
        audio_file_path = 'temp_audio.mp3'

        # Convert to WAV using pydub
        audio = AudioSegment.from_file(audio_file_path)
        
        # Slice the audio if start and end times are provided
        start_ms = int(start_time * 1000)
        end_ms = int(end_time * 1000)
        if start_ms > 0 or end_ms < len(audio):
            audio = audio[start_ms:end_ms]
        
        audio.export(output_filename, format="wav")

        # Clean up temporary file
        try:
            os.remove(audio_file_path)
        except OSError:
            pass

        print(f"Successfully downloaded audio from {youtube_url} ({start_time}s to {end_time}s) and converted to {output_filename}")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    video_url = input("Enter the YouTube video URL: ")
    
    def parse_time(time_str):
        try:
            parts = time_str.strip().split(":")
            if len(parts) != 2:
                raise ValueError("Invalid format. Use mm:ss")
            minutes = int(parts[0])
            seconds = int(parts[1])
            return minutes * 60 + seconds
        except ValueError as e:
            print(f"Invalid time format: {e}. Using 0 seconds.")
            return 0.0
    
    start_input = input("Enter start time (mm:ss): ")
    start_time = parse_time(start_input)
    
    end_input = input("Enter end time (mm:ss): ")
    end_time = parse_time(end_input)
    
    download_and_convert_to_wav(video_url, start_time, end_time, "my_youtube_audio.wav")