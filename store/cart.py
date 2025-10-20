from django.conf import settings


class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, car_id, configuration_id=None, quantity=1):
        key = f"{car_id}_{configuration_id}" if configuration_id else str(car_id)

        if key not in self.cart:
            self.cart[key] = {
                'quantity': quantity,
                'configuration_id': str(configuration_id) if configuration_id else None
            }
        else:
            self.cart[key]['quantity'] += quantity

        self.save()

    def remove(self, key, complete=False):
        if key in self.cart:
            if complete or self.cart[key]['quantity'] <= 1:
                del self.cart[key]
            else:
                self.cart[key]['quantity'] -= 1
            self.save()

    def clear(self):
        del self.session[settings.CART_SESSION_ID]
        self.save()

    def get_total_price(self, cars):
        total = 0
        for key, item in self.cart.items():
            car_id = int(key.split('_')[0])
            car = next((c for c in cars if c.id == car_id), None)
            if car:
                config = None
                if item['configuration_id']:
                    config = next(
                        (c for c in car.configuration_set.all()
                         if str(c.id) == item['configuration_id']), None)
                price = car.price + (config.additional_price if config else 0)
                total += price * item['quantity']
        return total

    def get_items(self, cars):
        items = []
        for key, item in self.cart.items():
            car_id = int(key.split('_')[0])
            car = next((c for c in cars if c.id == car_id), None)
            if car:
                config = None
                if item['configuration_id']:
                    config = next(
                        (c for c in car.configuration_set.all()
                         if str(c.id) == item['configuration_id']), None)
                items.append({
                    'car': car,
                    'configuration': config,
                    'quantity': item['quantity'],
                    'key': key,
                    'total_price': (car.price + (config.additional_price if config else 0)) * item['quantity']
                })
        return items

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def save(self):
        self.session.modified = True