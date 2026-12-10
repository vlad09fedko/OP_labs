def quick_sort(orders_list: list) -> list:
    if len(orders_list) <= 1:
        return orders_list
    
    pivot = orders_list[len(orders_list) // 2]
    left = [x for x in orders_list if x < pivot]
    middle = [x for x in orders_list if x == pivot]
    right = [x for x in orders_list if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)

def binary_search(orders_list: list, target: int) -> int:
    left = 0
    right = len(orders_list) - 1
    
    while left <= right:
        middle = (left + right) // 2
        if orders_list[middle] == target:
            return middle
        elif orders_list[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    
    return -1


class Orders:
    def __init__(self, orders_list: list):
        self.orders_list = list(orders_list)

    def sort(self) -> list:
        self.orders_list = quick_sort(self.orders_list)

    def find(self, target) -> int:
        self.sort()
        return binary_search(self.orders_list, target)
        
