
import logging

from celery import shared_task
from django.db.models import F

from .models import Inventory


logger = logging.getLogger(__name__)


@shared_task
def check_low_stock():
    """
    Find inventory items whose quantity is at or below
    their minimum stock level.
    """

    low_stock_items = Inventory.objects.filter(
        quantity__lte=F('minimum_quantity')
    ).order_by('name')

    items = []

    for item in low_stock_items:
        items.append({
            'id': item.id,
            'name': item.name,
            'quantity': str(item.quantity),
            'minimum_quantity': str(item.minimum_quantity),
            'unit': item.unit,
        })

        logger.warning(
            "LOW STOCK ALERT: %s | Available: %s %s | Minimum: %s %s",
            item.name,
            item.quantity,
            item.unit,
            item.minimum_quantity,
            item.unit,
        )

    logger.info("Low-stock check completed. Found %s items.", len(items))

    return items
