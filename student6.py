# Test 6: Factorial calculator using a loop
def factorial(number):
    result = 1
    for multiplier in range(1, number + 1):
        result *= multiplier
    return result

def main():
    value = int(input("Enter a non-negative integer: "))
    if value < 0:
        print("Factorial is not defined for negative integers.")
    else:
        print("Factorial:", factorial(value))

if __name__ == "__main__":
    main()
