from pathlib import Path
from flask import Flask, send_file, send_from_directory, abort

BASE_DIR = Path(__file__).resolve().parent
APK_FILENAME = 'HomeService.apk'

app = Flask(__name__, static_folder='public', static_url_path='')

@app.route('/')
def home():
    return send_file(BASE_DIR / 'index.html')

@app.route('/download-apk')
def download_apk():
    apk_path = BASE_DIR / APK_FILENAME
    if not apk_path.is_file():
        abort(404, description=f'{APK_FILENAME} root folder mein nahi mili.')
    return send_from_directory(
        BASE_DIR,
        APK_FILENAME,
        as_attachment=True,
        download_name=APK_FILENAME,
        mimetype='application/vnd.android.package-archive'
    )

if __name__ == '__main__':
    app.run(debug=True)
