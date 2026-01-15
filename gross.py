def calculate_gross_salary(basic_salary,allowance):
    gross_salary=basic_salary+allowance
    return gross_salary
basic=float(input("Enter basic salary:"))
allowance=float(input("Enter allowance"))
gross=calculate_gross_salary(basic,allowance)
print("Gross Salary:KES",gross)