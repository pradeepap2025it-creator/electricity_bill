import datetime

class BillCalculator:
    def __init__(self, units, due_date, payment_date=None):
        self.units = units
        self.due_date = due_date
        self.payment_date = payment_date

    def calculate_amount(self):
        if self.units <= 100:
            return self.units * 5
        elif self.units <= 200:
            return (100 * 5) + (self.units - 100) * 7
        else:
            return (100 * 5) + (100 * 7) + (self.units - 200) * 10

    def calculate_fine(self):
        if self.payment_date and self.payment_date > self.due_date:
            days_late = (self.payment_date - self.due_date).days
            return days_late * 2
        return 0

    def generate_bill(self, customer):
        amount = self.calculate_amount()
        fine = self.calculate_fine()
        total = amount + fine

        return {
            "customer": str(customer),
            "units": self.units,
            "amount": amount,
            "fine": fine,
            "total": total,
            "due_date": self.due_date.strftime('%d-%m-%Y'),
            "payment_date": self.payment_date.strftime('%d-%m-%Y') if self.payment_date else "Not Paid"
        }