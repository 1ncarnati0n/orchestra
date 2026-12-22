"""대출."""
LATE_FEE_PER_DAY = 100


class Loan:
    def __init__(self, reader_name, due_on):
        self.reader_name = reader_name
        self.due_on = due_on
        self.returned_on = None
        self.penalty = 0

    def give_back(self, today):
        """책을 돌려받는다. 늦은 날마다 돈이 붙는다."""
        self.returned_on = today
        self.penalty = max(0, (today - self.due_on).days) * LATE_FEE_PER_DAY
