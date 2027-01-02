
list = [11, 14,2,4,3,1,8,5,7,10,6,9]
largest = max(list) 
second_largest = min(list)

for x in list:
    if x > second_largest and x < largest:
        second_largest = x 

print(second_largest)


list_2 = [3,1,3,2,1]

clean_list = []

for x in list_2:
    if x not in clean_list:
        clean_list.append(x)

print(clean_list)


lst = [1,2,3,4,5]

k = 7

def rotate_left(lst, k):
    if not lst:
        return lst

    k %= len(lst)
    return lst[k:] + lst[:k]

rotate_list = rotate_left(lst, k)
print("rotate : ", rotate_list)


marks = [("Mohit", 82), ("Rohit", 91), ("Ruchi", 77)]
sorted_marks =  sorted(marks, key=lambda x: x[1], reverse=True)
print("marks_sorted : ", sorted_marks)

nums = [1,2,3,4,5]

min_max = (min(nums), max(nums))
print("min_max : ", min_max)
min, max = min_max

print("min : ", min, "max : ", max)



