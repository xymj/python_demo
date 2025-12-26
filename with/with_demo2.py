
# with真正强大之处是它可以处理异常。可能你已经注意到Sample类的 __exit__ 方法有三个参数 val, type 和 trace。
#
# 这些参数在异常处理中相当有用
# 在with后面的代码块抛出任何异常时，__exit__() 方法被执行。正如例子所示，异常抛出时，与之关联的type，value和stack trace传给 __exit__() 方法，因此抛出的ZeroDivisionError异常被打印出来了。
#
# 开发库时，清理资源，关闭文件等等操作，都可以放在 __exit__ 方法当中。
#
# 另外，__exit__ 除了用于tear things down，还可以进行异常的监控和处理，注意后几个参数。要跳过一个异常，只需要返回该函数True即可。
class Simple():
    def __init__(self, value: int = None):
        print("in __init__")
        self.num = value

    def __enter__(self):
        print("in __enter__")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("in __exit__")
        print("exit exc_type: {}".format(exc_type))
        print("exit exc_val: {}".format(exc_val))
        print("exit exc_tb: {}".format(exc_tb))
        return isinstance(exc_val, ZeroDivisionError) # 要跳过一个异常，只需要返回该函数True即可。

    def do_something(self):
        bar = 1 / 0
        return int(bar) + self.num


with Simple(2) as simple:
    print("Simple is {}".format(simple))
    v = simple.do_something()
    print("v is {}".format(v))
    print("end")

