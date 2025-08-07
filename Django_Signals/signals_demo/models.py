
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
import time
import threading
from django.db import transaction

#Question 1
class Book(models.Model):
    title = models.CharField(max_length=100)

@receiver(post_save, sender=Book)
def slow_signal_handler(sender, instance, **kwargs):
    print("Signal started")
    time.sleep(5)
    print("Signal finished")


#Question 2
class Pen(models.Model):
    color = models.CharField(max_length=10)

@receiver(post_save, sender=Pen)
def check_thread(sender, instance, **kwargs):
    print("Signal thread:", threading.current_thread().ident)



#Question 3
class Item(models.Model):
    name = models.CharField(max_length=50)

class Log(models.Model):
    message = models.CharField(max_length=100)

@receiver(post_save, sender=Item)
def signal_within_transaction(sender, instance, **kwargs):
    Log.objects.create(message=f"Created item: {instance.name}")
    print("Signal DB insert done")

