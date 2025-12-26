
# 紧跟with后面的语句被求值后，返回对象的 __enter__() 方法被调用，这个方法的返回值将被赋值给as后面的变量。
# 当with后面的代码块全部被执行完之后，将调用前面返回对象的 __exit__()方法。
class Simple():
    def __init__(self, value: int = None):
        self.num = value

    def __enter__(self):
        print("in __enter__")
        return "Foo"

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("in __exit__")

def get_simple():
    return Simple()

with get_simple() as simple:
    print("Simple is {}".format(simple))

