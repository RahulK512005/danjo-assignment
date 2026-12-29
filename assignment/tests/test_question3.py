import uuid

from django.db import transaction
from django.test import TransactionTestCase

from assignment.models import AuditLog, Employee


class EmployeeTransactionSignalTest(TransactionTestCase):
    reset_sequences = True

    def test_successful_transaction_commits_employee_and_audit_log(self) -> None:
        code = f"TEST-SUCCESS-{uuid.uuid4().hex}"
        with transaction.atomic():
            employee = Employee.objects.create(name="Committed", employee_code=code)

        self.assertTrue(Employee.objects.filter(employee_code=code).exists())
        self.assertTrue(AuditLog.objects.filter(employee=employee).exists())

    def test_failed_transaction_rolls_back_employee_and_audit_log(self) -> None:
        code = f"TEST-ROLLBACK-{uuid.uuid4().hex}"

        class IntentionalException(Exception):
            pass

        try:
            with transaction.atomic():
                employee = Employee.objects.create(name="Rolled Back", employee_code=code)
                self.assertTrue(AuditLog.objects.filter(employee=employee).exists())
                raise IntentionalException
        except IntentionalException:
            pass

        self.assertFalse(Employee.objects.filter(employee_code=code).exists())
        self.assertFalse(AuditLog.objects.filter(employee__employee_code=code).exists())

    def test_previously_committed_records_remain_after_later_rollback(self) -> None:
        committed_code = f"TEST-PREVIOUS-{uuid.uuid4().hex}"
        rolled_back_code = f"TEST-LATER-{uuid.uuid4().hex}"
        committed_employee = Employee.objects.create(
            name="Previously Committed",
            employee_code=committed_code,
        )

        class IntentionalException(Exception):
            pass

        try:
            with transaction.atomic():
                rolled_back_employee = Employee.objects.create(
                    name="Later Rollback",
                    employee_code=rolled_back_code,
                )
                self.assertTrue(AuditLog.objects.filter(employee=rolled_back_employee).exists())
                raise IntentionalException
        except IntentionalException:
            pass

        self.assertTrue(Employee.objects.filter(pk=committed_employee.pk).exists())
        self.assertTrue(AuditLog.objects.filter(employee=committed_employee).exists())
        self.assertFalse(Employee.objects.filter(employee_code=rolled_back_code).exists())
        self.assertFalse(AuditLog.objects.filter(employee__employee_code=rolled_back_code).exists())
