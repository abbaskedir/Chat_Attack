#import random module
# take user input
# use random.int to select where to start the random module generator
# use a if statement to determine if too high or too low



import random

n  = random.randint(1,100)



while True:
    user_input = int(input(" guess the number : "))
    
    if user_input < n:
        print("too low try again")
        
    elif user_input > n:
        print("too high try again")
        
    else:
        print("you got it correct")
        break
        

