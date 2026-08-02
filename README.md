# Smart Expense Tracker API

REST API for managing personal expenses. Built with **FastAPI**, in-memory storage, and a **pytest** suite.

## Features

- Add an expense (`id`, `title`, `amount`, `category`, `date`)
- View all expenses
- Filter expenses by category
- Calculate total expenses (overall and by category)
- Delete an expense
- **Bonus:** OpenAPI / Swagger docs at `/docs`

## Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Start the server

```bash
python -m uvicorn src.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`. Interactive Swagger UI: `http://127.0.0.1:8000/docs`.

## Run tests

```bash
python -m pytest
```

## API endpoints

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/expenses` | Create an expense |
| `GET` | `/expenses` | List all expenses; optional `?category=` filter |
| `GET` | `/expenses/total` | Total amount; optional `?category=` |
| `DELETE` | `/expenses/{id}` | Delete an expense by id |

### Example: create an expense

```bash
curl -X POST http://127.0.0.1:8000/expenses ^
  -H "Content-Type: application/json" ^
  -d "{\"title\":\"Lunch\",\"amount\":12.5,\"category\":\"food\",\"date\":\"2026-08-01\"}"
```

### Example response

```json
{
  "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "title": "Lunch",
  "amount": 12.5,
  "category": "food",
  "date": "2026-08-01"
}
```

## Project structure

```
.
  README.md
  AI_NOTES.md
  requirements.txt
  pytest.ini
  src/
    main.py
    models.py
    store.py
  tests/
    test_expenses.py
```

## Notes

- Data is stored **in memory** and resets when the server restarts.
- Invalid payloads return `422`. Deleting a missing expense returns `404`.
