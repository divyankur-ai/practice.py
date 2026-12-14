bookx = [5,6,7]
booky = [10,9,8]
result = map(lambda x, y: x + y, bookx, booky)
print("add list")
word = [10,11,12,13,14,15]
def sq(n):
    return n*n
letter = list(map(sq, bookx))
print("letter list")
print(letter)