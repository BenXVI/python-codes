import random

print(random.randint(10,20))
      
list1= ['A', 'u', 'g', 'u', 's', 't', 'i', 'n', 'e']

#get random item from list1
random_choice = (random.choice(list1))
print(random_choice)


#shuffle list1
shuffled_list = random.shuffle(list1)

#print the shuffled list
print(shuffled_list)

#print random element
print(random.random())
