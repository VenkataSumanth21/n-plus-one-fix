"""Illustrative Django ORM data access.

Assumes an Order model with a non-null customer ForeignKey.
Call either function with the application's Order model.
"""

def before_optimization(Order):
    orders = Order.objects.order_by("id")[:50]
    return [(order.id, order.customer.name) for order in orders]


def after_optimization(Order):
    orders = Order.objects.select_related("customer").order_by("id")[:50]
    return [(order.id, order.customer.name) for order in orders]
