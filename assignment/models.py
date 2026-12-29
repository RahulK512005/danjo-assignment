from django.db import models


class Employee(models.Model):
    name = models.CharField(max_length=100)
    employee_code = models.CharField(max_length=100, unique=True)

    def __str__(self) -> str:
        return f"{self.name} ({self.employee_code})"


class AuditLog(models.Model):
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name="audit_logs",
    )
    message = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.employee.employee_code}: {self.message}"
