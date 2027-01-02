def is_prime(n: int) -> bool:
    """Return True is n is a prime."""
    if n < 2:
        return False

    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False

    return True

def main():
    primes = [n for n in range(50) if is_prime(n)]
    print(primes)

if __name__ == "__main__":
    main()
