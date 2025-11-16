#multiple conditions

age = 20 
country = "India"

if age >+ 18 and country == "India":
    print("Eligible to vote in India")
if age < 18 and  country != "India":
    print("Not eligible to vote")
if not age < 18:
    print("Adult")
    
#Ternery operator inline if: used for short desicion making 
age = 17 
message = "Adult" if age >= 18 else "Minior"
print(message)

salary = 250000.00
message = "Senior Engineer" if salary >= 100000 else "Fresher"
print(message)

#match case (like switch in other languages)
# Python 3.10+
# Useful for writing cleaner, multi-choice logic.
status = 404

match status:
    case 200:
        print("OK")
    case 404:
        print("Not Found")
    case 500:
        print("Server Error")
    case _:
        print("Unknown status")

# 1. Advanced Login System

# Multiple conditions + nested structure.
username = "shiv"
password = "Krishna@123"
entered_user = "shiv"
entered_pwd = "Krishna@123"

if entered_user == username:
    if entered_pwd == password:
        print("Login successful.")
    else:
        print("Incorrect password.")
else:
    print("Username not found.")

username = "Robert"
password = "robertwilliam@123"
entered_user = "Robert"
entered_pwd = "robertwillam@123"

if entered_user == username:
    if entered_pwd == password:
        print("login successful")
    else:
        print("invalid password")
else:
    print("user name not found")

#E-commerce Discount 

cart_value = 2000
coupon ="UNLIMIT098"
is_new_user = False

if cart_value >= 1000:
    if coupon  == "UNLIMIT098":
        discount = 50 
    else:
        discount = 30
elif is_new_user:
    discount = 40
else:
    discount = 0

print("Discount:", discount)

#complex finanncial decision - combining multiple logical operators
 
income = 80000
credit_score = 720
job_stability_years = 2

if income > 50000 and credit_score > 700:
    if job_stability_years >= 2:
        print("Loan approved.")
    else:
        print("Need more job stability")
elif income > 30000 or credit_score > 650:
    print("Partial approval , higher interest rate")
else:
    print("Loann rejected")


