from abc import ABC, abstractmethod
from typing import List


class Command(ABC):
    """
    Base class for all CLI commands.

    Each command must implement the `execute` method.
    Commands are invoked by the CLI based on the command name
    provided by the user.
    """

    name: str = ""

    @abstractmethod
    def execute(self, args: List[str]) -> None:
        """
        Execute the command.

        Args:
            args: List of command-line arguments passed after the command name.
        """
        pass
