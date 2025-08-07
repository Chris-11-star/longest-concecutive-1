def max_consecutive_ones(n):
    count = 0
    while n:
        n &= n << 1
        count += 1
    return count

if __name__ == "__main__":
    try:
        num = int(input("Enter a number: "))
        if num < 0:
            raise ValueError("Please enter a non-negative number.")
        result = max_consecutive_ones(num)
        print(f"Longest consecutive 1s in binary of {num}: {result}")
    except ValueError as e:
        print(f"Invalid input: {e}")
