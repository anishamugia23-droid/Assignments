#1
operations = {
    "add": lambda a, b: a + b,
    "sub": lambda a, b: a - b,
    "mul": lambda a, b: a * b,
    "div": lambda a, b: a / b if b != 0 else "შეცდომა: ნულზე გაყოფა!"
}

num1 = float(input("პირველი რიცხვი: "))
num2 = float(input("მეორე რიცხვი: "))
op = input("ოპერაცია (add, sub, mul, div): ").strip().lower()

if op in operations:
    print("შედეგი:", operations[op](num1, num2))
else:
    print("უცნობი ოპერაცია!")



#2
def greet(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Starting...")
        result = func(*args, **kwargs)  # ორიგინალი ფუნქციის გამოძახება და შედეგის შენახვა
        print("Done!")
        return result  # შედეგის დაბრუნება
    return wrapper


@greet
def add_numbers(a, b, bonus=0):
    print(f"ვანგარიშობ: {a} + {b} + {bonus}")
    return a + b + bonus


total = add_numbers(10, 25, bonus=5)
print(f"დაბრუნებული შედეგი: {total}")



#3.1
def min_age(limit):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # პირველი პოზიციური არგუმენტის (ან keyword არგუმენტის) აღება
            age = args[0] if args else kwargs.get("age", 0)

            if age < limit:
                print("Access denied")
                return None
            return func(*args, **kwargs)

        return wrapper

    return decorator


@min_age(18)
def enter_club(age):
    print("Welcome!")


enter_club(20)  # Welcome!
enter_club(15)  # Access denied



#3.2
import random
from functools import wraps


def retry(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                try:
                    return func(*args, **kwargs)  # თუ წარმატებით შესრულდა, პირდაპირ აბრუნებს შედეგს
                except Exception:
                    pass  # შეცდომის შემთხვევაში ციკლი გრძელდება შემდეგ ცდაზე

            print("All attempts failed")
            return None

        return wrapper

    return decorator


@retry(5)
def random_division():
    number = random.randint(0, 3)  # 25%-იანი შანსით მივიღებთ 0-ს
    print(f"Dividing 10 by {number}")
    result = 10 / number
    print(f"Result: {result}")


random_division()
