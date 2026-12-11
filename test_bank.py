import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from bank import INVALID, NSF, Account, main


class TestAccount(unittest.TestCase):
    def setUp(self):
        self.acct = Account()

    def test_starts_at_zero(self):
        self.assertEqual(self.acct.balance(), 0)

    def test_deposit(self):
        self.assertEqual(self.acct.deposit(10), "Deposit is successful. Balance: $10.00")
        self.assertEqual(self.acct.balance(), 10)

    def test_withdraw(self):
        self.acct.deposit(10)
        self.assertEqual(self.acct.withdraw(4.5), "Withdraw is successful. Balance: $5.50")
        self.assertEqual(self.acct.balance(), 5.5)

    def test_float_precision_readme_case(self):
        self.acct.deposit(3.10)
        self.assertEqual(self.acct.deposit(3.20), "Deposit is successful. Balance: $6.30")
        self.assertEqual(self.acct.balance(), 6.30)

    def test_many_small_deposits(self):
        for _ in range(100):
            self.acct.deposit(0.10)
        self.assertEqual(self.acct.balance(), 10.00)

    def test_withdraw_exact_balance(self):
        self.acct.deposit(6.30)
        self.acct.withdraw(6.30)
        self.assertEqual(self.acct.balance(), 0)

    def test_overdraft_rejected(self):
        self.acct.deposit(5)
        self.assertEqual(self.acct.withdraw(5.01), NSF)
        self.assertEqual(self.acct.balance(), 5)

    def test_withdraw_from_empty(self):
        self.assertEqual(self.acct.withdraw(1), NSF)

    def test_invalid_amounts(self):
        self.acct.deposit(10)
        bad = [0, -5, -0.01, float("nan"), float("inf"), float("-inf"),
               "5", None, True, False, 3.105, [5]]
        for amt in bad:
            with self.subTest(amt=amt):
                self.assertEqual(self.acct.deposit(amt), INVALID)
                self.assertEqual(self.acct.withdraw(amt), INVALID)
                self.assertEqual(self.acct.balance(), 10)


class TestCli(unittest.TestCase):
    def run_cli(self, inputs):
        out = io.StringIO()
        with patch("builtins.input", side_effect=inputs), redirect_stdout(out):
            main()
        return out.getvalue()

    def test_deposit_withdraw_balance(self):
        out = self.run_cli(["1", "3.10", "1", "3.20", "2", "1", "3", "4"])
        self.assertIn("Deposit is successful. Balance: $6.30", out)
        self.assertIn("Withdraw is successful. Balance: $5.30", out)
        self.assertIn("Balance: $5.30", out)

    def test_non_numeric_amount(self):
        self.assertIn(INVALID, self.run_cli(["1", "abc", "4"]))

    def test_overdraft(self):
        self.assertIn(NSF, self.run_cli(["2", "1", "4"]))

    def test_bad_menu_choice(self):
        self.assertIn("Invalid choice", self.run_cli(["9", "4"]))


if __name__ == "__main__":
    unittest.main()
