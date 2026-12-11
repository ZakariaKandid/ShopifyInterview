# ShopifyInterview

#Banking System
#Summary
#Create a simple application that simulates a basic banking system.
#The system should allow users to perform the following actions with a single account:
#Check the current balance, deposit money into the account, and withdraw money from the account.

#Requirements
#Implement an Account class with an initial balance of zero.
#Provide methods to deposit money, withdraw money, and check the current balance.
#Make sure the application can handle floating-point numbers for deposits.
# (e.g. When the balance is $3.10 and the user deposits $3.20, the new balance should be $6.30 not $6.300000000000001).
#Ensure that withdrawals cannot exceed the available balance.
#Testing Requirements
#Write comprehensive tests for your implementation
#Include edge cases and error conditions
#Achieve at least 90% code coverage


class Account:
    """A single bank account that tracks a holder's name and current balance.

    All monetary operations round to 2 decimal places so the balance stays
    a clean float (e.g. $6.30 rather than $6.300000000000001).
    """

    def __init__(self, name):
        # Each account starts at zero — the requirements say the initial
        # balance must always be zero, so we do not accept a starting balance.
        self.name = name
        self.balance = 0.0

    def deposit(self, amount):
        """Add `amount` to the balance.

        Returns True on success, False if the amount is not strictly positive.
        Negative or zero deposits are silently rejected (no exception raised)
        so the CLI can decide how to surface the error.
        """
        if amount <= 0:
            # Reject non-positive deposits — we never want to silently shrink
            # the balance via a "deposit" of a negative number.
            return False
        # Round after the addition to avoid binary-float drift like
        # 3.10 + 3.20 == 6.300000000000001.
        self.balance = round(self.balance + amount, 2)
        return True

    def withdraw(self, amount):
        """Subtract `amount` from the balance if funds allow.

        Returns True on success, False if the amount is non-positive OR
        would overdraw the account.
        """
        if amount <= 0:
            # Symmetric with deposit: no negative/zero withdrawals.
            return False
        if self.balance - amount < 0:
            # Overdraft protection — the spec requires that withdrawals
            # cannot exceed the available balance.
            return False
        # Round here too so float drift never accumulates in either direction.
        self.balance = round(self.balance - amount, 2)
        return True

    def check_balance(self):
        """Return the current balance as a float."""
        return self.balance


class Bank:
    """A registry of accounts keyed by an auto-generated integer ID.

    Owns the {id: Account} dictionary and provides the only safe way to
    move money between accounts (`transfer`).
    """

    def __init__(self):
        # Internal dict mapping account ID -> Account. Underscore-prefixed
        # to discourage callers from poking at it directly; use the methods.
        self._accounts = {}
        # IDs are auto-assigned, starting at 1 and incrementing. This keeps
        # them unique without forcing the caller to invent identifiers.
        self._next_id = 1

    def create_account(self, name):
        """Create a new account for `name` and return its assigned ID."""
        account_id = self._next_id
        self._accounts[account_id] = Account(name)
        self._next_id += 1
        return account_id

    def get_account(self, account_id):
        """Return the Account for `account_id`, or None if no such account."""
        return self._accounts.get(account_id)

    def list_accounts(self):
        """Return a list of (account_id, Account) pairs sorted by ID.

        Sorted output makes the CLI listing deterministic and the tests easy.
        """
... (1 line left)
