Simple Flask TODO REST API

Setup

1. Create virtual environment (Windows PowerShell):

```powershell
python -m venv .venv
. .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Run

```powershell
python run.py
```

API endpoints (prefix `/api`):

- `GET /api/todos` — list todos
- `POST /api/todos` — create todo JSON `{ "title": "..." }`
- `GET /api/todos/<id>` — get todo
- `PUT /api/todos/<id>` — update todo JSON `{ "title": "...", "done": true }`
- `DELETE /api/todos/<id>` — delete todo

Example (create):

```bash
curl -X POST -H "Content-Type: application/json" -d '{"title":"Buy milk"}' http://127.0.0.1:5000/api/todos
```
