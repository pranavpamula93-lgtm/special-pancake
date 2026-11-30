from . import orders
from . import customers
from . import reviews


def load_routes(app):
    app.include_router(orders.router)
    app.include_router(customers.router)
    app.include_router(reviews.router)