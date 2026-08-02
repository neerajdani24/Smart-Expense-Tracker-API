# AI Notes

How AI tooling (Cursor / Composer) was used while building this Smart Expense Tracker API.

## 1. AI-generated vs written by me

| Area | Who did what |
|------|----------------|
| Assignment breakdown & plan | AI drafted the FastAPI stack choice, endpoint table, and file layout; I accepted those defaults for a ~4-hour submission. |
| `src/models.py` | AI-generated Pydantic models; I kept validators for non-empty strings, `amount > 0`, and ISO `YYYY-MM-DD` dates. |
| `src/store.py` | AI-generated in-memory store (`dict` keyed by UUID); I kept the `clear()` helper specifically for test isolation. |
| `src/main.py` | AI-generated FastAPI routes; I verified `/expenses/total` is declared **before** any `/{id}` style route so FastAPI does not treat `"total"` as an id. |
| `tests/test_expenses.py` | AI-generated suite covering create, list, filter, totals, delete, and validation; I aligned fixtures with `store.clear()` so tests do not leak state. |
| `README.md` / `requirements.txt` / `pytest.ini` | AI-drafted; I checked that the install / run / test commands match what reviewers will execute. |
| `AI_NOTES.md` | Written with AI assistance, then edited so the notes describe **this** project’s decisions rather than generic boilerplate. |

## 2. What I validated, tested, or changed in AI output

- **Validation rules:** Confirmed empty/whitespace titles and categories fail, negative amounts fail, and bad dates (e.g. `01-08-2026`) return `422`.
- **Category filter:** Made filtering **case-insensitive** (`food` vs `Food`) so filter behavior matches how people type categories.
- **Totals:** Checked overall total and category total against hand-calculated sums in tests.
- **Delete semantics:** `204` on success, `404` with a clear `detail` message when the id is missing; confirmed the expense no longer appears in `GET /expenses`.
- **Test isolation:** Added / kept `store.clear()` in a pytest fixture so one test’s data cannot affect another (easy to miss with a module-level in-memory store).
- **Import path:** Added `pytest.ini` with `pythonpath = .` so `from src.main import app` works when running `pytest` from the repo root.
- **Bonus scope:** Kept OpenAPI/Swagger via FastAPI’s built-in `/docs` instead of adding a second bonus feature.

## 3. AI suggestions I did not use (and why)

- **Database (SQLite / PostgreSQL):** Rejected — assignment allows in-memory or JSON; a DB adds setup and marks risk without required benefit.
- **JSON file persistence:** Considered, then skipped for the first version so tests stay simple and the server has no file I/O edge cases.
- **Authentication / JWT:** Rejected — out of scope for a personal-expense assignment with automated grading of CRUD/filter/total behavior.
- **Docker:** Optional bonus, but I already used OpenAPI/Swagger as the single bonus; Docker would add another moving part for reviewers.
- **Search or monthly summary endpoints:** Also optional bonuses; skipped to keep the surface area small and the test suite focused.
- **PATCH/update expense:** Not in the required API list; omitted to avoid scope creep.
