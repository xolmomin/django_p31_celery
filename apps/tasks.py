import time

from celery import shared_task, states
from celery.exceptions import MaxRetriesExceededError


@shared_task
def send_email(x, y):
    return x + y


@shared_task
def sleep_timer(n):
    print('Task is running ...')
    time.sleep(n)
    print('Task ended')
    return '123'


@shared_task(bind=True, max_retries=5, default_retry_delay=3)
def my_task(self, arg1):
    try:
        # Your task logic here
        print(f"Processing {arg1}")
        # Example: simulate failure
        if arg1 == 'fail':
            raise self.retry()
    except Exception as exc:
        try:
            # Retry the task after delay (default_retry_delay seconds)
            raise self.retry(exc=exc)
        # self.update_state()
        except MaxRetriesExceededError:
            self.update_state(state=states.FAILURE)
            print("Max retries exceeded.")
            # Handle max retries exceeded (e.g., alert or fallback)
