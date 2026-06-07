# Math Formula OCR

识别图片中的数学公式，输出可编辑的 Unicode 文本。

## 快速开始

```bash
docker compose up -d
```

打开 http://localhost:3000

## 手动运行

### 后端
```bash
cd backend
pip install -r requirements.txt
python main.py
```

### 前端
```bash
cd frontend
npm install
npm run dev
```

## 技术栈

- 前端: Vue 3 + Vite + Tailwind CSS
- 后端: FastAPI + Pix2Text
- 部署: Docker Compose

## API

- `POST /api/recognize` — 上传图片，返回识别结果
- `GET /api/health` — 健康检查

## License

MIT
