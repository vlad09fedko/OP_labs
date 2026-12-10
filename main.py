from controllers.player_controller import Player
from controllers.tournament_controller import Tournament


def input_int(prompt: str, min_value: int | None = None) -> int:
    while True:
        try:
            value = int(input(prompt).strip())
            if min_value is not None and value < min_value:
                print(f"Помилка: число має бути не меншим за {min_value}.")
                continue
            return value
        except ValueError:
            print("Помилка: введіть ціле число.")


def main() -> None:
    title = input("Введіть назву турніру (або Enter для стандартної): ").strip()
    if not title:
        title = "Кубок університету"

    tournament = Tournament(title)
    count = input_int("Введіть кількість гравців (мінімум 2): ", min_value=2)

    for i in range(1, count + 1):
        print(f"\n--- Гравець №{i} ---")
        while True:
            full_name = input("ПІБ: ").strip()
            if full_name:
                break
            print("Помилка: ПІБ не може бути порожнім.")

        rating = input_int("Рейтинг: ", min_value=0)
        tournament.add_player(Player(full_name, rating))

    tournament.split_into_groups()
    tournament.display_tournament()


if __name__ == "__main__":
    main()
