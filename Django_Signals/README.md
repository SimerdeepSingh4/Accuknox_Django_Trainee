# Django Signals – Coding Test (3 Questions)

This Django app demonstrates the use of signals through three different questions as part of an interview coding test.

Each question explores a specific behavior or use-case of Django signals.

---

## 🛠️ Setup Instructions

1. Clone the repository (or copy files to a new Django project).
2. Navigate to the project directory.
3. Run the migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate

4. Start the Django shell:
    ```bash
    python manage.py shell
    ```

---

✅ Question 1: Simulating a Long-Running Signal Task

Goal: Demonstrate how Django signals can handle time-consuming tasks using ```time.sleep()```.

🔹 Where is the code written?
```File: signals_demo/models.py```

```python
class Book(models.Model):
    title = models.CharField(max_length=100)

@receiver(post_save, sender=Book)
def slow_signal_handler(sender, instance, **kwargs):
    print("Signal started")
    time.sleep(5)
    print("Signal finished")
```

🔹 How to test?

Run this in the Django shell:
```python
import time
from signals_demo.models import Book
start = time.time()
Book.objects.create(title="Signal Test")
end = time.time()
print("Total time taken:", end - start)
```

✅ Expected Output:
```bash
Signal started
(wait 5 seconds)
Signal finished
Total time taken:
```

----

✅ Question 2: Checking the Signal Thread ID
Goal: Verify whether the signal runs on the same thread as the main process.

🔹 Where is the code written?


```File: signals_demo/models.py```

```python
class Pen(models.Model):
    color = models.CharField(max_length=10)

@receiver(post_save, sender=Pen)
def check_thread(sender, instance, **kwargs):
    print("Signal thread ID:", threading.current_thread().ident)
```

🔹 How to test?
    ```
    Run this in the Django shell:
    ```

```python
import threading
from signals_demo.models import Pen
print("Caller thread:", threading.current_thread().ident)
Pen.objects.create(color="Blue")
```

✅ Expected Output:
```bash
Signal thread ID: <some_thread_id_number>
```

This confirms that the signal runs on the main thread unless explicitly offloaded.

---

✅ Question 3: Creating a Log Entry When an Item is Created

Goal: Show how a signal can trigger another database operation (creating a log entry) when a model instance is saved.

🔹 Where is the code written?
```File: signals_demo/models.py```

```python
class Item(models.Model):
    name = models.CharField(max_length=50)

class Log(models.Model):
    message = models.CharField(max_length=100)

@receiver(post_save, sender=Item)
def signal_within_transaction(sender, instance, **kwargs):
    Log.objects.create(message=f"Created item: {instance.name}")
    print("Signal DB insert done")
```
🔹 How to test?

Run this in the Django shell:
```python
from signals_demo.models import Item
Item.objects.create(name="Laptop")
```
✅ Expected Output:
```bash
Signal DB insert done
<Item: Item object (1)>
```
You can confirm the Log object is created by running:

```python
from signals_demo.models import Log
Log.objects.all()
```


---
All signal receivers are defined inside `models.py`
---