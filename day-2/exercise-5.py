def is_prime(number):
    count = 0
    for i in range(1, number+1):
        if number % i == 0:
            count += 1
    
    if count == 2:
        print(f"{number} is prime.")
    else:
        print(f"{number} is not a prime.")
    
    return

while 1:
    is_prime(int(input("Enter number : ")))
