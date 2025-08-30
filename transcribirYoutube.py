import subprocess
import os
from pydub import AudioSegment
import whisper
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound

# Descargar audio usando yt-dlp
def download_audio_yt_dlp(youtube_url, output_path="audio.mp3"):
    print("⬇️ Descargando audio con yt-dlp...")
    cmd = [
        "yt-dlp",
        "-f", "bestaudio",
        "--extract-audio",
        "--audio-format", "mp3",
        "--output", output_path,
        youtube_url
    ]
    subprocess.run(cmd, check=True)
    return output_path

# Convertir a WAV para Whisper
def convert_to_wav(input_file, output_file="audio.wav"):
    print("🎧 Convirtiendo a WAV...")
    audio = AudioSegment.from_file(input_file)
    audio.export(output_file, format="wav")
    return output_file

# Transcribir con Whisper
def transcribe_audio_whisper(audio_path):
    print("🧠 Transcribiendo con Whisper...")
    model = whisper.load_model("base")  # Puedes usar: tiny, base, small, medium, large
    result = model.transcribe(audio_path)
    return result["text"]

# Obtener subtítulos automáticos de YouTube
def get_youtube_subtitles(video_id, lang="es"):
    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=[lang])
        full_text = " ".join([entry["text"] for entry in transcript])
        return full_text
    except TranscriptsDisabled:
        return "❌ El video tiene los subtítulos desactivados."
    except NoTranscriptFound:
        return "❌ No se encontraron subtítulos automáticos en el idioma solicitado."
    except Exception as e:
        return f"⚠️ Error al obtener subtítulos: {str(e)}"

# Guardar texto en archivo .txt
def save_text_to_file(text, filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)

# Ejecutar todo el proceso
if __name__ == "__main__":
    youtube_url = "https://www.youtube.com/watch?v=-cuiC9Oy9bU"  # Cambia aquí tu URL
    video_id = youtube_url.split("v=")[-1].split("&")[0]

    audio_file = "audio.mp3"
    wav_file = "audio.wav"

    try:
        # Paso 1: Descargar y convertir audio
        download_audio_yt_dlp(youtube_url, audio_file)
        convert_to_wav(audio_file, wav_file)

        # Paso 2: Transcripción
        whisper_text = transcribe_audio_whisper(wav_file)
        print("\n✅ Transcripción (Whisper):\n")
        print(whisper_text)
        save_text_to_file(whisper_text, "transcripcion_whisper.txt")

        # Paso 3: Subtítulos automáticos
        yt_subs = get_youtube_subtitles(video_id)
        print("\n✅ Subtítulos automáticos de YouTube:\n")
        print(yt_subs)
        save_text_to_file(yt_subs, "subtitulos_youtube.txt")

    finally:
        # Limpiar archivos temporales
        if os.path.exists(audio_file):
            os.remove(audio_file)
        if os.path.exists(wav_file):
            os.remove(wav_file)
