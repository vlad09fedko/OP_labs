import json

from constants.main import path_to_users


class UserController:
    def get_all(self):
        with open(path_to_users, mode='r', encoding='utf-8') as file:
            return json.load(file)

    def get_by_id(self, user_id: int):
        all_users = self.get_all()
        return next((u for u in all_users if u.get('id') == user_id), None)

    def create(self, user_body: dict):
        all_users = self.get_all()
        user_body['id'] = max((u.get('id', 0) for u in all_users), default=0) + 1

        all_users.append(user_body)

        with open(path_to_users, mode='w', encoding='utf-8') as file:
            json.dump(all_users, file, ensure_ascii=False, indent=4)

        return user_body

    def update(self, user: dict):
        all_users = self.get_all()
        updated_user = None

        for index, us in enumerate(all_users):
            if us['id'] == user['id']:
                all_users[index].update(user)
                updated_user = all_users[index]
                break

        if updated_user is None:
            raise ValueError(f"Користувача з id={user.get('id')} не знайдено")

        with open(path_to_users, mode='w', encoding='utf-8') as file:
            json.dump(all_users, file, ensure_ascii=False, indent=4)

        return updated_user

    def delete(self, user_id: int):
        from controllers.recipe_controller import RecipeController

        all_users = self.get_all()
        deleted_user = None

        for index, us in enumerate(all_users):
            if us['id'] == user_id:
                deleted_user = all_users.pop(index)
                break

        if deleted_user is None:
            raise ValueError(f"Користувача з id={user_id} не знайдено")

        RecipeController(user_controller=self).delete_by_user_id(user_id)

        with open(path_to_users, mode="w", encoding="utf-8") as file:
            json.dump(all_users, file, ensure_ascii=False, indent=4)

        return deleted_user