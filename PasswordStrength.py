import string

password = input("Enter An Password: ")
score = 0 

with open('CommonPassword.txt','r') as f:
    common = f.read().splitlines()

if password in common:
    print("Password was found in a common list. Score 0/4")
    exit()

upper_case = any([1 if c in string.ascii_uppercase else 0 for c in password])
lower_case = any([1 if c in string.ascii_lowercase else 0 for c in password])
special = any([1 if c in string.punctuation else 0 for c in password])
digits = any([1 if c in string.digits else 0 for c in password])

characters = [upper_case,lower_case,special,digits]

length = len(password)

if length > 8:
    score+=1
if length > 12:
    score+=1

print(f"Password length is {str(length)}, adding {str(score)} points!")

if sum(characters) > 1:
    score += 1
if sum(characters) > 2:
    score += 1

print(f"Password is {str(sum(characters))}, adding {str(sum(characters)- 1)} points!")

if score < 2:
    print(f"The password is quite weak Score: {str(score)}/4")

if score == 3 :
    print(f"The password is quite okay Score: {str(score)}/4")

if score == 4:
    print(f"The password is quite strong Score: {str(score)}/4")




