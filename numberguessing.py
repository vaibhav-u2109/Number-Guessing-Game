import random
while True:
 computer_num = random.randint(1, 20)
 print("welcome to number guessing game")
 print("you have 5 attempts")
 maxattempts=5
 while maxattempts>0:
  useript=int(input("enter your number"))
  maxattempts-=1
  if useript<computer_num:
        print("your number is low")
  elif useript>computer_num:
        print("your number is high")
  else:
        print(f"cogratlations you guessed right computer number is{computer_num} ")
        break
  print(f"you have {maxattempts} attempts left")
  if maxattempts==0:
      print("sorry you lost the game computer number was",computer_num)

 print("do you want to play again ,type yes or no")
 playagain=input("type here")
 if playagain!="yes":
  print("thanks for playing")
  break
 
     
     
    
      
      