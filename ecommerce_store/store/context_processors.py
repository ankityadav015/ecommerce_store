from .cart import Cart


def cart(request):
    """Makes the cart available in every template as `cart`."""
    return {"cart": Cart(request)}
