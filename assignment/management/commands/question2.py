import threading

from django.core.management.base import BaseCommand

from assignment.signals import thread_demo_signal


class Command(BaseCommand):
    help = "Demonstrate that synchronous signals execute in the caller's thread"

    def handle(self, *args, **options) -> None:
        caller_id = threading.get_ident()
        caller_name = threading.current_thread().name
        thread_info = {}

        thread_demo_signal.send(sender=type(self), thread_info=thread_info)

        same_thread = caller_id == thread_info["receiver_id"]
        print(f"Caller Thread ID: {caller_id}")
        print(f"Caller Thread Name: {caller_name}")
        print(f"Receiver Thread ID: {thread_info['receiver_id']}")
        print(f"Receiver Thread Name: {thread_info['receiver_name']}")
        print(f"Same Thread: {same_thread}")
        if same_thread:
            print("Conclusion: Both executed in the same thread.")
            print("A synchronous receiver is called directly during signal dispatch, not in a background thread.")
        else:
            raise RuntimeError("Receiver thread did not match caller thread")
