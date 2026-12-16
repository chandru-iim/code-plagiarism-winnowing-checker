# Test 5: Prime number checker
def is_prime(number):
    if number < 2:
        return False

    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False

    return True

def main():
    value = int(input("Enter an integer: "))
    if is_prime(value):
        print(value, "is prime.")
    else:
        print(value, "is not prime.")

if __name__ == "__main__":
    main()
