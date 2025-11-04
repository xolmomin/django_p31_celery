import random
from random import randint
from time import time

from celery.result import AsyncResult
from django.http import JsonResponse
from django.shortcuts import render

from apps.tasks import sleep_timer, my_task


def manage_task_view(request):
    start = time()

    words = ['fail', 'success']
    result = my_task.delay(random.choice(words))
    # result = sleep_timer.delay(n=20)  # celery asosida ishlash
    # result = sleep_timer.delay(n=20)  # celery asosida ishlash
    # sleep_timer(4)  # oddiy function ishlash
    end = time()
    return JsonResponse({'message': f'TaskId: {result.id} - Vaqti: {end - start:.2f} seconds - {randint(1, 100)}'})


def check_task_view(request, pk):
    result = AsyncResult(id=pk)
    return JsonResponse({'message': f'Holati {result.status}'})
