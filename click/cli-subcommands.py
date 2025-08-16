#!/usr/bin/env python3

import click

@click.group()
@click.option("--verbose", "-v", is_flag=True, help="Display info on what's happening.")
@click.option("--debug",         is_flag=True, help="Display a lot of info on what's happening.")
@click.pass_context
def cli(ctx, verbose, debug):
    ctx.obj = {
        "verbose": verbose,
        "debug": debug,
    }

@cli.command()
@click.pass_context
def command1(ctx):
    verbose = ctx["verbose"]
    debug = ctx["debug"]

@cli.command()
@click.pass_context
def command2(ctx):
    verbose = ctx["verbose"]
    debug = ctx["debug"]

# Invoke tool as packaged script
def main():
    cli()

# Invoke tool from shell
if __name__ == "__main__":
    main()
