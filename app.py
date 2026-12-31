from pathlib import Path
from flask import Flask, send_file, send_from_directory, abort

BASE_DIR = Path(__file__).resolve().parent
APK_FILENAME = 'HomeService.apk'
QR_FILENAME = 'qr-code.png'
HANDOUT_FILENAME = 'handout.pdf'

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

@app.route('/qr-code.png')
def qr_code():
    qr_path = BASE_DIR / QR_FILENAME
    if not qr_path.is_file():
        abort(404, description=f'{QR_FILENAME} root folder mein nahi mili.')
    return send_from_directory(BASE_DIR, QR_FILENAME, mimetype='image/png')

@app.route('/download-handout')
def download_handout():
    handout_path = BASE_DIR / HANDOUT_FILENAME
    if not handout_path.is_file():
        abort(404, description=f'{HANDOUT_FILENAME} root folder mein nahi mili.')
    return send_from_directory(
        BASE_DIR,
        HANDOUT_FILENAME,
        as_attachment=True,
        download_name='HomeService-Handout.pdf',
        mimetype='application/pdf'
    )

if __name__ == '__main__':
    app.run(debug=True)
