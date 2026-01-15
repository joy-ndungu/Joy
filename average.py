def calculate_average_and_grade(mark1,mark2,mark3):
    average=(mark1+mark2+mark3)
    if average>=90:
        grade="A"
    elif average>=80:
        grade="B"
    elif average>=70:
        grade="C"
    elif average>=60:
        grade="D"
    else:
        grade="F"
    return average,grade
#capture user input
mark1=float(input("Enter marks for subject1: "))
mark2=float(input("Enter marks for subject2:"))
mark3=float(input("Enter marks for subject3:")) 
#call the function
average,grade=calculate_average_and_grade(mark1,mark2,mark3)
#different method of outputting
print("Average Marks:",average)
print("Grade:",grade)                   