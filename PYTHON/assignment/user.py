correct_username="praveen"
correct_password="praveen@123"

username=(input("enter your username"))
password=(input("enter your password"))

if username==correct_username and password==correct_password:
    print("✅ login succesfull !")
elif username!=correct_username and password==correct_password:
    print("❌ invalid username")
elif username==correct_username and password!=correct_password:
    print("❌ invalid password")
else :
    print("both the ❌username and ❌password in invalid")