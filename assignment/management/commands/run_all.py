from django.core import management
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Run all four assignment demonstrations"

    def handle(self, *args, **options) -> None:
        for number in range(1, 5):
            command = f"question{number}"
            print(f"\n==================== {command} ====================")
            management.call_command(command)
