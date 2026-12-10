#1
def evens(n):
    for number in range(0, n + 1, 2):
        yield number


for num in evens(10):
    print(num)

#2
result = sum(x ** 2 for x in range(1, 11) if x % 2 != 0)

print(result)


#3
def my_chain(*iterables):
    for iterable in iterables:
        yield from iterable

print(list(my_chain([1, 2], (3, 4), "ab")))


#4
import sys


squares_list = [x ** 2 for x in range(1, 100_001)]


squares_gen = (x ** 2 for x in range(1, 100_001))

print(f"სიის ზომა მეხსიერებაში: {sys.getsizeof(squares_list)} ბაიტი")
print(f"გენერატორის ზომა მეხსიერებაში: {sys.getsizeof(squares_gen)} ბაიტი")
