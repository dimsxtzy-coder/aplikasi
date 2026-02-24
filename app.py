from flask import Flask, render_template, request, send_file
import yt_dlp
import os

app = Flask(__name__)
# Folder sementara untuk menyimpan video sebelum dikirim ke user
DOWNLOAD_FOLDER = 'temp_downloads'

if not os.path.exists(DOWNLOAD_FOLDER):
    os.makedirs(DOWNLOAD_FOLDER)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download_video():
    video_url = request.form.get('url')
    
    # Konfigurasi yt-dlp
    ydl_opts = {
        'format': 'best',
    # Tambahkan 'restrictfilenames': True agar nama file aman dari karakter aneh
        'restrictfilenames': True, 
        'outtmpl': f'{DOWNLOAD_FOLDER}/%(title)s.%(ext)s',
        'noplaylist': True,
    }


    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Ambil informasi file untuk mendapatkan nama file asli
            info = ydl.extract_info(video_url, download=True)
            file_path = ydl.prepare_filename(info)
        
        # Mengirim file ke browser agar otomatis terdownload ke laptop
        return send_file(file_path, as_attachment=True)
        
    except Exception as e:
        return f"Terjadi kesalahan: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True)
