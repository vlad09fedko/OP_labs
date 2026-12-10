from controllers.player_controller import Player

def quick_sort(players: list[Player]) -> list[Player]:
    """Сортує список гравців за рейтингом за спаданням методом Quick Sort."""
    if len(players) <= 1:
        return players

    pivot = players[len(players) // 2].rating

    left = [p for p in players if p.rating > pivot]
    middle = [p for p in players if p.rating == pivot]
    right = [p for p in players if p.rating < pivot]

    return quick_sort(left) + middle + quick_sort(right)
