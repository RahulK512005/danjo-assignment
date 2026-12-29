import threading
import time

from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver, Signal

from .models import AuditLog, Employee


synchronous_demo_signal = Signal()
thread_demo_signal = Signal()


@receiver(synchronous_demo_signal, dispatch_uid="assignment.synchronous_demo")
def synchronous_demo_receiver(sender, **kwargs) -> None:
    events = kwargs["events"]
    events.append("receiver started")
    print("Signal receiver started")
    print("Processing for 5 seconds...")
    time.sleep(5)
    events.append("receiver completed")
    print("Signal receiver completed")


@receiver(thread_demo_signal, dispatch_uid="assignment.thread_demo")
def thread_demo_receiver(sender, **kwargs) -> None:
    thread_info = kwargs["thread_info"]
    thread_info["receiver_id"] = threading.get_ident()
    thread_info["receiver_name"] = threading.current_thread().name


@receiver(post_save, sender=Employee, dispatch_uid="assignment.employee_audit_log")
def create_employee_audit_log(
    sender,
    instance: Employee,
    created: bool,
    using,
    **kwargs,
) -> None:
    if created:
        AuditLog.objects.using(using).create(
            employee=instance,
            message=f"Employee {instance.employee_code} was created",
        )
