def swap(a:int, b:int):
    return b,a

x, y = map(int, input().split())
x, y = swap(x, y)
print(x, y)