class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.is_active = True
        self.balance = balance
        self._history =[]
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("Account is closed")
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        self.balance += amount
        self._history .append(f"Deposit:{amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        self._history .append(f"Withdraw:{amount}")
    @property
    def history(self):
           return self._history.copy()

    def __len__(self):
           return len(self._history)

    def __getitem__(self, index):
           return self._history[index]
    def __str__(self):
        return f"Account [{self.owner}] | Balance: {self.balance} Toman"
    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"
    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance
    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance
    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        new_owner = self.owner + " & " + other.owner
        return BankAccount(new_owner, self.balance + other.balance)
    def __iadd__(self, amount):
        self.deposit(amount)
        return self
    def close_account(self):
        self.is_active = False
    def __float__(self):
        return float(self.balance)
    def __bool__(self):
        return self.is_active
account = BankAccount("Ali", 5000)
print("Initial balance:", account.balance)
account.deposit(2000)
print("After deposit:", account.balance)
account.withdraw(1000)
print("After withdrawal:", account.balance)
print("Transaction history:", account.history)
print("Transaction count:", len(account))
print("First transaction:", account[0])
print("String:", str(account))
print("Representation:", repr(account))
print("Equality:", account == account)
print("Less than:", account < account)
print("Addition:", account + account)
account += 500
print("After iadd:", account.balance)
print("Account active:", bool(account))
print("Float balance:", float(account))

account.close_account()
print("Account active after closing:", bool(account))

try:
    account.deposit(1000)
except ValueError as error:
    print("Error:", error)

       