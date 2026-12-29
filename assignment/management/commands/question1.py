import time
from datetime import datetime, timezone

from django.core.management.base import BaseCommand

from assignment.signals import synchronous_demo_signal


class Command(BaseCommand):
    help = "Demonstrate that Django signal receivers execute synchronously"

    def handle(self, *args, **options) -> None:
        events = []
        start = time.perf_counter()
        print("Caller started")
        print(f"Before send: {datetime.now(timezone.utc).isoformat(timespec='seconds')}")
        synchronous_demo_signal.send(sender=type(self), events=events)
        print(f"After send: {datetime.now(timezone.utc).isoformat(timespec='seconds')}")
        elapsed = time.perf_counter() - start
        print("Caller resumed")
        print(f"Total execution time: {elapsed:.2f} seconds")
        if events == ["receiver started", "receiver completed"]:
            print("Execution order: caller start -> receiver start -> receiver completed -> caller resumed")
            print("Conclusion: Synchronous execution confirmed.")
            print("Modern Django support: synchronous receivers run in the dispatch call; async receivers can be awaited where supported.")
        else:
            raise RuntimeError(f"Unexpected signal execution order: {events}")
