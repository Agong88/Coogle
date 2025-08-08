# Coogle API + Docker 版本

原專案：https://github.com/heyaustin/Coogle.git

Flask + ONNX 的 0–9 語音分類範例；前端可錄音，上傳後端推論。已內建 Docker 與 docker-compose。

- 首頁：GET `/` → http://localhost:5000
- 推論：POST `/predict`（`Content-Type: application/octet-stream`，1 秒、16 kHz、單聲道、float32 PCM ≈ 64KB）
- 回傳：前兩名類別與信心值；若模型缺失，回覆 `Model not available - demo mode`。

---

## 快速開始（Docker）

- docker-compose（推薦，Windows PowerShell）：
  ```powershell
  docker compose build; docker compose up
  ```
  打開：http://localhost:5000

- 純 Docker：
  ```powershell
  docker build -t coogle .
  docker run --rm -p 5000:5000 coogle
  ```

說明：
- 連接埠：`5000:5000`
- compose 會掛載目錄 `.:/app`，`app.py` 已開 `debug=True` 可自動重載。

## 本機執行（非 Docker）

需求：Python 3.11

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
瀏覽：http://localhost:5000

## API 要點

- 路徑：POST `/predict`
- Header：`Content-Type: application/octet-stream`
- 內容：float32 PCM，長度 16000（不足補零，過長截斷）
- 回應（示意）：`{"predictions": [{"class":"3","confidence":"62.31%"}, ...]}`

## 注意事項

- 需自行提供根目錄 `model.onnx`（0–9 數字分類）。
- 瀏覽器需允許麥克風權限。

## 主要檔案

- `app.py`（Flask 服務與推論）
- `web/`（前端頁面與資源）
- `model.onnx`（推論模型）
- `Dockerfile`、`docker-compose.yml`、`requirements.txt`

> 僅供學習示範，頁面為惡搞風格，無與原品牌之任何關聯。
