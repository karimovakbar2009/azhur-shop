from decimal import Decimal
from django.conf import settings
from .models import Content


class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, product, quantity=1, size='M', update_quantity=False):
        product_id = str(product.id)
        item_key = f"{product_id}_{size}"

        if item_key not in self.cart:
            self.cart[item_key] = {
                'quantity': 0,
                'price': str(product.price),
                'size': size,
                'product_id': product_id
            }

        if update_quantity:
            self.cart[item_key]['quantity'] = quantity
        else:
            self.cart[item_key]['quantity'] += quantity
        self.save()

    def save(self):
        self.session.modified = True

    def remove(self, product):
        product_id = str(product.id)
        keys_to_delete = [k for k in self.cart.keys() if k.startswith(product_id)]
        for k in keys_to_delete:
            del self.cart[k]
        self.save()

    def __iter__(self):
        product_ids = [item['product_id'] for item in self.cart.values()]
        products = Content.objects.filter(id__in=product_ids)

        cart = self.cart.copy()
        for product in products:
            for key, item in cart.items():
                if key.startswith(str(product.id)):
                    item['product'] = product

        for item in cart.values():
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())
