n = int(input("Enter the number of rows: "))
# Outer loop for each row
for i in range(1, n+1):
    # Inner loop for each column in the row
    for j in range(n-i + 1):
        # Print star, end with space instead of new line
        print('*', end=' ')
    # After each row, print a new line
    print()