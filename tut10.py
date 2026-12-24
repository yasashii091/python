def square_cube(n):
    square=n*n
    cube=square*n
    return square,cube


s,c=square_cube(5)
print("square of 5=",s)
print("cube of 5=",c)