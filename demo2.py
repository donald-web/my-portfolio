import datetime
birth_year=int (input("inter your birth year"))
current_year=datetime.datetime.now().year
age=current_year-birth_year
print ("your age is",age) 
