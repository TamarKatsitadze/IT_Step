print ("Task 1")

Cathet1 = int(input("რამდენია მართკუთხა სამკუთხედის ერთი კათეტის სიგრძე: (შეიყვანეთ მთელი დადებითი რიცხვი) "))
Cathet2 = int(input("რამდენია მართკუთხა სამკუთხედის მეორე კათეტის სიგრძე: (შეიყვანეთ მთელი დადებითი რიცხვი) "))

Hipothenuza = (Cathet1 **2 + Cathet2 **2) **0.5
Area = Cathet1*Cathet2/2

print ("ჰიპოთენუზა", Hipothenuza)
print ("ფართობი", Area)

print("end of Task 1")

print ("Task 2")
seconds = int(input("დაწერეთ წამების რაოდენობა "))
hours = seconds //3600
minutes = (seconds %3600) //60
secs = seconds %60
print("hours:", hours, ";", "minutes", minutes, ";", "seconds", secs )
print("End of Task 2")
input(" ")
