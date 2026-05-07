from flask import Flask, flash, redirect, request, render_template, make_response, url_for, jsonify
import json
import sys 
import io
import os
import base64
import pickle
import warnings
import numpy as np
from PIL import Image

# Suppress warnings from model loading
warnings.filterwarnings('ignore')

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB

# ── Load model ────────────────────────────────────────────────────────────────
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")

try:
    with open(MODEL_PATH, "rb") as f:
        _model_data = pickle.load(f)
    pipeline  = _model_data['pipeline']
    CLASSES   = _model_data['classes']          # ["chihuahua", "muffin"]
    IMG_SIZE  = _model_data['img_size']         # (128, 128)
    print(f"[✓] Model loaded — classes: {CLASSES}, input size: {IMG_SIZE}")
except Exception as e:
    print(f"[!] Error loading model: {e}")
    pipeline = None

# ── Feature extraction functions ──────────────────────────────────────────────

def hog_features(img_arr: np.ndarray) -> np.ndarray:
    img = Image.fromarray((img_arr * 255).astype(np.uint8)).convert("L")
    arr = np.array(img, dtype=np.float32)
    gx = np.gradient(arr, axis=1)
    gy = np.gradient(arr, axis=0)
    mag = np.sqrt(gx**2 + gy**2)
    ang = np.arctan2(gy, gx) * 180 / np.pi % 180
    cell = 16
    feats = []
    for r in range(0, arr.shape[0], cell):
        for c in range(0, arr.shape[1], cell):
            m = mag[r:r+cell, c:c+cell]
            a = ang[r:r+cell, c:c+cell]
            hist, _ = np.histogram(a, bins=9, range=(0, 180), weights=m)
            feats.extend(hist)
    return np.array(feats)

def color_histogram(img_arr: np.ndarray, bins: int = 32) -> np.ndarray:
    feats = []
    for ch in range(3):
        hist, _ = np.histogram(img_arr[:, :, ch], bins=bins, range=(0, 1))
        feats.extend(hist / (hist.sum() + 1e-8))
    return np.array(feats)

def extract_features(img_arr: np.ndarray) -> np.ndarray:
    return np.concatenate([hog_features(img_arr), color_histogram(img_arr)])

def preprocess(pil_image: Image.Image) -> np.ndarray:
    img = pil_image.convert("RGB").resize(IMG_SIZE)
    return np.array(img, dtype=np.float32) / 255.0

def predict(pil_image: Image.Image):
    if pipeline is None:
        return "Error", 0, {}
    arr   = preprocess(pil_image)
    feats = extract_features(arr).reshape(1, -1)
    proba = pipeline.predict_proba(feats)[0]
    idx   = int(np.argmax(proba))
    label = CLASSES[idx].capitalize()
    conf  = round(float(proba[idx]) * 100, 1)
    return label, conf, {c.capitalize(): round(float(p) * 100, 1)
                         for c, p in zip(CLASSES, proba)}

# ── Existing Routes ───────────────────────────────────────────────────────────

@app.route("/") 
def helloworld():
    return "Hello, World!"

@app.route("/name") 
def name():
    return "Worawich Yimsabai ID672110159"

@app.route("/showhtmlresponse") 
def showhtmlresponse():
    return """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Resume - Worawich Yimsabai</title>
    <style>
        :root {
            --primary-color: #2c3e50;
            --secondary-color: #34495e;
            --accent-color: #3498db;
            --text-color: #333;
            --bg-color: #f9f9f9;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: var(--text-color);
            background-color: var(--bg-color);
            margin: 0;
            padding: 0;
        }

        .container {
            max-width: 900px;
            margin: 40px auto;
            background: #fff;
            padding: 50px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            border-radius: 8px;
        }

        header {
            border-bottom: 2px solid var(--primary-color);
            padding-bottom: 20px;
            margin-bottom: 30px;
        }

        h1 {
            color: var(--primary-color);
            margin: 0;
            font-size: 2.5em;
        }

        .subtitle {
            color: var(--accent-color);
            font-size: 1.2em;
            font-weight: 600;
            margin-top: 5px;
        }

        h2 {
            color: var(--secondary-color);
            border-bottom: 1px solid #eee;
            padding-bottom: 5px;
            margin-top: 30px;
        }

        .section-item {
            margin-bottom: 20px;
        }

        .item-header {
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            margin-bottom: 5px;
        }

        .item-title {
            font-weight: bold;
            font-size: 1.1em;
            color: var(--primary-color);
        }

        .item-date {
            color: #666;
            font-size: 0.9em;
        }

        .item-subtitle {
            font-style: italic;
            color: #555;
            margin-bottom: 10px;
        }

        ul {
            margin-top: 5px;
            padding-left: 20px;
        }

        li {
            margin-bottom: 5px;
        }

        .skills-container {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }

        .skill-tag {
            background: #eee;
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 0.9em;
            color: var(--primary-color);
            font-weight: 500;
        }

        /* Print formatting */
        @media print {
            body { background: #fff; }
            .container { 
                box-shadow: none; 
                margin: 0; 
                padding: 20px;
                width: 100%;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Header Section -->
        <header>
            <h1>Worawich Yimsabai</h1>
            <div class="subtitle">Backend Developer</div>
        </header>

        <!-- Technical Skills Section -->
        <section>
            <h2>Technical Skills</h2>
            <div class="skills-container">
                <span class="skill-tag">Kotlin</span>
                <span class="skill-tag">Java</span>
                <span class="skill-tag">Spring Boot</span>
                <span class="skill-tag">PostgreSQL</span>
                <span class="skill-tag">Redis</span>
                <span class="skill-tag">Docker</span>
                <span class="skill-tag">Nginx</span>
                <span class="skill-tag">CI/CD</span>
            </div>
        </section>

        <!-- Experience Section -->
        <section>
            <h2>Experience</h2>
            
            <div class="section-item">
                <div class="item-header">
                    <span class="item-title">Backend Developer</span>
                    <span class="item-date">April 2026 - Present</span>
                </div>
                <div class="item-subtitle">Bluebik Group</div>
                <ul>
                    <li>Transitioned from internship to full-time developer role, driving the implementation of core API services.</li>
                    <li>Developed and maintained backend architectures using Kotlin and Spring Boot.</li>
                    <li>Managed database integrations and resolved CI/CD pipeline bottlenecks to ensure smooth deployments.</li>
                </ul>
            </div>
        </section>

        <!-- Projects Section -->
        <section>
            <h2>Key Projects</h2>

            <div class="section-item">
                <div class="item-header">
                    <span class="item-title">iCAS-CMU HUB</span>
                </div>
                <div class="item-subtitle">Student Club Management System API</div>
                <ul>
                    <li>Designed and implemented the backend architecture and database schemas for a comprehensive club management system at Chiang Mai University.</li>
                    <li>Integrated university-specific authentication (CMU OAuth) for secure user access.</li>
                </ul>
            </div>

            <div class="section-item">
                <div class="item-header">
                    <span class="item-title">Server Infrastructure Management</span>
                </div>
                <div class="item-subtitle">Independent Projects (Bangjabin & RunicRealms)</div>
                <ul>
                    <li>Deployed and managed Windows Server 2022 VMs, utilizing Docker for containerized application environments.</li>
                    <li>Configured Nginx for reverse proxying and optimal port management.</li>
                    <li>Handled complex plugin configurations, permission management, and custom resource packs for large-scale gaming servers.</li>
                </ul>
            </div>
        </section>

        <!-- Education Section -->
        <section>
            <h2>Education</h2>
            <div class="section-item">
                <div class="item-header">
                    <span class="item-title">Chiang Mai University</span>
                </div>
                <div class="item-subtitle">Undergraduate Student (ID: 672110159)</div>
            </div>
        </section>
    </div>
</body>
</html>"""

@app.route('/receive_get',methods=['GET']) 
def web_service_API_GET():
    msg = request.args.get('msg')
    name = request.args.get('name')
    print(f'the input message from GET is {msg} from {name}.')
    return f'{msg} from {name} received!'

@app.route('/request_POST',methods=['POST']) 
def web_service_API_POST():
    payload = request.data.decode("utf-8")
    inmessage = json.loads(payload) # ทำ json
    print(inmessage)
    json_data = json.dumps({'y': 'POST received!'}) # ส่งกลับไปว่าได้รับเเล้ววว
    return json_data

# ── Chihuahua Muffin Routes ──────────────────────────────────────────────────

@app.route("/chihuahua")
def chihuahua_index():
    return render_template("chihuahua.html")

@app.route("/predict", methods=["POST"])
def predict_route():
    if "image" not in request.files:
        return jsonify({"error": "No image file in request"}), 400

    file = request.files["image"]
    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    try:
        raw   = file.read()
        image = Image.open(io.BytesIO(raw))

        # Thumbnail for preview
        thumb = image.copy()
        thumb.thumbnail((420, 420))
        buf = io.BytesIO()
        thumb.convert("RGB").save(buf, format="JPEG", quality=85)
        thumb_b64 = base64.b64encode(buf.getvalue()).decode()

        label, confidence, all_proba = predict(image)

        return jsonify({
            "class":      label,
            "confidence": confidence,
            "all_proba":  all_proba,
            "thumbnail":  thumb_b64,
        })

    except Exception as exc:
        import traceback
        return jsonify({"error": str(exc), "trace": traceback.format_exc()}), 500


if __name__ == "__main__":   # run code 
    app.run(host='0.0.0.0', debug=True, port=5067)
