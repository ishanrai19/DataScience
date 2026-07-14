# Logger
from datetime import datetime


def logger(level: str, *args, **kwargs):
    timestamp = datetime.now().strftime("%H:%M:%S")
    message = " ".join(map(str, args))
    metadata = " ".join(f"{key} = {value}" for key, value in kwargs.items())
    print(f"[{timestamp}] [{level.upper()}] {message}")
    if metadata:
        print(" ", metadata)


# logger("info", "Server started")
# logger("warning", "low disk space", disk = "C:", free = "2GB")


### operator overloading
class Vector2D:
    def __init__(self, x: float, y: float) -> "Vector2D":
        self.x = x
        self.y = y

    def __add__(self, other: "Vector2D") -> "Vector2D":
        return Vector2D(self.x + other.x, self.y + other.y)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2D):
            return False
        return self.x == other.x and self.y == other.y

    def __repr__(self) -> str:
        return f"Vector2D({self.x}, {self.y})"


v1 = Vector2D(3, 5)
v2 = Vector2D(1, 9)

# print(v1 == v2)
# print(v1 + v2)
# print(v1 == Vector2D(3, 4))


class InsufficientFundError(Exception):
    pass


class BankAccount:
    def __init__(self, username: str, account_no: str, balance: float):
        self.username = username
        self.__account_no = account_no
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Can only deposit +ve amount")

        self.__balance = self.__balance + amount
        print(
            f"Deposit successful, current balance = {self.__balance} for account {self.__account_no}"
        )

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Can only deposit +ve amount")

        if self.__balance < amount:
            raise InsufficientFundError("Insufficient Balance")
        else:
            self.__balance = self.__balance - amount
            print(
                f"{amount} deducted from account {self.__account_no}, remaining balance = {self.__balance}"
            )

    def get_balance(self) -> float:
        return self.__balance

    def __repr__(self) -> str:
        return f"Bank Account username: {self.username}, balance = {self.__balance}"


acc = BankAccount("Ishan", "123456", 5000)

acc.deposit(1000)
print(acc.get_balance())

try:
    acc.withdraw(7000)
except InsufficientFundError as e:
    print(e)

acc.withdraw(2000)
print(acc.get_balance())
