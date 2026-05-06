def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)


print(factorial(4))


"""
example: 4!
logic--> 4! = 4*3*2*1
4!
4 * 3!
    3 * 2!
        2 * 1! --> base case in recursion
            1
"""
