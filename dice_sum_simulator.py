import random

def user_input():
      while True:
            try:
              ask = int(input("Enter the sum:- "))
              if not 2 <= ask <= 12:
                     print('Please choose from (2,12)')
                     continue
              return ask
            except ValueError:
                   print("Invalid Input")
      

def is_sum(ask):

       dice_1 = random.randint(1,6)
       dice_2 = random.randint(1,6)
            
       total = dice_1 + dice_2

       if total == ask:
              return True     
       else:
              return False

def menu():

       while True:
              try:
                     choice = int(input("1.Run\n2.Exit\n"))
                     if not 0 < choice < 3:
                            print("Please choose: 1 or 2")
                            continue
                     return choice
              except ValueError:
                     print("Invalid Input")   

def trial():

       while True:
              try:
                  ask = int(input("How many times should the simulation be run  - "))
                  if ask <= 0:
                        print("Please enter positive value")
                        continue

                  return ask
              except ValueError:
                     print("Invalid Input")
                  
def display(simulation_count,hit,trials,exact_probability,estimated_probability,standard_error,lower_bound,upper_bound):
       print(f"Simulation Count:- {simulation_count}")
       print(f"Number of hits:- {hit}")
       print(f"Number of trials:- {trials}")
       print(f"Exact Probability:- {exact_probability:.2%}")
       print(f"Estimated Probability:- {estimated_probability:.2%}")
       print(f"Difference:- {(estimated_probability-exact_probability)*100:+.2f} percentage points")
       print(f"standard error:- (+/-){standard_error*100:.2f}")
       print(f"95% Confidence Interval ({lower_bound:.2%},{upper_bound:.2%})")


def monte_carlo_simulation():
      simulation_count =0
      while True:

             choice = menu()
             
             if choice ==2:
                  print("Exit")
                  return

             trials = trial()
             ask = user_input()
             favourable_outcomes = 6 - abs(7 - ask)
             exact_probability = favourable_outcomes / 36  
             if choice ==1:
                  counter = 0
                  hit = 0
                  simulation_count +=1
                    
                  while counter < trials:
                  
                        if is_sum(ask):
                              hit +=1 

                        counter +=1
                               
                  estimated_probability = (hit/trials)
                  standard_error = (((estimated_probability*(1-estimated_probability))/trials)**0.5)
                  margin_of_error = 2*standard_error
                  lower_bound = estimated_probability-margin_of_error
                  upper_bound = estimated_probability +margin_of_error
                  display(simulation_count,hit,trials,exact_probability,estimated_probability,standard_error,lower_bound,upper_bound)
                  
monte_carlo_simulation()


