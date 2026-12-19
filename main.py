def debug_decorator(func):
    def wrapper(*args, **kwargs):
        print("Вызов функции:", func.__name__)
        print("Аргумент:",args,kwargs)
        result = func(*args, **kwargs)
        print("Результат", result)
        return result
    return wrapper
    
@debug_decorator
def add_numbers(x,y):
    return x + y 
