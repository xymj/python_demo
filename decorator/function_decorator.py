# 闭包函数的三要素：
# 1.实现函数嵌套
# 2.内部函数使用外部函数的变量
# 3.外部函数返回内部函数
import functools

print('*' * 25 + "闭包函数" + '*' * 25)
def wrapper_hello(func: callable):
    def wrapper():
        print("wrapper hello start!")
        func()
        print("wrapper hello end!")
    return wrapper

def hello():
    print("hello")

# 闭包函数的使用
new_hello = wrapper_hello(hello)
# 函数的调用
new_hello()
print(f"func name:{new_hello.__name__}")
print('*' * 50)



#装饰器语法
print('*' * 25 + "装饰器语法" + '*' * 25)
def wrapper_hello_d(func: callable):
    def wrapper():
        print("wrapper hello start!")
        func()
        print("wrapper hello end!")
    return wrapper

@wrapper_hello_d
def hello_d():
    print("hello")

# 调用等价于
# hello = wrapper_hello_d(hello_d)
# hello()
hello_d()
print(f"func name:{hello_d.__name__}")
print('*' * 50)



print('*' * 25 + "装饰带参数的函数" + '*' * 25)
def wrapper_hello_d1(func: callable):
    def wrapper(*args, **kwargs):
        print("wrapper hello start!")
        func(*args, **kwargs)
        print("wrapper hello end!")
    return wrapper

@wrapper_hello_d1
def hello_d1(name):
    print(f"hello {name}!!")

hello_d1("test name")
print(f"func name:{hello_d1.__name__}")
print('*' * 50)


print('*' * 25 + "被装饰函数的名称问题" + '*' * 25)
def wrapper_hello_d2(func: callable):
    def wrapper(*args, **kwargs):
        print("wrapper hello start!")
        res = func(*args, **kwargs)
        print("wrapper hello end!")
        return res
    # 等价于@functools.wraps(func)的作用
    wrapper.__name__ =  func.__name__
    return wrapper

@wrapper_hello_d2
def hello_d2(name):
    return f"hello {name}!!"

print(hello_d2("test name2"))
print(f"func name:{hello_d2.__name__}")
print('*' * 50)


print('*' * 25 + "被装饰函数的名称问题2" + '*' * 25)
def wrapper_hello_d3(func: callable):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("wrapper hello start!")
        res = func(*args, **kwargs)
        print("wrapper hello end!")
        return res
    # wrapper.__name__ =  func.__name__
    return wrapper

@wrapper_hello_d3
def hello_d3(name):
    return f"hello {name}!!"

print(hello_d3("test name3"))
print(f"func name:{hello_d3.__name__}")





print('*' * 25 + "装饰器本身携带/传参数" + '*' * 25)
def repate(step):
    def inner_repeat(func):
        @functools.wraps(func)
        def inner_wapper(*args, **kwargs):
            print("inner_wapper hello start!")
            for i in range(step):
                res = func(*args, **kwargs)
                print(f"inner_wapper func res: {res}!")
            print("inner_wapper hello end!")
            return res
        return inner_wapper
    return inner_repeat

@repate(3)
def hello_d4(name):
    return f"hello {name}!!"

hello_d4("test name4")
print(f"func name:{hello_d4.__name__}")
print('*' * 50)





import log_demo

logger = log_demo.logger()

logger.info('*' * 25 + "装饰器嵌套" + '*' * 25)

def start_decorator(func):
    @functools.wraps(func)
    def wapper(*args, **kwargs):
        logger.info("hello decorator start!")
        res = func(*args, **kwargs)
        logger.info("hello decorator end!")
        return res
    return wapper

def debug_decorator(func):
    @functools.wraps(func)
    def wapper(*args, **kwargs):
        args_ = [repr(a) for a in args]
        items_ = [f"{k} = {v!r}" for k, v in kwargs.items()] #!r同调用repr()，类似to_string
        params = ", ".join(args_ + items_)
        logger.info(f"calling {func.__name__} ({params})")
        res = func(*args, **kwargs)
        logger.info(f"{func.__name__!r} returned {res!r}")
        return res
    return wapper

def hello_decorator2(func):
    @functools.wraps(func)
    def wapper(*args, **kwargs):
        logger.info("wapper hello start!")
        res = func(*args, **kwargs)
        logger.info("wapper hello end!")
        return res
    return wapper


@start_decorator
@debug_decorator
@hello_decorator2
def hello_func(name):
    return f"hello {name}!!!"

hello_func(name="di_boy")
logger.info(f'func name: {hello_func.__name__}')
logger.info('hello world')
logger.info('*' * 50)
