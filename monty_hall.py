import random


num_tries = 10000

correct_array = []

for i in range(num_tries):
    random_no = random.randint(0, 1000000000)
    correct_array.append(random_no % 3)


success_counter = 0
for i in range(num_tries):
    random_pick = random.randint(0, 1000000000) % 3
    if random_pick == correct_array[i]:
        success_counter += 1

print("Success rate: for case 1: ", (success_counter / num_tries) * 100, "%")


success_counter2 = 0

def get_wrong_answers(correct_answer):
    wrong_answers = []
    for i in range(3):
        if correct_answer != i:
            wrong_answers.append(i)
    return wrong_answers
    

for i in range(num_tries):
    random_pick = random.randint(0, 1000000000) % 3
    #get other wrong answers 
    wrong_answers = get_wrong_answers(correct_array[i])

    #if randompick is right answer pick the wrong answer
    if random_pick not in wrong_answers:
        random_pick = wrong_answers[0]
    else:
        random_pick = correct_array[i]
    
    if random_pick == correct_array[i]:
        success_counter2 += 1

print("Success rate for case 2: ", (success_counter2/num_tries) * 100, "%")



