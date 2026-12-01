import re
import json


def handle_entity_menu(controller, entity_name: str):
    """Універсальний цикл керування для будь-якого контролера (users або recipes)."""
    is_recipe = hasattr(controller, "get_by_user_id")

    create_example = '{"title": "Borscht", "user_id": 1}' if is_recipe else '{"name": "Alex"}'
    update_example = '{"id": 1, "title": "Green Borscht", "user_id": 1}' if is_recipe else '{"id": 1, "name": "Bob"}'
    extra_commands = f"gu <user_id> - get {entity_name}s by user_id\n" if is_recipe else ""
    delete_hint = (
        f"d <id> - delete {entity_name}"
        + (" (cascade deletes recipes)" if entity_name.lower() == "user" else "")
    )

    menu_text = (
        f"\n--- {entity_name.upper()} MENU ---\n"
        f"q - quit to main menu\n"
        f"g - get all {entity_name}s\n"
        f"g <id> - get {entity_name} by id\n"
        f"{extra_commands}"
        f"c <json> - create {entity_name} (e.g. c {create_example})\n"
        f"u <json> - update {entity_name} (e.g. u {update_example})\n"
        f"{delete_hint}\n"
        f"> "
    )

    while True:
        cmd = input(menu_text).strip()

        # 1. Вихід у головне меню (q або Q)
        if re.fullmatch(r"q", cmd, re.IGNORECASE):
            break

        # 2. Отримати всі записи (g або G)
        elif re.fullmatch(r"g", cmd, re.IGNORECASE):
            print(controller.get_all())

        # 3. Отримати за ID (g 12)
        elif match := re.fullmatch(r"g\s+(\d+)", cmd, re.IGNORECASE):
            item_id = int(match.group(1))
            print(controller.get_by_id(item_id))

        # 4. Отримати рецепти конкретного користувача (gu 1)
        elif is_recipe and (match := re.fullmatch(r"gu\s+(\d+)", cmd, re.IGNORECASE)):
            user_id = int(match.group(1))
            try:
                print(controller.get_by_user_id(user_id))
            except ValueError as e:
                print(f"Помилка: {e}")

        # 5. Видалити за ID (d 12)
        elif match := re.fullmatch(r"d\s+(\d+)", cmd, re.IGNORECASE):
            item_id = int(match.group(1))
            try:
                deleted = controller.delete(item_id)
                print("Deleted:", deleted)
                if entity_name.lower() == "user":
                    print(f"Усі рецепти користувача з id={item_id} також видалено (cascade).")
            except ValueError as e:
                print(f"Помилка: {e}")

        # 6. Створити запис (c {"name": "..."})
        elif match := re.fullmatch(r"c\s+(\{.*\})", cmd, re.IGNORECASE):
            try:
                data = json.loads(match.group(1))
                print("Created:", controller.create(data))
            except json.JSONDecodeError:
                print("Помилка: некоректний формат JSON. Використовуйте подвійні лапки.")
            except ValueError as e:
                print(f"Помилка: {e}")

        # 7. Оновити запис (u {"id": 1, "name": "..."})
        elif match := re.fullmatch(r"u\s+(\{.*\})", cmd, re.IGNORECASE):
            try:
                data = json.loads(match.group(1))
                if "id" not in data:
                    print("Помилка: для оновлення обов'язково вкажіть 'id'.")
                    continue
                print("Updated:", controller.update(data))
            except json.JSONDecodeError:
                print("Помилка: некоректний формат JSON. Використовуйте подвійні лапки.")
            except ValueError as e:
                print(f"Помилка: {e}")

        else:
            print("Невідома команда. Спробуйте ще раз.")