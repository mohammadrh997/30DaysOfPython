# =============================================================
# Day 21: Classes and Objects - Solutions
# =============================================================


# -------------------------------------------------------------
# Exercises: Level 1
# -------------------------------------------------------------

class Statistics:
    def __init__(self, data):
        self.data = data

    def count(self):
        return len(self.data)

    def sum(self):
        total = 0
        for n in self.data:
            total += n
        return total

    def min(self):
        minimum = self.data[0]
        for n in self.data:
            if n < minimum:
                minimum = n
        return minimum

    def max(self):
        maximum = self.data[0]
        for n in self.data:
            if n > maximum:
                maximum = n
        return maximum

    def range(self):
        return self.max() - self.min()

    def mean(self):
        return round(self.sum() / self.count())

    def median(self):
        sorted_data = sorted(self.data)
        n = self.count()
        mid = n // 2
        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        return sorted_data[mid]

    def mode(self):
        freq = {}
        for n in self.data:
            freq[n] = freq.get(n, 0) + 1
        max_count = max(freq.values())
        mode_val = [k for k, v in freq.items() if v == max_count][0]
        return (mode_val, max_count)

    def std(self):
        m = self.mean()
        variance = sum((n - m) ** 2 for n in self.data) / self.count()
        return round(variance ** 0.5, 1)

    def var(self):
        m = self.mean()
        return round(sum((n - m) ** 2 for n in self.data) / self.count(), 1)

    def freq_dist(self):
        freq = {}
        for n in self.data:
            freq[n] = freq.get(n, 0) + 1
        return sorted([(round(count / self.count() * 100, 1), val) for val, count in freq.items()], reverse=True)

    def describe(self):
        print(f'Count: {self.count()}')
        print(f'Sum:  {self.sum()}')
        print(f'Min:  {self.min()}')
        print(f'Max:  {self.max()}')
        print(f'Range:  {self.range()}')
        print(f'Mean:  {self.mean()}')
        print(f'Median:  {self.median()}')
        print(f'Mode:  {self.mode()}')
        print(f'Variance:  {self.var()}')
        print(f'Standard Deviation:  {self.std()}')
        print(f'Frequency Distribution: {self.freq_dist()}')


ages = [31, 26, 34, 37, 27, 26, 32, 32, 26, 27, 27, 24, 32, 33, 27, 25, 26, 38, 37, 31, 34, 24, 33, 29, 26]
data = Statistics(ages)

print('Count:', data.count())
print('Sum: ', data.sum())
print('Min: ', data.min())
print('Max: ', data.max())
print('Range: ', data.range())
print('Mean: ', data.mean())
print('Median: ', data.median())
print('Mode: ', data.mode())
print('Standard Deviation: ', data.std())
print('Variance: ', data.var())
print('Frequency Distribution: ', data.freq_dist())
print()
data.describe()


# -------------------------------------------------------------
# Exercises: Level 2
# -------------------------------------------------------------

class PersonAccount:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.incomes = []
        self.expenses = []

    def add_income(self, amount, description):
        self.incomes.append({'amount': amount, 'description': description})

    def add_expense(self, amount, description):
        self.expenses.append({'amount': amount, 'description': description})

    def total_income(self):
        return sum(i['amount'] for i in self.incomes)

    def total_expense(self):
        return sum(e['amount'] for e in self.expenses)

    def account_balance(self):
        return self.total_income() - self.total_expense()

    def account_info(self):
        print(f'Name: {self.firstname} {self.lastname}')
        print(f'Total Income: {self.total_income()}')
        print(f'Total Expense: {self.total_expense()}')
        print(f'Account Balance: {self.account_balance()}')


p = PersonAccount('Mohammad', 'R')
p.add_income(1000, 'salary')
p.add_income(500, 'freelance')
p.add_expense(200, 'rent')
p.add_expense(100, 'food')
p.account_info()