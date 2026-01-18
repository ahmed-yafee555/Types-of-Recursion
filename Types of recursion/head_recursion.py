def head_recursion(n,num):
    if n > num:
        return
    head_recursion(n+1,num)
    print(n)
n, num = map(int, input().split())
head_recursion(n, num)