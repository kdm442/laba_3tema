# laboratory work №2: using while and for loops in python
# task 2: process 2d array of real numbers
# version: 1.0
# developer: mihail ilicev
# date: 16.10.2025
# the program processes a 2d array (m x n) of real numbers
# input or random generation
# finds global min and max
# sorts each row manually
# counts and multiplies elements with odd digit sum (based on integer part)

import random

def digit_sum(n):
    # convert number to absolute integer and sum its digits
    n = abs(int(n))
    s = 0
    while n > 0:
        s += n % 10
        n //= 10
    return s

def has_odd_digit_sum(x):
    # return true if digit sum of x is odd
    return digit_sum(x) % 2 == 1

def manual_min_1d(arr):
    # find minimum value in 1d list without built-in min
    m = arr[0]
    for i in range(1, len(arr)):
        if arr[i] < m:
            m = arr[i]
    return m

def manual_max_1d(arr):
    # find maximum value in 1d list without built-in max
    m = arr[0]
    for i in range(1, len(arr)):
        if arr[i] > m:
            m = arr[i]
    return m

def flatten(matrix):
    # convert 2d matrix into 1d list
    flat = []
    for row in matrix:
        for x in row:
            flat.append(x)
    return flat

def selection_sort_1d(arr):
    # sort 1d list in ascending order using selection sort
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

def sort_matrix_rows(matrix):
    # sort each row of the matrix individually
    for row in matrix:
        selection_sort_1d(row)

def main():
    # main program loop
    while True:
        print("\n--- 2d array processing (task 2) ---")
        # choose input method
        while True:
            mode = input("enter '1' for manual input, '2' for random generation: ").strip()
            if mode not in ('1', '2'):
                print("please enter 1 or 2")
                continue

            if mode == '1':
                # manual matrix input
                try:
                    m = int(input("number of rows (positive integer): "))
                    n = int(input("number of columns (positive integer): "))
                    if m <= 0 or n <= 0:
                        print("rows and columns must be positive")
                        continue
                    matrix = []
                    print("enter each row as space-separated numbers (int or float)")
                    for i in range(m):
                        while True:
                            line = input(f"row {i+1}: ").strip()
                            if not line:
                                print("row cannot be empty")
                                continue
                            try:
                                row = [float(x) for x in line.split()]
                                if len(row) != n:
                                    print(f"expected {n} numbers, got {len(row)}")
                                    continue
                                matrix.append(row)
                                break
                            except ValueError:
                                print("invalid number format use digits and '.' for decimals")
                                continue
                    break
                except ValueError:
                    print("invalid input for dimensions")
                    continue
            else:  # random generation
                # generate random matrix
                try:
                    m = int(input("number of rows (positive integer): "))
                    n = int(input("number of columns (positive integer): "))
                    if m <= 0 or n <= 0:
                        print("rows and columns must be positive")
                        continue
                    lo = float(input("lower bound: "))
                    hi = float(input("upper bound (>= lower): "))
                    if hi < lo:
                        print("upper bound must be >= lower bound")
                        continue
                    matrix = []
                    for _ in range(m):
                        row = [round(random.uniform(lo, hi), 2) for _ in range(n)]
                        matrix.append(row)
                    break
                except ValueError:
                    print("invalid number format")
                    continue

        # display original matrix
        print("\noriginal matrix:")
        for row in matrix:
            print(row)

        # find global min and max
        flat = flatten(matrix)
        mat_min = manual_min_1d(flat)
        mat_max = manual_max_1d(flat)
        print(f"\nglobal min: {mat_min}, global max: {mat_max}")

        # count and multiply elements with odd digit sum
        count = 0
        product = 1
        found = False
        for row in matrix:
            for x in row:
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

        # sort each row and display result
        matrix_sorted = [row[:] for row in matrix]
        sort_matrix_rows(matrix_sorted)
        print("\nmatrix after sorting each row:")
        for row in matrix_sorted:
            print(row)

        # ask to repeat or exit
        while True:
            again = input("\nrepeat task 2? (y/n): ").strip().lower()
            if again in ('y', 'yes'):
                break
            elif again in ('n', 'no'):
                print("exiting task 2")
                return
            else:
                print("please enter 'y' or 'n'")

if __name__ == "__main__":
    main()