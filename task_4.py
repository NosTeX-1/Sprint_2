
class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name: str, hours: int,
                  rest_days: int, email: str):
        if hours is None:
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours, rest_days, email: str):
        if email is None:
            email = f'{name}@email.com'
        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, hourly_payment):
        cls.hourly_payment = hourly_payment

    def salary(self):
        return self.hours * EmployeeSalary.hourly_payment








# emp = EmployeeSalary(name="Влад", hours=None, rest_days=2, email=None)
# emp_with_hours = EmployeeSalary.get_hours(emp.name, emp.hours, emp.rest_days, emp.email)
# emp_complete = EmployeeSalary.get_email(emp_with_hours.name,
#                                            emp_with_hours.hours,
#                                            emp_with_hours.rest_days,
#                                            emp_with_hours.email)
# print(f"{emp_complete.name} заработал: {emp_complete.salary()} p")
# EmployeeSalary.set_hourly_payment(700)
# print(f"Новая ставка: {EmployeeSalary.hourly_payment} p/час")
# print(f"{emp_complete.name} заработал по новой ставке: {emp_complete.salary()} p")