# contain all your deps inside /package

# app() is your entry point for convenience (we can use any name tho)


# -------------
# Typer (https://typer.tiangolo.com/) | Recommended
# uv add typer
# -------------
# import typer
# app = typer.Typer()
# @app.command()
# def hello():
#     typer.echo("Hello, World!")
#
# if __name__ == "__main__":
#     app()

# -------------
# Argparse (https://docs.python.org/3/library/argparse.html)
# built-in
# -------------
# import argparse
# def app():
#   parser = argparse.ArgumentParser()
#   parser.add_argument("--name", type=str, default="World")
#   args = parser.parse_args()
#   print(f"Hello, {args.name}!")
#
# if __name__ == "__main__":
#   app()

# -------------
# Click (https://click.palletsprojects.com/)
# uv add click
# -------------
# import click
# @click.command()
# @click.option("--name", default="World")
# def app(name: str):
#     click.echo(f"Hello, {name}!")
#
# if __name__ == "__main__":
#     app()

# -------------
# Fire (https://github.com/google/python-fire)
# uv add fire
# -------------
# import fire
# def greet(name="World"):
#     return f"Hello, {name}!"
#
# def app():
#     fire.Fire(greet)
#
# if __name__ == "__main__":
#     app()

# -------------
# Rich CLI (https://rich.readthedocs.io/en/stable/introduction.html)
# uv add rich
# -------------
# from rich.console import Console
# import argparse
# def app():
#     parser = argparse.ArgumentParser()
#     parser.add_argument("--name", default="World")
#     args = parser.parse_args()
#     console = Console()
#     console.print(f"[bold green]Hello, {args.name}![/]")
#
# if __name__ == "__main__":
#     app()

# -------------
# Docopt (http://docopt.org/)
# uv add docopt
# -------------
# """Usage:
#   app.py [--name=<name>]
#
# Options:
#   -h --help        Show this help.
#   --name=<name>    Your name [default: World].
# """
# from docopt import docopt
# def app():
#     args = docopt(__doc__)
#     print(f"Hello, {args['--name']}!")
#
# if __name__ == "__main__":
#     app()


# placeholders:
def app():
    print("Hello, World!")


if __name__ == "__main__":
    app()
