# youtube-transcriber-whisper

Script en Python para **transcribir videos de YouTube** de dos formas:
1. Descargando el audio y procesándolo con **OpenAI Whisper**.
2. Obteniendo los **subtítulos automáticos** generados por YouTube (si están disponibles).

---

## 📂 Estructura del proyecto

```
.
├── transcribirYoutube.py         # Script principal
├── transcripcion_whisper.txt     # Resultado de Whisper
├── subtitulos_youtube.txt        # Subtítulos obtenidos de YouTube
```

---

## ⚙️ Requisitos

- Python 3.9+
- Dependencias principales:
  - yt-dlp
  - ffmpeg (para conversión de audio)
  - pydub
  - openai-whisper
  - youtube-transcript-api

Instalación:
```bash
pip install yt-dlp pydub openai-whisper youtube-transcript-api
sudo apt-get install ffmpeg   # En Linux
# En Windows: instalar ffmpeg y agregarlo al PATH
```

---

## 🚀 Uso

1. Edita la URL del video en `transcribirYoutube.py`:
   ```python
   youtube_url = "https://www.youtube.com/watch?v=VIDEO_ID"
   ```

2. Ejecuta el script:
   ```bash
   python transcribirYoutube.py
   ```

3. Se generarán:
   - `transcripcion_whisper.txt` → Texto transcrito con Whisper.
   - `subtitulos_youtube.txt` → Subtítulos automáticos de YouTube (si existen).

---

## 🛠️ Personalización

- Cambiar el modelo de Whisper:
  ```python
  whisper.load_model("base")  # tiny, base, small, medium, large
  ```
- Ajustar idioma para subtítulos automáticos:
  ```python
  get_youtube_subtitles(video_id, lang="es")
  ```

---

## ⚠️ Notas

- Los subtítulos automáticos dependen de si el video los tiene habilitados.
- Whisper permite transcribir incluso cuando no hay subtítulos en YouTube.
- El script limpia los archivos temporales (`audio.mp3`, `audio.wav`) al finalizar.

---

## 📜 Licencia

Uso personal y educativo. Ajusta la licencia según tus necesidades.

---

*Generado automáticamente el 2025-08-30*
