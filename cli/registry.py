from typing import Dict

from commands.base_command import Command
from commands.demo_command import DemoCommand
from commands.menu_command import MenuCommand
from commands.order_package_command import OrderPackageCommand
from commands.test_command import TestCommand
from commands.interactive_cli_command import InteractiveCLICommand


COMMANDS: Dict[str, Command] = {
    "demo": DemoCommand(),
    "menu": MenuCommand(),
    "order-package": OrderPackageCommand(),
    "test": TestCommand(),
    "cli": InteractiveCLICommand(),
}
