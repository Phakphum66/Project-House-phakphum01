"""Allows running the project package as a module.

Example:
  python -m config
"""

from django.core.management import execute_from_command_line

execute_from_command_line(["manage.py", "runserver"])
