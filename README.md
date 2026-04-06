# 🏋️ ACEest Fitness & Gym — DevOps Project

A Flask-based REST API for gym management, deployed with a full CI/CD pipeline.

## 🚀 Local Setup
```bash
git clone https://github.com/YOUR_USERNAME/aceest-gym.git
cd aceest-gym
pip install -r requirements.txt
python app.py
```

Visit: http://localhost:5000

## 🧪 Run Tests Manually
```bash
pytest test_app.py -v
```

## 🐳 Docker
```bash
docker build -t aceest-gym .
docker run -p 5000:5000 aceest-gym
```

## ⚙️ GitHub Actions

Triggered on every push/PR to `main`. Pipeline stages:
1. **Lint** — checks Python syntax with flake8
2. **Docker Build** — builds the container image
3. **Test** — runs pytest inside the container

## 🔧 Jenkins Integration

Jenkins pulls from GitHub and executes a clean build using the Dockerfile,
serving as a secondary quality gate before deployment.