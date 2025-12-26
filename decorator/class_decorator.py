import functools


class ClassDecorator:
    def __init__(self, func: callable):
        functools.update_wrapper(self, func)
        self.func = func
        self.count = 0

    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"func: {self.func.__name__}, count: {self.count}")
        res = self.func(*args, **kwargs)
        print(f"func: {self.func.__name__}, self: {self!r}, res: {res}")

    def __repr__(self): # to_string
        return f"ClassDecorator_to_string(func={self.func.__name__}, count={self.count})"


@ClassDecorator
def hello_world(name):
    return f"hello_world {name}!!"

hello_world("xiaoming")
hello_world("xiaoming2")
hello_world("xiaoming3")
hello_world("xiaoming4")
hello_world("xiaoming5")
print(f"hello_world func: {hello_world.__name__}")
