# Create a list of the squares of the first n natural numbers

def squares(n):
    return [i**2 for i in range(1, n+1)]

print(squares(10))
