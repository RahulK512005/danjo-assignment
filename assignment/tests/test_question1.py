from unittest.mock import patch

from django.test import SimpleTestCase

from assignment.signals import synchronous_demo_signal


class SynchronousSignalTest(SimpleTestCase):
    @patch("assignment.signals.time.sleep")
    def test_receiver_completes_before_caller_resumes(self, mock_sleep) -> None:
        events = []

        synchronous_demo_signal.send(sender=type(self), events=events)

        self.assertEqual(events, ["receiver started", "receiver completed"])
        mock_sleep.assert_called_once_with(5)
