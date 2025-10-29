#dictionary of student
studentmarks={"Tanishka":92,"Sourabh":85,"Komal":70,"Abhishek":80,"Arun":75 }
name=input("Enter the student's name: ")
if  name in studentmarks:
    print(f"{name}'s marks are :{studentmarks[name]}")
else:
    print("Sorry! that student not exist in the dictionary.")
