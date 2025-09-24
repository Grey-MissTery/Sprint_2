class EmployeeSalary:
    hourly_payment = 400
    
    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email
    
    @classmethod
    def get_hours(cls, name, rest_days, email):
        hours = (7 - rest_days) * 8  
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def get_email(cls, name, hours, rest_days):
        email = f"{name}@email.com"  
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def set_hourly_payment(cls, new_hourly_payment):
        cls.hourly_payment = new_hourly_payment
    
    def salary(self):
        return self.hours * self.hourly_payment

# Примеры использования:
# 1. Обычное создание объекта
emp1 = EmployeeSalary("Harry", 25, 1, "Harry@email.com")
print(f"Зарплата {emp1.name}: {emp1.salary()}")  # 25 * 400 = 10000

# 2. Создание через get_hours
emp2 = EmployeeSalary.get_hours("Ron", 2, "Ron@email.com")
# rest_days=1 → hours = (7-2)*8 = 40 часов
print(f"Зарплата {emp2.name}: {emp2.salary()}")  # 40 * 400 = 16000

# 3. Создание через get_email
emp3 = EmployeeSalary.get_email("Sirius", 48, 3)
print(f"Email {emp3.name}: {emp3.email}")  # Sirius@email.com
print(f"Зарплата {emp3.name}: {emp3.salary()}")  # 48 * 400 = 19200

# 4. Изменение почасовой оплаты для всех сотрудников
EmployeeSalary.set_hourly_payment(550)
print(f"Новая зарплата {emp1.name}: {emp1.salary()}")  # 25 * 550 = 13750
print(f"Новая зарплата {emp2.name}: {emp2.salary()}")  # 40 * 550 = 22000
print(f"Новая зарплата {emp3.name}: {emp3.salary()}")  # 48 * 550 = 26400