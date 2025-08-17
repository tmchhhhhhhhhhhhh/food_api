# 🍔 food_api

**CRUD API with JWT authentication built on FastAPI.**

A simple, production-minded REST API for managing food items (or similar resources) with user authentication powered by JWT. Designed for local development, containerized deployment and CI-friendly workflows.

---

## 📌 Key features

- ✅ FastAPI-based REST endpoints (CRUD)  
- 🔐 JWT authentication (login / protected routes)  
- 🗄️ Database migrations with Alembic  
- 🐳 Docker & Docker Compose support for easy deployment  
- 🧪 Tests included (pytest)  

---

## 🧩 Tech stack

- Python + FastAPI  
- SQLAlchemy (ORM) + Alembic (migrations)  
- JWT for auth (e.g. `pyjwt` / `fastapi-jwt-auth`)  
- Docker / Docker Compose for containerized runs  
- pytest for tests

---

### 🔹 Local setup

```bash
git clone https://github.com/tmchhhhhhhhhhhhh/food_api.git
cd food_api
python -m venv .venv
source .venv/bin/activate   # macOS / Linux
.venv\Scripts\activate      # Windows
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```
You can also run this app on Docker!

### ✉️ Contact
Feel free to open issues or PRs. Happy coding! 🚀
