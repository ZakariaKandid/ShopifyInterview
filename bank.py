"""Simple single-account banking system."""
import math

INVALID = "Invalid amount"
NSF = "Insufficient funds"


def _valid(amt):
    """True if amt is a positive, finite number with at most 2 decimals."""
    if isinstance(amt, bool) or not isinstance(amt, (int, float)):
        return False
    return math.isfinite(amt) and amt > 0 and round(amt, 2) == amt


class Account:
    """Bank account starting at a zero balance."""

    def __init__(self):
        # shortcut: float + round(…, 2) drifts past ~1e13; switch to Decimal if balances grow that large
        self._bal = 0.0

    def balance(self):
        return self._bal

    def deposit(self, amt):
        if not _valid(amt):
            return INVALID
        self._bal = round(self._bal + amt, 2)
        return f"Deposit is successful. Balance: ${self._bal:.2f}"

    def withdraw(self, amt):
        if not _valid(amt):
            return INVALID
        if amt > self._bal:
            return NSF
        self._bal = round(self._bal - amt, 2)
        return f"Withdraw is successful. Balance: ${self._bal:.2f}"


def main():
    """Interactive menu for one account."""
    acct = Account()
    ops = {"1": acct.deposit, "2": acct.withdraw}
    while True:
        choice = input("\n1) Deposit  2) Withdraw  3) Balance  4) Quit\n> ").strip()
        if choice == "4":
            break
        if choice == "3":
            print(f"Balance: ${acct.balance():.2f}")
        elif choice in ops:
            try:
                amt = float(input("Amount: $"))
            except ValueError:
                print(INVALID)
                continue
            print(ops[choice](amt))
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
