import os
import subprocess
import whisper
from tqdm import tqdm

from faster_whisper import WhisperModel


VIDEO_PATH = r"D:/movies/LeVolcanBD1024.mkv"
AUDIO_PATH = r"D:/movies/audio/audio_LeVolcan.wav"

# Whisper model: tiny, base, small, medium, large-v3
MODEL_NAME = "small"

# Language: "fr" for French, or None for auto-detect
LANGUAGE = "fr"


def extract_audio(video_path: str, audio_path: str) -> None:
    """Extract audio from a video using ffmpeg."""
    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Video not found: {video_path}")

    command = [
        "ffmpeg",
        "-y",
        "-i", video_path,
        "-vn",              # No video
        "-acodec", "pcm_s16le",
        "-ar", "16000",
        "-ac", "1",
        audio_path
    ]

    subprocess.run(command, check=True)


def format_time(seconds: float) -> str:
    """Convert seconds to HH:MM:SS.mmm."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:06.3f}"


def transcribe(audio_path: str, output_path: str):
    MODEL_NAME = r"D:\py\data\tiny.pt"
    model = whisper.load_model(MODEL_NAME, device="cpu")
    # model = WhisperModel("tiny", device="cpu", compute_type="int8", download_root=r'D:\py\data')
    
    result = model.transcribe(
        audio_path,
        language=LANGUAGE,
        verbose=False
    )

    print("\nTranscript with segment timestamps:\n")

    with open(output_path, 'w', encoding='utf-8') as f:
        for segment in tqdm(result["segments"]):
            try:
                start = format_time(segment["start"])
                end = format_time(segment["end"])
                text = segment["text"].strip()

                _str = f"[{start} --> {end}] {text}\n"
                # print(f"[{start} --> {end}] {text}")
                f.write(_str)
            except Exception as e:
                print(f"Error [{start} --> {end}] {e}")
    return

def main():
    output_path = r'D:\movies\audio\LeVolcan.txt'
    # extract_audio(VIDEO_PATH, AUDIO_PATH)
    transcribe(audio_path=AUDIO_PATH, output_path=output_path)
    pass

    


if __name__ == "__main__":
    main()
