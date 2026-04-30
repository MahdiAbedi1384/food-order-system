import subprocess

from typing import List

from commands.base_command import Command


class TestCommand(Command):

    name = "test"

    def execute(self, args: List[str]) -> None:

        subprocess.run(["pytest", "--cov"])
