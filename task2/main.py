from order_controller import Orders


def main() -> None: 
    orders = Orders()
    while True:
        print('\nq - quit \ni - input \nd - do \n')
        op = input()
        match op:
            case 'q':
                break
            case 'i':
                order = input('Введіть номер замовлення: ')
                orders.add(int(order))
            case 'd':
                orders.do()
            case _:
                print('Помилка!')


if __name__ == '__main__':
    main()