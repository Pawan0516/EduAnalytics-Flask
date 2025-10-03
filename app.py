
from flask import Flask, render_template, request, redirect, url_for, send_from_directory, jsonify, flash
import os, csv
from werkzeug.utils import secure_filename

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE_DIR, "assets")
DATASETS = os.path.join(ASSETS, "datasets")
ALLOWED_EXTENSIONS = {'csv'}

app = Flask(__name__)
app.secret_key = 'dev-secret-key'  # change for production
app.config['UPLOAD_FOLDER'] = DATASETS
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB max

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.',1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/")
def index():
    # list available branches (csv filenames without extension)
    files = [f[:-4] for f in os.listdir(DATASETS) if f.lower().endswith('.csv')]
    return render_template("index.html", branches=files)

@app.route("/api/branches")
def api_branches():
    files = [f[:-4] for f in os.listdir(DATASETS) if f.lower().endswith('.csv')]
    return jsonify(files)

@app.route("/api/dataset/<branch>")
def api_dataset(branch):
    path = os.path.join(DATASETS, f"{branch}.csv")
    if not os.path.isfile(path):
        return jsonify({"error":"not found"}), 404
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        rows = list(reader)
    return jsonify(rows)

@app.route("/upload", methods=['POST'])
def upload():
    # form: branch (name), file (csv)
    branch = request.form.get('branch','').strip()
    file = request.files.get('file')
    if not branch:
        flash("Branch name is required", "error")
        return redirect(url_for('index'))
    if file and allowed_file(file.filename):
        filename = secure_filename(f"{branch}.csv")
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(save_path)
        flash(f"Uploaded dataset for {branch}", "success")
    else:
        flash("Please upload a valid CSV file", "error")
    return redirect(url_for('index'))

@app.route('/datasets/<path:filename>')
def datasets_static(filename):
    return send_from_directory(DATASETS, filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
