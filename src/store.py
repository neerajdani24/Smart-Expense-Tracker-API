from __future__ import annotations

import uuid
from typing import Optional

from src.models import Expense, ExpenseCreate


class ExpenseStore:
    def __init__(self) -> None:
        self._expenses: dict[str, Expense] = {}

    def create(self, data: ExpenseCreate) -> Expense:
        expense = Expense(id=str(uuid.uuid4()), **data.model_dump())
        self._expenses[expense.id] = expense
        return expense

    def list_all(self) -> list[Expense]:
        return list(self._expenses.values())

    def list_by_category(self, category: str) -> list[Expense]:
        target = category.strip().lower()
        return [
            expense
            for expense in self._expenses.values()
            if expense.category.lower() == target
        ]

    def total(self, category: Optional[str] = None) -> float:
        expenses = (
            self.list_by_category(category)
            if category is not None
            else self.list_all()
        )
        return sum(expense.amount for expense in expenses)

    def delete(self, expense_id: str) -> bool:
        if expense_id not in self._expenses:
            return False
        del self._expenses[expense_id]
        return True

    def clear(self) -> None:
        self._expenses.clear()


store = ExpenseStore()
