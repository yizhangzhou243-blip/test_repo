from . import hello

def cli() -> None:
    # 命令行入口：pip install -e . 之后可以直接运行 test-hello
    print(hello("COMP0035"))

if __name__ == "__main__":
    # 直接模块运行也行：python -m test_project.main
    cli()
