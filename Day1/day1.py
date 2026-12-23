from collections import defaultdict
from functools import reduce

def read_file():
    numbers = []
    with open("./input.txt") as file:
        for line in file:
            numbers.append(int(line.strip()))
    return numbers

def return_top_values(numbers, reverse=True):
    counter = defaultdict(int)

    for number in numbers:
        counter[number] +=1

    sorted_counter = sorted(counter.items(), key=lambda x: x[1], reverse=reverse)
    TOP = 3
    top_values= map(lambda x: x[0], sorted_counter[:TOP])
    result = reduce(lambda result, content: result * content, top_values, 1)
    return result

numbers = read_file()
result_descent = return_top_values(numbers)
result_ascent = return_top_values(numbers, reverse=False)

print("Top 3 (descent order)", result_descent)
print("Top 3 (descent order)", result_ascent)
