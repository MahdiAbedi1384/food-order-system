import sys
from typing import List

from cli.registry import COMMANDS


class CLI:
    """
    Command Line Interface entry point.

    This class acts as the invoker in the Command Pattern.
    It parses the command-line arguments and executes the
    corresponding command from the registry.
    """

    def run(self) -> None:
        """Parse arguments and execute the requested command."""

        if len(sys.argv) < 2:
            print("Usage: python main.py <command>")
            print("Available commands:", ", ".join(COMMANDS.keys()))
            return

        command_name: str = sys.argv[1]
        args: List[str] = sys.argv[2:]

        command = COMMANDS.get(command_name)

        if not command:
            print("Command not found")
            return

        command.execute(args)
