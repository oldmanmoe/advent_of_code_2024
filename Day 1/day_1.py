file_path = "resources/input.txt"

try: 
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
except FileNotFoundError:
    print("File Not Found!")
except Exception as e:
    print(f"An error has occured: {e}")
   
list_1 = []
list_2 = []
for line in lines:
    numbers = line.split()
    list_1.append(int(numbers[0]))
    list_2.append(int(numbers[1]))


def sum_lists_distance(list_a, list_b):
    list_of_distances = []
    
    ordered_a = sorted(list_a)
    ordered_b = sorted(list_b)
    
    for i in range(len(ordered_a)):
        if ordered_a[i] > ordered_b[i]:
            distance = ordered_a[i] - ordered_b[i]
            list_of_distances.append(distance)
        elif ordered_a[i] < ordered_b[i]:
            distance = ordered_b[i] - ordered_a[i]
            list_of_distances.append(distance)
        else:
            list_of_distances.append(0)

    result = 0
    for number in list_of_distances:
        result += number
    print(f"RESULT OF SUM: {result}")



def num_similarity_score(list_a, list_b):
    
    similarity_list = []

    for num_a in list_a:
        count = 0
        for num_b in list_b:
            if num_a == num_b:
                count += 1
        similarity_result = num_a * count
        similarity_list.append(similarity_result)
        
    similarity_result = 0
    for number in similarity_list:
        similarity_result += number
    
    print(f"SIMILARITY RESULT:{similarity_result} ")
    
        
sum_lists_distance(list_1, list_2)  
num_similarity_score(list_1, list_2)
