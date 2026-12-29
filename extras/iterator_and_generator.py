lst = [1, 2, 3, 4, 5]

itr = iter(lst)

print(next(itr))
print(next(itr))
print(list(itr))


def get_count_till(n: int):
    i = 0
    while i < n:
        i += 1
        yield i


count = get_count_till(5)

print(next(count))
print(next(count))
print(list(count))
