def calculate_net_salary(gross_salary):
    paye=gross_salary
    nhif=1500
    nssf=1000
    net_salary=gross_salary-(paye+nhif+nssf)
    return net_salary
gross_salary=float(input("Enter gross salary:"))
net=calculate_net_salary(gross_salary)
print("Net Salary:KES" , net)