# This is a code that takes in user's age and store it in a integer variable age.

age = int (input("Please enter your age: "))
if age > 100:    #For age greater than 100, it will print "Sorry, you are dead.
    print("Sorry, you are dead.")
elif age >= 40:
    print("You're over the hill.")
elif age >= 65:
    print("Enjoy your retirement!")
elif age < 13:
    print("You qualify for the kiddies discount.")
elif age == 21:
    print("Congratulations on your 21st!")
else:
    print("Age is but a number")
