import json

from constants.main import path_to_recipes
from controllers.user_controller import UserController


class RecipeController:
    def __init__(self, user_controller: UserController | None = None):
        self.user_controller = user_controller or UserController()

    def _validate_user_exists(self, user_id: int | None):
        if user_id is None:
            raise ValueError("Поле 'user_id' є обов'язковим")
        if self.user_controller.get_by_id(user_id) is None:
            raise ValueError(f"Користувача з id={user_id} не існує")

    def get_all(self):
        with open(path_to_recipes, mode='r', encoding='utf-8') as file:
            return json.load(file)

    def get_by_id(self, recipe_id: int):
        all_recipes = self.get_all()
        return next((r for r in all_recipes if r.get('id') == recipe_id), None)

    def create(self, recipe_body: dict):
        self._validate_user_exists(recipe_body.get('user_id'))

        all_recipes = self.get_all()
        recipe_body['id'] = max((r.get('id', 0) for r in all_recipes), default=0) + 1

        all_recipes.append(recipe_body)

        with open(path_to_recipes, mode='w', encoding='utf-8') as file:
            json.dump(all_recipes, file, ensure_ascii=False, indent=4)

        return recipe_body

    def update(self, recipe: dict):
        if 'user_id' in recipe:
            self._validate_user_exists(recipe['user_id'])

        all_recipes = self.get_all()
        updated_recipe = None

        for index, rec in enumerate(all_recipes):
            if rec['id'] == recipe['id']:
                all_recipes[index].update(recipe)
                updated_recipe = all_recipes[index]
                break

        if updated_recipe is None:
            raise ValueError(f"Рецепт з id={recipe.get('id')} не знайдено")

        with open(path_to_recipes, mode='w', encoding='utf-8') as file:
            json.dump(all_recipes, file, ensure_ascii=False, indent=4)

        return updated_recipe

    def delete(self, recipe_id: int):
        all_recipes = self.get_all()
        deleted_recipe = None

        for index, rec in enumerate(all_recipes):
            if rec['id'] == recipe_id:
                deleted_recipe = all_recipes.pop(index)
                break

        if deleted_recipe is None:
            raise ValueError(f"Рецепт з id={recipe_id} не знайдено")

        with open(path_to_recipes, mode='w', encoding='utf-8') as file:
            json.dump(all_recipes, file, ensure_ascii=False, indent=4)

        return deleted_recipe

    def delete_by_user_id(self, user_id: int) -> list[dict]:
        all_recipes = self.get_all()
        deleted_recipes = [r for r in all_recipes if r.get('user_id') == user_id]

        if deleted_recipes:
            remaining_recipes = [r for r in all_recipes if r.get('user_id') != user_id]
            with open(path_to_recipes, mode='w', encoding='utf-8') as file:
                json.dump(remaining_recipes, file, ensure_ascii=False, indent=4)

        return deleted_recipes