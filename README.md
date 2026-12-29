# AccuKnox-Django-Assignment

**Candidate:** Rahul K

This project contains all four solutions for the AccuKnox Django Trainee technical assessment in one Django 5.2 project.

## Technologies

- Python 3.11+
- Django 5.2 LTS
- SQLite
- Django built-in test framework

## Project Structure

```text
AccuKnox-Django-Assignment/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── config/
└── assignment/
    ├── models.py
    ├── signals.py
    ├── rectangle.py
    ├── migrations/
    ├── tests/
    └── management/commands/
```

## Prerequisites

- Python 3.11 or newer
- `pip` and `venv`
- Git (optional)

## Installation

Create and activate a virtual environment.

### Windows

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Linux

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### macOS

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Initialize the database:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py check
```

## 1. Django Signals: Synchronous Execution

**Question:** By default, are Django signals executed synchronously or asynchronously?

**Answer:** Synchronous receivers execute synchronously. The caller does not resume until `send()` has called every synchronous receiver. Django also supports asynchronous receivers, but synchronous receivers are still executed by the signal dispatch call and async dispatch behavior depends on the Django/async context.

**Implementation:** [assignment/signals.py](assignment/signals.py) defines `synchronous_demo_signal` with a receiver that sleeps for five seconds and appends execution events. [assignment/management/commands/question1.py](assignment/management/commands/question1.py) measures elapsed time with `time.perf_counter()`.

```python
synchronous_demo_signal.send(sender=type(self), events=events)
```

Actual observed output:

```text
Caller started
Before send: 2026-12-27T07:28:39+00:00
Signal receiver started
Processing for 5 seconds...
Signal receiver completed
After send: 2026-12-27T07:28:44+00:00
Caller resumed
Total execution time: 5.00 seconds
Conclusion: Synchronous execution confirmed.
```

The 5-second receiver delay appears in the caller's total elapsed time and the caller resumes only after the receiver records completion.

## 2. Django Signals and Threads

**Question:** Do Django signals run in the same thread as the caller?

**Answer:** Yes, for a normal synchronous receiver. The receiver is invoked directly during `Signal.send()` in the caller's thread.

**Implementation:** [assignment/signals.py](assignment/signals.py) captures `threading.get_ident()` and `threading.current_thread().name` in the receiver.

Actual observed output:

```text
Caller Thread ID: 21944
Caller Thread Name: MainThread
Receiver Thread ID: 21944
Receiver Thread Name: MainThread
Same Thread: True
Conclusion: Both executed in the same thread.
```

Matching thread IDs and names conclusively show direct same-thread execution. No background thread is created.

## 3. Django Signals and Database Transactions

**Question:** Do Django signals run in the same database transaction as the caller?

**Answer:** A synchronous signal receiver participates in an existing transaction when it uses the same database connection. Django does not automatically wrap every signal and caller in one transaction: outside `transaction.atomic()`, Django's autocommit behavior applies independently to operations. `transaction.on_commit()` is useful when a receiver should perform side effects only after the surrounding transaction commits.

**Implementation:** [assignment/models.py](assignment/models.py) defines `Employee` and `AuditLog`. [assignment/signals.py](assignment/signals.py) registers `post_save` for `Employee` and creates an audit record using the signal's `using` database alias.

```python
with transaction.atomic():
    employee = Employee.objects.using("default").create(
        name="Successful Employee",
        employee_code=code,
    )
```

Actual observed output:

```text
Scenario A: Successful Transaction
In atomic block: True
Employee created
Audit log created
Transaction committed
Employee exists: True
Audit log exists: True

Scenario B: Failed Transaction
In atomic block: True
Employee created
Audit log created
Records exist inside transaction: Employee=True, AuditLog=True
Intentional exception raised
Transaction rolled back
Employee exists: False
Audit log exists: False

Conclusion: Both operations participated in the same explicit database transaction.
```

Scenario B proves that the employee and audit log share the same transaction: both exist inside the block and both disappear after the controlled exception is caught outside the block.

## 4. Rectangle Iterator

**Question:** Create a `Rectangle` that yields `{'length': length}` and then `{'width': width}`.

**Answer:** `Rectangle.__iter__()` is a generator function. Each call to `iter(rectangle)` creates a new generator, so the instance supports repeated iteration.

Implementation: [assignment/rectangle.py](assignment/rectangle.py)

```python
def __iter__(self):
    yield {"length": self.length}
    yield {"width": self.width}
```

Actual output:

```text
{'length': 10}
{'width': 5}
```

The generator follows Python's iterator protocol and yields the dictionaries in the required order. Exact `int` type checks reject strings, floats, and booleans.

## Running the Solutions

Run each demonstration individually:

```bash
python manage.py question1
python manage.py question2
python manage.py question3
python manage.py question4
```

Run all demonstrations together:

```bash
python manage.py run_all
```

## Automated Testing

Run the complete suite:

```bash
python manage.py test -v 2
```

Verified result:

```text
Found 10 test(s).
Ran 10 tests in 0.076s
OK
```

The tests cover synchronous execution order, matching thread IDs, successful commits, failed rollbacks, automatic audit creation, preservation of previously committed records, repeated rectangle iteration, and invalid input types.

Also verify migrations and Django configuration:

```bash
python manage.py makemigrations --check --dry-run
python manage.py check
```

Final verification produced `No changes detected` and `System check identified no issues`.

## Findings Summary

| Topic | Finding |
|---|---|
| Signal timing | Synchronous receivers block the caller |
| Signal thread | A synchronous receiver uses the caller's thread |
| Signal transaction | A receiver can participate in the caller's explicit transaction |
| Django autocommit | Not every operation is automatically in one global transaction |
| Rectangle | Repeated iteration yields length then width dictionaries |

## References

- [Django Signals](https://docs.djangoproject.com/en/5.2/topics/signals/)
- [Django Database Transactions](https://docs.djangoproject.com/en/5.2/topics/db/transactions/)
- [Django Management Commands](https://docs.djangoproject.com/en/5.2/howto/custom-management-commands/)
- [Python Iterator Protocol](https://docs.python.org/3/library/stdtypes.html#iterator-types)
- [Python Generators](https://docs.python.org/3/howto/functional.html#generators)
