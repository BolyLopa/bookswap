# === Stage 56: Рейтинг участников ===
# Project: BookSwap
from dataclasses import dataclass


@dataclass
class User:
    user_id: int
    name: str
    exchanges: int = 0


def calculate_rating(users: list[User]) -> dict[int, float]:
    ratings: dict[int, float] = {}
    for user in users:
        ratings[user.user_id] = round(user.exchanges, 2)
    return ratings


def add_exchange(user_id: int) -> None:
    for user in users:
        if user.user_id == user_id:
            user.exchanges += 1


users = [User(1, "Alice", 3), User(2, "Bob", 1), User(3, "Carol", 0)]
ratings = calculate_rating(users)
add_exchange(2)
ratings = calculate_rating(users)
print(ratings)
