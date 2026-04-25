from celery import shared_task
import time
from core.celery import app

@app.task 
def send_email_task(user_email):
    print(f"Broker-den tapsiriq alindi! {user_email} unvanina email hazirdi.")
    time.sleep(7)
    return f"Email {user_email} unvanina ugurla getdi!"


