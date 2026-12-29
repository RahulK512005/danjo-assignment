from django.core.management.base import BaseCommand

from assignment.rectangle import Rectangle


class Command(BaseCommand):
    help = "Demonstrate Rectangle iteration"

    def handle(self, *args, **options) -> None:
        rectangle = Rectangle(10, 5)
        for item in rectangle:
            print(item)
