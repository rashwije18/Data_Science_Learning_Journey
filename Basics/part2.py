name = input("What is Your Name :")
age = input("How Old are You :")
isNewPatient = input("Is New Patient:(True/False) :")

if isNewPatient == True:
    print("We check in Patient named "+name+"He is "+age+" years old.and he is a new patient..")

else:
    print("We check in Patient named "+name+"He is "+age+" years old.and he is a old patient..")
