"""Pure budgeting logic: validate amounts and calculate a monthly budget."""
from dataclasses import dataclass
from decimal import Decimal
import re

CATEGORIES = ("housing", "utilities", "groceries", "transportation",
              "entertainment", "debt", "savings", "miscellaneous")
ZERO = Decimal("0.00")
AMOUNT = re.compile(r"[0-9]{1,9}(?:\.[0-9]{1,2})?")

def parse_amount(value: object, label: str) -> Decimal:
    """Accept nonnegative dollars with at most two decimal places."""
    raw = str(value).strip()
    if not AMOUNT.fullmatch(raw):
        raise ValueError(f"{label}: enter a nonnegative amount with up to two decimal places (e.g. 125.50).")
    return Decimal(raw).quantize(Decimal("0.01"))

@dataclass(frozen=True)
class BudgetResult:
    income: Decimal
    expenses: tuple[Decimal, ...]

    @property
    def total_expenses(self) -> Decimal:
        return sum(self.expenses, ZERO)

    @property
    def remaining(self) -> Decimal:
        return self.income - self.total_expenses

    def selected_result(self, selection: str) -> tuple[str, Decimal]:
        if selection == "expenses":
            return "Total monthly expenses", self.total_expenses
        if selection == "remaining":
            return "Remaining monthly budget", self.remaining
        raise ValueError("Choose total expenses or remaining budget.")

def calculate_budget(income: object, expenses: dict[str, object]) -> BudgetResult:
    if set(expenses) != set(CATEGORIES):
        raise ValueError("Enter exactly one amount for each of the eight expense categories.")
    return BudgetResult(
        parse_amount(income, "Monthly income"),
        tuple(parse_amount(expenses[name], name.title()) for name in CATEGORIES),
    )

def money(value: Decimal) -> str:
    return f"-${abs(value):,.2f}" if value < ZERO else f"${value:,.2f}"
