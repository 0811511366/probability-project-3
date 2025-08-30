def white_balls(first, second):
    total_balls = 10
    white_balls = 3

    if first == 1:  
        prob_first = white_balls / total_balls 
        remaining_whites = white_balls - 1
        remaining_total = total_balls - 1
        prob_second = remaining_whites / remaining_total if second == 1 else 1 - (remaining_whites / remaining_total)
    else:  
        prob_first = (total_balls - white_balls) / total_balls 
        remaining_whites = white_balls
        remaining_total = total_balls - 1
        prob_second = remaining_whites / remaining_total if second == 1 else 1 - (remaining_whites / remaining_total)

    print(f"Probability of second being white given first choice: {prob_second}")
    prob_both = prob_first * prob_second
    return round(prob_both, 3)



print("Probability experiment with balls:")
print("Is the first ball white?\n1. Yes\n0. No")
first = int(input("Enter your choice: "))

print("Is the second ball white?\n1. Yes\n0. No")
second = int(input("Enter your choice: "))

print(f"\nThe probability of this event is: {white_balls(first, second)}")