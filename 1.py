import hashlib
import json
import os

os.makedirs("json", exist_ok=True)
CONFIG_PATH = "json/config.json"
DATA_PATH = "json/data.json"

# --- 1. Инициализация JSON-файлов при первом запуске ---
if not os.path.exists(CONFIG_PATH):
    password = "ZAQ!234567890plm"
    hashed_password = hashlib.sha256(password.encode("utf-8")).hexdigest()
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump({"admin_password": hashed_password}, f, indent=4)

DEFAULT_DATA = {
    "tables": [True] * 26,
    "robot": {
        "dough": 10,
        "sauce": 10,
        "cheese": 10,
        "available_toppings": ["пепперони", "грибы", "бекон", "оливки", "сыр чедр", "сыр блючиз", "солёные огурцы"],
        "current_toppings": []
    },
    "menu": {
        "Еда": {
            "Пицца 4 сыра": {
                "детская (маленькая)": "320 руб.",
                "взрослая (средняя)": "550 руб.",
                "взрослая (большая)": "720 руб.",
                "для маленькой компании (сет из 2-х пицц)": "990 руб.",
                "для большой компании (мега-размер 50 см)": "1350 руб."
            },
            "Пицца Пеперони": {
                "детская (маленькая)": "350 руб.",
                "взрослая (средняя)": "590 руб.",
                "взрослая (большая)": "790 руб.",
                "для маленькой компании (сет из 2-х пицц)": "1050 руб.",
                "для большой компании (мега-размер 50 см)": "1450 руб."
            },
            "Мясная пицца": {
                "детская (маленькая)": "380 руб.",
                "взрослая (средняя)": "640 руб.",
                "взрослая (большая)": "850 руб.",
                "для маленькой компании (сет из 2-х пицц)": "1150 руб.",
                "для большой компании (мега-размер 50 см)": "1550 руб."
            },
            "Пицца с беконом": {
                "детская (маленькая)": "360 руб.",
                "взрослая (средняя)": "610 руб.",
                "взрослая (большая)": "820 руб.",
                "для маленькой компании (сет из 2-х пицц)": "1100 руб.",
                "для большой компании (мега-размер 50 см)": "1500 руб."
            },
            "Пицца Римская": {
                "детская (маленькая)": "390 руб.",
                "взрослая (средняя)": "660 руб.",
                "взрослая (большая)": "890 руб.",
                "для маленькой компании (сет из 2-х пицц)": "1200 руб.",
                "для большой компании (мега-размер 50 см)": "1600 руб."
            },
            "Картошка фри": {
                "детская (маленькая)": "120 руб.",
                "взрослая (средняя)": "180 руб.",
                "взрослая (большая)": "240 руб.",
                "для маленькой компании (XL порция)": "310 руб.",
                "для большой компании (Party Box)": "480 руб."
            },
            "Сырные палочки": {
                "детская (маленькая)": "150 руб.",
                "взрослая (средняя)": "220 руб.",
                "взрослая (большая)": "290 руб.",
                "для маленькой компании (сет 12 шт.)": "420 руб.",
                "для большой компании (Party Box 24 шт.)": "750 руб."
            },
            "Рисовые шарики с лососем во фритюре": {
                "детская (маленькая)": "190 руб.",
                "взрослая (средняя)": "280 руб.",
                "взрослая (большая)": "380 руб.",
                "для маленькой компании (сет 10 шт.)": "520 руб.",
                "для большой компании (Party Box 20 шт.)": "950 руб."
            },
            "Картошка по-деревенски": {
                "детская (маленькая)": "130 руб.",
                "взрослая (средняя)": "190 руб.",
                "взрослая (большая)": "250 руб.",
                "для маленькой компании (XL порция)": "330 руб.",
                "для большой компании (Party Box)": "500 руб."
            }
        },
        "Сеты для компаний (Взрослые)": {
            "Сет 'Парочка Голубей' (на 2-4 чел.)": {
                "состав": "Пицца Римская (средняя), Картошка фри (XL порция), 2 Кока-колы",
                "цена": "1050 руб."
            },
            "Сет 'Мясной Перекус' (на 2-4 чел.)": {
                "состав": "Мясная пицца (средняя), Рисовые шарики с лососем (сет 10 шт.)",
                "цена": "1020 руб."
            },
            "Мега-Сет 'Стая Голубей' (на 6-10 чел.)": {
                "состав": "3 Большие пиццы (Пеперони, Мясная, С беконом), 2 Party Box (Фри и Деревенская), 2л Спрайта",
                "цена": "3800 руб."
            },
            "Сет 'Римские Каникулы' (на 6-10 чел.)": {
                "состав": "2 Мега-пиццы 50см (Римская и 4 сыра), Party Box Сырных палочек (24 шт.), 4 Латте",
                "цена": "3900 руб."
            }
        },
        "Напитки": {
            "Детские (Без кофеина)": [
                {"название": "Мохито (безалкогольный)", "цена": "180 руб."},
                {"название": "Кока-кола", "цена": "120 руб."},
                {"название": "Фанта", "цена": "120 руб."},
                {"название": "Спрайт", "цена": "120 руб."},
                {"название": "Обычная вода", "цена": "80 руб."},
                {"название": "Газированная вода", "цена": "90 руб."}
            ],
            "Взрослые (Содержат кофеин)": [
                {"название": "Капучино", "цена": "160 руб."},
                {"название": "Американо", "цена": "130 руб."},
                {"название": "Раф", "цена": "220 руб."},
                {"название": "Латте", "цена": "180 руб."}
            ],
            "Прохладительные напитки": [
                {"название": "Мохито", "цена": "180 руб."},
                {"название": "Кока-кола", "цена": "120 руб."},
                {"название": "Фанта", "цена": "120 руб."},
                {"название": "Спрайт", "цена": "120 руб."},
                {"название": "Обычная вода", "цена": "80 руб."},
                {"название": "Газированная вода", "цена": "90 руб."}
            ]
        }
    }
}

os.makedirs("json", exist_ok=True)
CONFIG_PATH = "json/config.json"
DATA_PATH = "json/data.json"

# --- 1. Инициализация файла конфигурации ---
if not os.path.exists(CONFIG_PATH):
    password = "ZAQ!234567890plm"
    hashed_password = hashlib.sha256(password.encode("utf-8")).hexdigest()
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump({"admin_password": hashed_password}, f, indent=4)

# --- 1.1. Инициализация файла данных ---
if not os.path.exists(DATA_PATH):
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(DEFAULT_DATA, f, ensure_ascii=False, indent=4)


# --- 2. Работа с JSON и бронированием ---
def load_data() -> dict:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data: dict) -> None:
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def extract_price(price_str: str) -> int:
    digits = "".join(ch for ch in price_str if ch.isdigit())
    return int(digits) if digits else 0


def book_table(number: int) -> bool:
    data = load_data()
    if 1 <= number <= 25:
        if data["tables"][number]:
            data["tables"][number] = False
            save_data(data)
            print(f"Столик №{number} успешно занят!")
            print("Ваш заказ принят. Ожидайте заказ в течение 15 минут.")
            return True
        else:
            print(f"[Ошибка] Столик №{number} уже занят! Выберите другой.")
            return False
    else:
        print("[Ошибка] Такого столика нет (доступны номера с 1 по 25).")
        return False


# --- 3. Панель администратора и управление роботом ---
def handle_make_pizza() -> None:
    data = load_data()
    robot = data["robot"]

    if robot["dough"] < 1 or robot["sauce"] < 1 or robot["cheese"] < 1:
        print("[Ошибка] Недостаточно базовых ингредиентов (тесто, соус или сыр). Пополните запасы!")
        return

    robot["dough"] -= 1
    robot["sauce"] -= 1
    robot["cheese"] -= 1
    robot["current_toppings"] = []
    print("Основа для пиццы подготовлена.")

    print("Доступные топпинги:", ", ".join(robot["available_toppings"]))
    raw = input("Введите топпинги через запятую (или Enter без топпингов): ").strip().lower()
    chosen_toppings = [t.strip() for t in raw.split(",") if t.strip()]

    for topping in chosen_toppings:
        if topping in robot["available_toppings"]:
            robot["current_toppings"].append(topping)
            print(f"Добавлен топпинг: {topping}")
        else:
            print(f"[Ошибка] Топпинг '{topping}' недоступен.")

    print("Отправляем пиццу в печь ... ")
    toppings_str = ", ".join(robot["current_toppings"]) if robot["current_toppings"] else "без топпингов"
    robot["current_toppings"] = []
    save_data(data)
    print(f"Готово! Ваша пицца ({toppings_str}) испечена.")


def handle_show_status() -> None:
    robot = load_data()["robot"]
    print("\n--- Состояние робота ---")
    print(f"Тесто: {robot['dough']} шт.")
    print(f"Соус: {robot['sauce']} порц.")
    print(f"Сыр: {robot['cheese']} порц.")
    print("------------------------\n")


def handle_restock() -> None:
    data = load_data()
    data["robot"]["dough"] = 10
    data["robot"]["sauce"] = 10
    data["robot"]["cheese"] = 10
    save_data(data)
    print("Запасы ингредиентов успешно пополнены до максимума!")


def handle_free_tables() -> None:
    data = load_data()
    occupied = [str(i) for i, is_free in enumerate(data["tables"]) if i >= 1 and not is_free]

    if not occupied:
        print("Сейчас все столики свободны.")
        return

    print("Занятые столики:", ", ".join(occupied))
    cmd = input("Введите номер столика для освобождения (или 'все' для очистки всех): ").strip().lower()

    if cmd == "все":
        data["tables"] = [True] * 26
        save_data(data)
        print("Все столики успешно освобождены!")
    elif cmd.isdigit() and 1 <= int(cmd) <= 25:
        num = int(cmd)
        if not data["tables"][num]:
            data["tables"][num] = True
            save_data(data)
            print(f"Столик №{num} теперь свободен.")
        else:
            print(f"Столик №{num} и так был свободен.")
    else:
        print("[Ошибка] Неверный ввод.")


def run_admin_panel() -> None:
    print("\n=== Панель управления роботом и залом ===")
    while True:
        print(
            "\n1 — Показать статус запасов"
            "\n2 — Пополнить ингредиенты"
            "\n3 — Освободить столики"
            "\n0 — Выход"
        )
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            handle_make_pizza()
        elif choice == "2":
            handle_show_status()
        elif choice == "3":
            handle_restock()
        elif choice == "4":
            handle_free_tables()
        elif choice == "0":
            print("Выход из панели администратора.")
            break
        else:
            print("[Ошибка] Неизвестная команда.")


# --- 4. Меню для гостя ---
def print_menu(menu: dict, category: str) -> dict[int, dict]:
    idx = 1
    indexed_items = {}

    rules = {
        "с детьми": {
            "food_groups": ["детская", "взрослая"],
            "show_sets": False,
            "drink_groups": ["детские", "взрослые"],
        },
        "без детей": {
            "food_groups": ["взрослая"],
            "show_sets": False,
            "drink_groups": ["взрослые", "прохладительные"],
        },
        "с компанией": {
            "food_groups": ["взрослая", "компании"],
            "show_sets": True,
            "drink_groups": ["взрослые", "прохладительные"],
        },
    }
    cfg = rules.get(category, rules["с детьми"])

    print(f"\n{'=' * 42}\n  ЕДА И СЕТЫ\n{'=' * 42}")

    food_groups_titles = {
        "детская": "▸ Детская еда",
        "взрослая": "▸ Взрослая еда",
        "компании": "▸ Еда для компаний",
    }

    for group_key in cfg["food_groups"]:
        print(f"\n{food_groups_titles[group_key]}")
        for dish, sizes in menu["Еда"].items():
            matched = {k: v for k, v in sizes.items() if group_key in k.lower()}
            if not matched:
                continue
            print(f"  {idx}. {dish}:")
            first_size, first_price = next(iter(matched.items()))
            for size, price in matched.items():
                print(f"     - {size}: {price}")

            is_pizza = "пицц" in dish.lower()
            pizzas_needed = 2 if (is_pizza and "маленькой компании" in first_size.lower()) else (1 if is_pizza else 0)

            indexed_items[idx] = {
                "name": f"{dish} ({first_size})",
                "price": extract_price(first_price),
                "pizzas_count": pizzas_needed,
            }
            idx += 1

    if cfg["show_sets"] and "Сеты для компаний (Взрослые)" in menu:
        print("\n▸ Сеты для компаний")
        for set_name, info in menu["Сеты для компаний (Взрослые)"].items():
            print(f"  {idx}. {set_name} — {info['цена']}")
            print(f"     Состав: {info['состав']}")
            comp = info["состав"].lower()
            pizzas_in_set = 3 if "3 большие пиццы" in comp else (2 if "2 мега-пиццы" in comp else (1 if "пицца" in comp else 0))

            indexed_items[idx] = {
                "name": set_name,
                "price": extract_price(info["цена"]),
                "pizzas_count": pizzas_in_set,
            }
            idx += 1

    print(f"\n{'=' * 42}\n  НАПИТКИ\n{'=' * 42}")

    for sub_name, drinks in menu["Напитки"].items():
        if not any(g in sub_name.lower() for g in cfg["drink_groups"]):
            continue
        print(f"\n▸ {sub_name}")
        for drink in drinks:
            print(f"  {idx}. {drink['название']} — {drink['цена']}")
            indexed_items[idx] = {
                "name": drink["название"],
                "price": extract_price(drink["цена"]),
                "pizzas_count": 0,
            }
            idx += 1

    print()
    return indexed_items


# --- 5. Главный цикл программы ---
def main() -> None:
    while True:
        role = input("\nВведите роль (гость / админ / (выход из программы)): ").strip().lower()

        if role == "выход из программы":
            print("Работа программы завершена.")
            break

        elif role == "гость":
            category = input("Выберите категорию (с детьми / без детей / с компанией): ").strip().lower()
            if category in ("с детьми", "без детей", "с компанией"):
                current_menu = load_data()["menu"]
                items = print_menu(current_menu, category)
            else:
                print("Неверный выбор категории.")
                continue

            raw_order = input("Введите номера позиций через пробел: ").strip()
            chosen = [items[int(num)] for num in raw_order.split() if num.isdigit() and int(num) in items]

            if not chosen:
                print("Ничего из меню не выбрано.")
                continue

            total_price = sum(item["price"] for item in chosen)
            total_pizzas = sum(item["pizzas_count"] for item in chosen)

            data = load_data()
            robot = data["robot"]

            if total_pizzas > 0:
                if robot["dough"] < total_pizzas or robot["sauce"] < total_pizzas or robot["cheese"] < total_pizzas:
                    print(f"[Ошибка] Роботу не хватает ингредиентов для приготовления {total_pizzas} пиццы. Обратитесь к администратору!")
                    continue

            print("\n--- Ваш чек ---")
            for item in chosen:
                print(f"• {item['name']} — {item['price']} руб.")

            print(f"Итого к оплате: {total_price} руб.")
            l = input("Чем вы оплачиваете (картой или наличными): ").strip().lower()

            if l == "наличными":
                h = float(input("Введите сумму оплаты: "))
                if h >= total_price:
                    print(f"Сдача: {h - total_price} руб.")
                else:
                    print("У вас недостаточно денег для оплаты")
                    return
            elif l == "картой":
                print("Оплата картой прошла успешно!")
            else:
                print("Неизвестный способ оплаты.")

            print("---------------\n")

            free_tables = [str(i) for i, is_free in enumerate(data["tables"]) if i >= 1 and is_free]
            if not free_tables:
                print("К сожалению, сейчас все 25 столиков заняты. Пожалуйста, подойдите позже.")
                continue

            print("Свободные столики:", ", ".join(free_tables))

            while True:
                try:
                    table_num = int(input("Выберите номер столика (1-25): "))
                    if book_table(table_num):
                        if total_pizzas > 0:
                            data = load_data()
                            data["robot"]["dough"] -= total_pizzas
                            data["robot"]["sauce"] -= total_pizzas
                            data["robot"]["cheese"] -= total_pizzas
                            save_data(data)
                        break
                except ValueError:
                    print("Введите корректный номер столика (число от 1 до 25).")

        elif role == "админ":
            entered_pass = input("Введите пароль администратора: ")
            entered_hash = hashlib.sha256(entered_pass.encode("utf-8")).hexdigest()

            try:
                with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                    saved_data = json.load(f)

                if entered_hash == saved_data.get("admin_password"):
                    print("Доступ разрешён! Добро пожаловать в панель администратора.")
                    run_admin_panel()
                else:
                    print("Неверный пароль!")

            except FileNotFoundError:
                print(f"Файл конфигурации {CONFIG_PATH} не найден.")
            except json.JSONDecodeError:
                print("Ошибка чтения JSON в файле конфигурации.")

        else:
            print("Неизвестная роль. Введите 'гость', 'админ' или 'выход'.")


if __name__ == "__main__":
    main()