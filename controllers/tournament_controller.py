from controllers.player_controller import Player
from utils.functions import quick_sort


class Tournament:
    def __init__(self, title: str):
        self.title = title
        self.players: list[Player] = []
        self.group_a: list[Player] = []
        self.group_b: list[Player] = []

    def add_player(self, player: Player) -> None:
        self.players.append(player)

    def sort_players(self) -> None:
        """Сортує учасників турніру за допомогою Quick Sort."""
        self.players = quick_sort(self.players)

    def split_into_groups(self) -> None:
        """
        Розбиває відсортованих гравців на 2 групи:
        - Група A: гравці з парними індексами (0, 2, 4...)
        - Група B: гравці з непарними індексами (1, 3, 5...)
        Такий підхід рівномірно розподіляє сильних і слабких гравців.
        """
        self.sort_players()
        self.group_a = [self.players[i] for i in range(0, len(self.players), 2)]
        self.group_b = [self.players[i] for i in range(1, len(self.players), 2)]

    @staticmethod
    def _format_name(name: str, max_len: int = 28) -> str:
        return name if len(name) <= max_len else name[: max_len - 2] + ".."

    def _print_group_table(self, group_name: str, group: list[Player]) -> None:
        border = "+----+------------------------------+----------+"
        print(f"\n>>> {group_name}")
        print(border)
        print(f"| {'№':<2} | {'ПІБ гравця':<28} | {'Рейтинг':>8} |")
        print(border)

        for idx, player in enumerate(group, start=1):
            name = self._format_name(player.full_name)
            print(f"| {idx:<2} | {name:<28} | {player.rating:>8} |")
        print(border)

        print(f"Сутички ({group_name}):")
        for i in range(0, len(group), 2):
            p1 = group[i]
            if i + 1 < len(group):
                p2 = group[i + 1]
                print(f"  Матч {i // 2 + 1}: {p1.full_name} ({p1.rating}) VS {p2.full_name} ({p2.rating})")
            else:
                print(f"  Матч {i // 2 + 1}: {p1.full_name} ({p1.rating}) — автопрохід (немає пари)")

    def display_tournament(self) -> None:
        """Виводить загальний рейтинг та турнірні таблиці груп."""
        print("\n" + "=" * 50)
        print(f"ТУРНІР: {self.title.upper()}")
        print("=" * 50)

        self._print_group_table("Загальний рейтинг (після Quick Sort)", self.players)
        self._print_group_table("Група A (парні індекси)", self.group_a)
        self._print_group_table("Група B (непарні індекси)", self.group_b)
