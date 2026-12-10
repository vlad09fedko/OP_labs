from order_controller import Orders

def main() -> None: 
    orders = Orders([1, 4, 5, 7, 3, 5, 87, 9, 4, 2, 25, 7,9, 4, 2])
    print(orders.orders_list)
    orders.sort()
    print(orders.orders_list)
    print(orders.find(87))

if __name__ == '__main__':
    main()