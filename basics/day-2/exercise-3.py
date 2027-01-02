run = True
count = 0
total = 0
average = 0

while 1:
    number = input("Enter number : ")
    if number.isdigit():
        number = int(number)
        count += 1
        total += number
        average = total/count
    elif number == "done":        
        print(f"count : {count}, total : {total}, average : {average}")
        break
    else:
       print("incorrect number... enter again") 

