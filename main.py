import os
from flask import Flask, render_template, request, send_file, after_this_request
from yt_dlp import YoutubeDL

app = Flask(__name__)

# Dossier temporaire pour les MP3
DOWNLOAD_FOLDER = 'downloads'
if not os.path.exists(DOWNLOAD_FOLDER):
    os.makedirs(DOWNLOAD_FOLDER)

@app.route('/')
def index():
    return '''
    <h1>YouTube to MP3 Converter</h1>
    <form action="/download" method="post">
        <input type="text" name="url" placeholder="Lien YouTube" style="width: 300px;">
        <button type="submit">Convertir</button>
    </form>
    '''

@app.route('/download', methods=['POST'])
def download():
    video_url = request.form.get('url')
    
    # Options pour Render (Linux)
    ydl_opts = {
        'format': 'bestaudio/best',
        'cookiefile': 'cookies.txt',  # Indispensable pour éviter l'erreur 500/Bot
        'ffmpeg_location': './ffmpeg_bin/ffmpeg', # Chemin défini par ton build.sh
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        # Sauvegarde temporaire avec un nom unique
        'outtmpl': os.path.join(DOWNLOAD_FOLDER, '%(title)s.%(ext)s'),
    }

    try:
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=True)
            # On récupère le nom exact du fichier créé
            file_path = ydl.prepare_filename(info).replace('.webm', '.mp3').replace('.m4a', '.mp3')

        @after_this_request
        def remove_file(response):
            try:
                os.remove(file_path)
            except Exception as error:
                app.logger.error(f"Erreur suppression fichier: {error}")
            return response

        return send_file(file_path, as_attachment=True)

    except Exception as e:
        return f"Erreur critique : {str(e)}", 500

if __name__ == "__main__":
    # Render utilise la variable d'environnement PORT
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
