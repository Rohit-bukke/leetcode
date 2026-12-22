
class ATM:

    def __init__(self):
        self.notes = [20, 50, 100, 200, 500]
        self.count = [0] * 5

    def deposit(self, banknotesCount: list[int]) -> None:

        for i in range(5):
            self.count[i] += banknotesCount[i]

    def withdraw(self, amount: int) -> list[int]:

        result = [0] * 5

        # Start from highest denomination
        for i in range(4, -1, -1):

            take = min(amount // self.notes[i], self.count[i])

            result[i] = take

            amount -= take * self.notes[i]

        # If amount is not completed, reject withdrawal
        if amount != 0:
            return [-1]

        # Update ATM balance only after successful withdrawal
        for i in range(5):
            self.count[i] -= result[i]

        return result
