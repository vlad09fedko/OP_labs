class Orders:
    def __init__(self, orders_list: list = []):
        self.orders_list = list(orders_list)

    def add(self, order: int):
        self.orders_list.append(order)
        print(f'{order} додано.')
        print(f'Новий список: {self.orders_list}')

    def do(self):
        print(f'{self.orders_list[0]} виконано!')
        self.orders_list.pop(0)
        print(f'Новий список: {self.orders_list}')
