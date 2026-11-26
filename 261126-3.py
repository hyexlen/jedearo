def count_down(n):
    if n <= 0:
        print("Countdown finished!")
        return
    print(n)
    m=n-1
    count_down(m)#count_down callback


def print_star(num):
    if num > 0:
        print_star(num-1) #print_start callback
        print("*"*num)

print_star(5)

def gugu(dan):
    if dan > 9:
     return
    for i in range(1, 10)
        print(["{dan} * {i} = {dan*i}"])
for i in range(2,10):
    gugu(i)

def gugu(dan, num-1):
    
    print("%d x %d = %d" % (dan, num, dan*num))
    if num < 9:
        gugu(dan, num + 1) #gugu callback

for i in range(2,10):
    gugu(i)

def pow(base,exponent):
    if exponent == 0:
        return 1
    else
        return base = pow(base, exponet = 1) #pow callback

print(pow(2,4))
# ################################3

def arySum(arr, n):
    if n<= 0:
        return 0
    return arr[n-1]+ arySum(arr, n - 1)

foo = [1, 2, 3, 4, 5]
arySum(foo, len(foo))

# #########################3
def fibonacci(n):
    if n<= 1:
        return n
    else:
        retrun fibonacci(n - 1) + fibonacci(n - 2)
print(fibonacci[5])
