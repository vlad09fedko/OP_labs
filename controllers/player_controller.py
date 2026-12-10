class Player:
    def __init__(self, full_name: str, rating: int):
        cleaned_name = " ".join(full_name.split())
        if len(cleaned_name) < 2:
            raise ValueError("ПІБ має містити щонайменше 2 символи.")
        if not (0 <= rating <= 100):
            raise ValueError("Рейтинг гравця має бути в межах від 0 до 100.")

        self.full_name = cleaned_name
        self.rating = rating

    def __repr__(self) -> str:
        return f"Player(full_name='{self.full_name}', rating={self.rating})"
