#!/usr/bin/env python3

import click

@click.command()
@click.option("--verbose", "-v", is_flag=True, help="Display info on what's happening.")
@click.option("--debug",         is_flag=True, help="Display a lot of info on what's happening.")
def cli(verbose, debug):
    pass

# Invoke tool as packaged script
def main():
    cli()

# Invoke tool from shell
if __name__ == "__main__":
    main()
