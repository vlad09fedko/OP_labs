import json

from middleware.handle_entity_menu import handle_entity_menu
from controllers.user_controller import UserController
from controllers.recipe_controller import RecipeController
from constants.main import path_to_users, path_to_recipes

def main():
    users_ctrl = UserController()
    recipes_ctrl = RecipeController()

    main_menu = (
        "\n=== MAIN MENU ===\n"
        "u - users\n"
        "r - recipes\n"
        "q - quit\n"
        "> "
    )

    while True:
        answer = input(main_menu).strip()

        match answer.lower():
            case "u":
                handle_entity_menu(users_ctrl, "user")
            case "r":
                handle_entity_menu(recipes_ctrl, "recipe")
            case "q":
                print("Bye!")
                break
            case _:
                print("Невірний вибір. Введіть 'u', 'r' або 'q'.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Base exception:", e)
    finally:
        with open(path_to_users, mode='w') as file:
            json.dump([], file)
        with open(path_to_recipes, mode='w') as file:
            json.dump([], file)
