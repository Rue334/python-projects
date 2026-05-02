import random

while True:
 #ask user if they want to roll the dice
 print("-----hello-----")
 print("would you like to roll the dice?")
 choice =input("please enter your choice:").lower()
 # if user chose yes
 #ask the user how many they want to roll
 if choice == "yes":
  count=int(input("how many times would you like to roll?"))

  #roll dice
  for i in range(1,count+1):

   print(f"roll {i}")
   die1= random.randint(1,6)
   die2= random.randint(1,6)
   print(f"({die1}),({die2})")
 #if user chose no
 #print thank you message
 elif choice == "no":
  print("------thank you for playing------")
  break

 #else invalid input
 else:
  print("please enter a valid input")