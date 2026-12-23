import unittest
from decimal import Decimal
from budget import CATEGORIES, calculate_budget, parse_amount, money

def amounts(*values):
    return dict(zip(CATEGORIES, values or (0,) * 8))

class BudgetTests(unittest.TestCase):
    def test_income_retained(self):
        self.assertEqual(calculate_budget("4000", amounts()).income, Decimal("4000.00"))
    def test_all_categories(self):
        result = calculate_budget(4000, amounts(1200, 250, 400, 300, 150, 200, 300, 100))
        self.assertEqual(result.expenses, tuple(map(Decimal, (1200, 250, 400, 300, 150, 200, 300, 100))))
    def test_zero_every_category(self):
        for category in CATEGORIES:
            with self.subTest(category=category):
                data = dict.fromkeys(CATEGORIES, 1)
                data[category] = 0
                self.assertEqual(calculate_budget(100, data).total_expenses, Decimal("7.00"))
    def test_total(self):
        self.assertEqual(calculate_budget(4000, amounts(1200, 250, 400, 300, 150, 200, 300, 100)).total_expenses, Decimal("2900"))
    def test_remaining(self):
        self.assertEqual(calculate_budget(4000, amounts(1200, 250, 400, 300, 150, 200, 300, 100)).remaining, Decimal("1100"))
    def test_result_choice_and_labels(self):
        result = calculate_budget(500, amounts(100, 50, 25, 0, 0, 0, 0, 0))
        self.assertEqual(result.selected_result("expenses"), ("Total monthly expenses", Decimal("175")))
        self.assertEqual(result.selected_result("remaining"), ("Remaining monthly budget", Decimal("325")))
        with self.assertRaises(ValueError):
            result.selected_result("unknown")
    def test_reject_invalid_income(self):
        for value in ("", "-500", "abc", "NaN", "Infinity", "1e3", "1.001", "1000000000"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                calculate_budget(value, amounts())
    def test_reject_invalid_expenses(self):
        for category in CATEGORIES:
            for value in ("-1", "hello", "", "NaN"):
                with self.subTest(category=category, value=value), self.assertRaises(ValueError):
                    data = amounts()
                    data[category] = value
                    calculate_budget(500, data)
    def test_negative_remaining(self):
        result = calculate_budget(2000, amounts(1000, 400, 300, 200, 200, 100, 200, 100))
        self.assertEqual(result.total_expenses, Decimal("2500"))
        self.assertEqual(result.remaining, Decimal("-500"))
        self.assertEqual(money(result.remaining), "-$500.00")
    def test_savings_once(self):
        data = amounts(400, 0, 0, 0, 0, 0, 0, 0)
        no_savings = calculate_budget(1000, data)
        data["savings"] = 100
        with_savings = calculate_budget(1000, data)
        self.assertEqual(with_savings.total_expenses - no_savings.total_expenses, Decimal("100"))
        self.assertEqual(no_savings.remaining - with_savings.remaining, Decimal("100"))
    def test_zero_expenses(self):
        self.assertEqual(calculate_budget(500, amounts()).remaining, Decimal("500"))
    def test_exact_balance(self):
        self.assertEqual(calculate_budget(500, amounts(200,100,50,50,25,25,25,25)).remaining, Decimal("0"))
    def test_decimal_precision(self):
        self.assertEqual(calculate_budget("0.30", amounts("0.10", "0.20", 0,0,0,0,0,0)).remaining, Decimal("0.00"))
        self.assertEqual(parse_amount(" 12.5 ", "Income"), Decimal("12.50"))
    def test_category_shape(self):
        with self.assertRaises(ValueError):
            calculate_budget(100, {"housing": 10})
        with self.assertRaises(ValueError):
            calculate_budget(100, {**amounts(), "extra": 10})

if __name__ == "__main__":
    unittest.main()
