def args_print(*args):
    for i, arg in enumerate(args):
        print(f"index: {i}, arg : {arg}")


args_print(1, 3, 4)
args_print("a", "b")


# def args_print2(*args, name): ERROR 可变参数最后
def args_print2(name, *args):
    for i, arg in enumerate(args):
        print(f"index: {i}, arg : {arg}, name: {name}")

args_print2("name", 1, 2, 3)

def args_kwargs_print2(name, *args, **kwargs):
    for i, arg in enumerate(args):
        print(f"index: {i}, arg : {arg}, name: {name}")
    for k, v in kwargs.items():
        print(f"{k}={v}")

args_kwargs_print2("test", 1,2,3, v=5,b=6,y=7)