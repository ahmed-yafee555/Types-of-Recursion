def tree_recursion(n):
    if n == 0:
        return
    print(n)
    tree_recursion(n-1)
    tree_recursion(n-1)
tree_recursion(5)