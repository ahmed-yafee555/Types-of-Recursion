def tail_recursion(n,num):
    if n > num:
        return
    print(n)
    tail_recursion(n+1,num)

n, num = map(int, input().split())
tail_recursion(n, num)