# This is funtion Get the day from user by enter the number 1 to 7 
def GetDayList():
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Seturday", "Sunday"]

day = GetDayList()

number = int(input("Enter nember of day: "))

if 1 <= number <= 7:
    print("Today is:", day[number - 1],"😊✅")
else:
    print("...................................")
    print("Plese enter only numbers 1 to 7😞❌")
    print("```````````````````````````````````")