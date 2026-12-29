import uuid

from django.core.management.base import BaseCommand
from django.db import connection, transaction

from assignment.models import AuditLog, Employee


class ControlledTransactionException(Exception):
    pass


class Command(BaseCommand):
    help = "Demonstrate signal participation in explicit database transactions"

    def handle(self, *args, **options) -> None:
        scenario_a_code = f"SCENARIO-A-{uuid.uuid4().hex}"
        print("Scenario A: Successful Transaction")
        with transaction.atomic():
            print(f"In atomic block: {connection.in_atomic_block}")
            employee = Employee.objects.create(
                name="Successful Employee",
                employee_code=scenario_a_code,
            )
            print("Employee created")
            print("Audit log created" if AuditLog.objects.filter(employee=employee).exists() else "Audit log missing")
        print("Transaction committed")
        print(f"Employee exists: {Employee.objects.filter(employee_code=scenario_a_code).exists()}")
        print(f"Audit log exists: {AuditLog.objects.filter(employee__employee_code=scenario_a_code).exists()}")

        scenario_b_code = f"SCENARIO-B-{uuid.uuid4().hex}"
        print("\nScenario B: Failed Transaction")
        try:
            with transaction.atomic():
                print(f"In atomic block: {connection.in_atomic_block}")
                employee = Employee.objects.create(
                    name="Failed Employee",
                    employee_code=scenario_b_code,
                )
                print("Employee created")
                print("Audit log created" if AuditLog.objects.filter(employee=employee).exists() else "Audit log missing")
                print(f"Records exist inside transaction: Employee={Employee.objects.filter(employee_code=scenario_b_code).exists()}, AuditLog={AuditLog.objects.filter(employee__employee_code=scenario_b_code).exists()}")
                print("Intentional exception raised")
                raise ControlledTransactionException("controlled rollback")
        except ControlledTransactionException:
            pass

        print("Transaction rolled back")
        print(f"Employee exists: {Employee.objects.filter(employee_code=scenario_b_code).exists()}")
        print(f"Audit log exists: {AuditLog.objects.filter(employee__employee_code=scenario_b_code).exists()}")
        print("\nConclusion: Both operations participated in the same explicit database transaction.")
        print("Outside an atomic block Django autocommit applies to each operation. transaction.on_commit() defers dependent work until a successful commit.")
