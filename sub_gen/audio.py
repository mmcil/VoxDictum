"""
audio.py — Audio Extraction Module
========================================
Extracts a 16kHz mono WAV audio file from a video using ffmpeg.
This is the input format expected by the Whisper model.
"""

import ffmpeg


def extract_audio(video_path: str, audio_path: str) -> None:
    """
    Extracts audio from a video file and saves it in WAV format.

    Args:
        video_path: Path to the source video file.
        audio_path: Path to the output audio file (.wav).

    Raises:
        RuntimeError: Raised if ffmpeg fails while extracting audio.
    """
    print(f"🎬 Extracting audio: {video_path}")

    try:
        (
            ffmpeg
            .input(video_path)
            .output(
                audio_path,
                ac=1,            # Mono channel
                ar=16000,        # 16kHz sample rate (Whisper standard)
                format="wav",
            )
            .overwrite_output()
            .run(quiet=True)
        )
    except ffmpeg.Error as exc:
        message = [
            "ffmpeg error! Possible causes:",
            "1. ffmpeg is not installed -> brew install ffmpeg",
            "2. Video file is corrupted or unsupported",
            f"3. File not found -> {video_path}",
        ]
        stderr = exc.stderr.decode("utf-8", errors="ignore").strip() if exc.stderr else ""
        if stderr:
            message.append(f"ffmpeg stderr: {stderr}")
        raise RuntimeError("\n".join(message)) from exc

    print(f"✅ Audio extracted: {audio_path}")
