from flask import Flask, request, send_file, render_template_string
import yt_dlp
import os
import uuid

app = Flask(__name__)

# Dossier temporaire pour les MP3
DOWNLOAD_FOLDER = 'downloads'
if not os.path.exists(DOWNLOAD_FOLDER):
    os.makedirs(DOWNLOAD_FOLDER)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head><title>YT to MP3</title></head>
<body>
    <h1>YouTube to MP3 Converter</h1>
    <form method="POST" action="/download">
        <input type="text" name="url" placeholder="URL YouTube" style="width:300px;">
        <button type="submit">Convertir</button>
    </form>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/download', methods=['POST'])
def download():
    url = request.form.get('url')
    unique_id = str(uuid.uuid4())
    filename = f"{unique_id}.mp3"
    path = os.path.join(DOWNLOAD_FOLDER, filename)

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(DOWNLOAD_FOLDER, unique_id),
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    
    return send_file(path, as_attachment=True, download_name="musique.mp3")

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))
