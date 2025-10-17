# laboratory work №2: using while and for loops in python
# task 1: process 1d integer array
# version: 1.0
# developer: mihail ilicev
# date: 16.10.2025
# the program processes a 1d array of integers
# input or random generation
# finds min max average
# sorts manually using selection sort
# counts and multiplies elements with odd digit sum

import random

def digit_sum(n):
    # convert to absolute integer value
    n = abs(int(n))
    s = 0
    # sum all digits by repeatedly taking last digit
    while n > 0:
        s += n % 10
        n //= 10
    return s

def has_odd_digit_sum(x):
    # check if digit sum is odd
    return digit_sum(x) % 2 == 1

def manual_min(arr):
    # find minimum value manually
    m = arr[0]
    for i in range(1, len(arr)):
        if arr[i] < m:
            m = arr[i]
    return m

def manual_max(arr):
    # find maximum value manually
    m = arr[0]
    for i in range(1, len(arr)):
        if arr[i] > m:
            m = arr[i]
    return m

def manual_average(arr):
    # calculate average without built-in sum
    k = 0
    for x in arr:
        k += x
    return k / len(arr)

def selection_sort(arr):
    # sort array in ascending order using selection sort
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        # swap current element with smallest found
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

def main():
    while True:
        print("\n--- 1d array processing (task 1) ---")
        # input method selection loop
        while True:
            mode = input("enter '1' for manual input, '2' for random generation: ").strip()
            if mode not in ('1', '2'):
                print("please enter 1 or 2")
                continue

            if mode == '1':
                # manual array input
                try:
                    data = input("enter integers separated by spaces: ").strip()
                    arr = [int(x) for x in data.split()]
                    if not arr:
                        print("array is empty try again")
                        continue
                    break
                except ValueError:
                    print("invalid input use only integers")
                    continue
            else:  # mode == '2'
                # random array generation
                try:
                    size = int(input("array size (positive integer): "))
                    if size <= 0:
                        print("size must be positive")
                        continue
                    lo = int(input("lower bound: "))
                    hi = int(input("upper bound (>= lower): "))
                    if hi < lo:
                        print("upper bound must be >= lower bound")
                        continue
                    arr = [random.randint(lo, hi) for _ in range(size)]
                    break
                except ValueError:
                    print("invalid number format")
                    continue

        print(f"original array: {arr}")

        # compute and display basic statistics
        arr_min = manual_min(arr)
        arr_max = manual_max(arr)
        arr_avg = manual_average(arr)
        print(f"min: {arr_min}, max: {arr_max}, average: {arr_avg:.2f}")

        # count and multiply elements with odd digit sum
        count = 0
        product = 1
        found = False
        for x in arr:
            if has_odd_digit_sum(x):
                count += 1
                product *= x
                found = True

        if found:
            print(f"elements with odd digit sum: {count}")
            print(f"their product: {product}")
        else:
            print("no elements with odd digit sum found")
            print("product: 0 (by convention)")

        # sort and display result
        sorted_arr = arr[:]
        selection_sort(sorted_arr)
        print(f"sorted array: {sorted_arr}")

        # ask user whether to repeat
        while True:
            again = input("\nrepeat task 1? (y/n): ").strip().lower()
            if again in ('y', 'yes'):
                break
            elif again in ('n', 'no'):
                print("exiting task 1")
                return
            else:
                print("please enter 'y' or 'n'")

if __name__ == "__main__":
    main()