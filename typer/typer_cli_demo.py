import typer

# typer.Typer(no_args_is_help=True) 是 Typer 库中初始化命令行界面 (CLI) 的一种方式，Typer 是 Click 库的一个友好替代品，专注于提高开发 CLI 程序的速度和乐趣

# no_args_is_help=True 的作用
# 当 no_args_is_help=True 设置后，如果你运行 CLI 程序时不带任何参数，那么程序将会显示帮助信息而不是抛出错误。
# 换句话说，如果没有提供任何命令行参数，CLI 将自动打印所有可用命令和选项的帮助信息，而不是等待用户输入具体的命令或参数。
app = typer.Typer(no_args_is_help=True)

@app.command()
def hello(name: str):
    """Say hello to NAME."""
    typer.echo(f"Hello {name}")


@app.command()
def path(name_path: str,  log_path: str = typer.Option("critical", help="Logging level.", envvar="LANGFLOW_LOG_LEVEL"), backend_only: bool = typer.Option(
        False,
        help="Run only the backend server without the frontend.",
        envvar="LANGFLOW_BACKEND_ONLY",
    )):
    """Say hello to NAME."""
    typer.echo(f"Hello {name_path} + {log_path} +  {backend_only}")


@app.command()
def calculate_area(length: float, width: float = 5.0):
    """
    Calculate and print the area of a rectangle.

    Args:
        length (float): Length of the rectangle. Default is 10.0.
        width (float): Width of the rectangle. Default is 5.0.
    """
    area = length * width
    typer.echo(f"The area of the rectangle is: {area}")



if __name__ == "__main__":
    app()