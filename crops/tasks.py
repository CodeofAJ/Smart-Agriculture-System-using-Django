from celery import shared_task


@shared_task
def test_celery_task():
    print("Celery is working with Smart AgriERP!")

    return "Celery task executed successfully!"
