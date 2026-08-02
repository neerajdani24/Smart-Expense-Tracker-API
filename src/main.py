from typing import Optional

from fastapi import FastAPI, HTTPException, Query, status

from src.models import Expense, ExpenseCreate, TotalResponse
from src.store import store

app = FastAPI(
    title="Smart Expense Tracker API",
    description="REST API to manage personal expenses",
    version="1.0.0",
)


@app.post(
    "/expenses",
    response_model=Expense,
    status_code=status.HTTP_201_CREATED,
    summary="Add an expense",
)
def create_expense(payload: ExpenseCreate) -> Expense:
    return store.create(payload)


@app.get(
    "/expenses",
    response_model=list[Expense],
    summary="View all expenses (optionally filter by category)",
)
def list_expenses(
    category: Optional[str] = Query(default=None, description="Filter by category"),
) -> list[Expense]:
    if category is not None:
        return store.list_by_category(category)
    return store.list_all()


@app.get(
    "/expenses/total",
    response_model=TotalResponse,
    summary="Calculate total expenses (overall or by category)",
)
def get_total(
    category: Optional[str] = Query(default=None, description="Filter total by category"),
) -> TotalResponse:
    return TotalResponse(total=store.total(category), category=category)


@app.delete(
    "/expenses/{expense_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete an expense",
)
def delete_expense(expense_id: str) -> None:
    deleted = store.delete(expense_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Expense with id '{expense_id}' not found",
        )
