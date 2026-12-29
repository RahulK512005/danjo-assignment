import threading

from django.test import SimpleTestCase

from assignment.signals import thread_demo_signal


class SignalThreadTest(SimpleTestCase):
    def test_receiver_runs_in_caller_thread(self) -> None:
        thread_info = {}
        caller_id = threading.get_ident()

        thread_demo_signal.send(sender=type(self), thread_info=thread_info)

        self.assertEqual(thread_info["receiver_id"], caller_id)
        self.assertEqual(thread_info["receiver_name"], threading.current_thread().name)
