from collections import defaultdict

def read_file():
    path = []
    with open("./input.txt") as file:
        for line in file:
            path += list(line.strip())
    return path

def convert_to_distance(path):
    converter = {
        "o" : 1,
        "y" : 2,
        "g" : 3,
        "b" : 4,
        "v" : 5,
        "r" : 0
    }
    total_sum = 0
    for current, next in zip(["r"] + path, path):
        diff = (converter[next] - converter[current]) % 6 

        if diff == 0:
            total_sum += 6
        else:
            total_sum += diff

    return total_sum

path = read_file()
result = convert_to_distance(path)
print(result)

# part 2 need to maximize the distance 
def add(letter1, letter2):
    converter = {
        "o" : 1,
        "y" : 2,
        "g" : 3,
        "b" : 4,
        "v" : 5,
        "r" : 0
    }
    total_sum = 0
    diff = (converter[letter2] - converter[letter1]) % 6 
    if diff == 0:
        total_sum += 6
    else:
        total_sum += diff
    return total_sum

    
def maximize_ditance(path):
    converter = {
        "o" : 1,
        "y" : 2,
        "g" : 3,
        "b" : 4,
        "v" : 5,
        "r" : 0
    }
    counter = defaultdict(int)
    for letter in path:
        counter[letter] +=1
    
    current_letter = "r"
    path_selected = "r"
    sum_total = 0
    for i in range(len(path)):
        # checking which next is still availabble 
        max_distance = 0
        max_letter = ""
        for possible_next in counter:
            diff = add(current_letter, possible_next)
            if diff > max_distance:
                max_distance = diff
                max_letter = possible_next
        counter[max_letter] -= 1
        if counter[max_letter] == 0:
            counter.pop(max_letter)
        
        sum_total += max_distance
        path_selected += max_letter
        current_letter = max_letter
    return sum_total, path_selected

maximum_distance, path_selected = maximize_ditance(path)
print(maximum_distance, "distance for", path_selected)
