import numpy as np
import onnxruntime
from flask import Flask, jsonify, render_template, request

app = Flask(__name__, static_folder="web/static", template_folder="web")

# 類別名稱: 0-9
class_names = [str(i) for i in range(10)]

# 載入 ONNX 模型
try:
    session = onnxruntime.InferenceSession("model.onnx")
except Exception:
    session = None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        if session is None:
            return jsonify({"predicted_class": "Model not available - demo mode"}), 200
        audio_data = request.data
        frame = np.frombuffer(audio_data, dtype=np.float32)
        expected_length = 16000
        if len(frame) < expected_length:
            frame = np.pad(frame, (0, expected_length - len(frame)), mode='constant')
        elif len(frame) > expected_length:
            frame = frame[:expected_length]
        frame = frame.reshape(1, -1)
        inputs = {session.get_inputs()[0].name: frame.astype(np.float32)}
        # 執行推論並回傳原始 logits 供除錯
        result = session.run(None, inputs)
        logits = result[0]
        # 記錄接收到的音訊範圍及模型輸出
        print(f"[DEBUG] frame min={frame.min():.4f}, max={frame.max():.4f}, logits={logits}")
        # 計算 softmax 機率並取前兩名
        flat = logits.flatten()
        exp_logits = np.exp(flat - np.max(flat))
        probs = exp_logits / np.sum(exp_logits)
        top2 = np.argsort(probs)[-2:][::-1]
        predictions = []
        for idx in top2:
            predictions.append({
                "class": class_names[idx],
                "confidence": f"{probs[idx] * 100:.2f}%"
            })
        return jsonify({"predictions": predictions})
    except Exception:
        return jsonify({"error": "Failed to process audio"}), 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
