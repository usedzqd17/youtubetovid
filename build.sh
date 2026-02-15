# Installer FFmpeg manuellement sur l'instance Render
apt-get update && apt-get install -y ffmpeg
pip install -r requirements.txt
curl -fsSL https://deno.land/install.sh | sh
export PATH="$HOME/.deno/bin:$PATH"
