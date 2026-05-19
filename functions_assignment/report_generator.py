
def getGrade(grade):
    if grade >= 80:
        return "Grade:A"
    elif grade >=70:
        return"Grade:B"
    elif grade >= 60:
        return "Grade:C" 
    elif grade >=50:
        return "Grade:D"  
    else:
        return "Grade: E"   
def calculate_average(Backend,frontend,Design):
 return(Backend+frontend+Design)/3
   
 
def Report_generator(name,Backend,frontend,Design):
    average_value =calculate_average(Backend,frontend,Design)
    return{
        'name':name,
        'Backend':Backend,
        'Frontend':frontend,
        'design':Design,
        'average':average_value,
        'Grade':getGrade(average_value)
    }
name =input("Enter name: ")
Backend =int(input("Enter backend marks: "))
frontend =int(input("Enter Frontend marks: "))
Design =int(input("Enter design marks:"))
finalReport =Report_generator(name,Backend,frontend,Design)
print(finalReport)



