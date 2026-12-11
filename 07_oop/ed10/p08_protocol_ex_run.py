# p08_protocol_ex_run.py

from typing import Protocol


class SalaryCalaulable(Protocol):
    def calculate_salay()->None:
        ...

class FullTimeEmployee:
    def __init__(self, salary:float, bonus:float)-> None:
        self.salary = salary
        self.bonus = bonus

    def calculate_salay(self)-> float:
        return self.salary + self.bonus

class ContractEmployee:
    def __init__(self, hours:float, hourly_rate:float)-> None:
        self.hours = hours
        self.hourly_rate = hourly_rate

    def calculate_salay(self)-> float:
        return self.hours * self.hourly_rate

def print_salary(employee:SalaryCalaulable)-> None:
    print(f"급여: {employee.calculate_salay():,.0f}원")

def main():
    # full_emp = FullTimeEmployee(3_000_000,500_000)
    # print_salary(full_emp)

    employees:list[SalaryCalaulable]= [
        FullTimeEmployee(3_000_000,500_000),
        ContractEmployee(160,15_000)
    ]

    for employee in employees:
        print_salary(employee)

if __name__ == "__main__":
    main()

