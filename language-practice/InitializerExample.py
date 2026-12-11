class PRBudgetTracker:
    def __init__(self, ceiling_tokens):
        self.ceiling = ceiling_tokens
        self.used = 0
        print('initializer called')

    def charge(self, response):
        self.used += response.usage.input_tokens
        self.used += response.usage.output_tokens
        if self.used > self.ceiling:
            raise BudgetExceeded()

print('hello')
budget = PRBudgetTracker(ceiling_tokens=100_000)