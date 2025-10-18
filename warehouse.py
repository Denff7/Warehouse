class Product:
    """
    Представляє один товар на складі з його характеристиками.
    """
    def __init__(self, product_id: int, name: str, quantity: int, price: float | int, description: str | None = None):
        """
        Ініціалізує новий об'єкт Product.

        Args:
            product_id (int): Унікальний ідентифікатор товару.
            name (str): Назва товару.
            quantity (int): Кількість товару на складі.
            price (float): Ціна однієї одиниці товару.
        """
        if not isinstance(product_id, int) or product_id <= 0:
            raise ValueError("ID товару має бути додатнім цілим числом.")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва товару не може бути пустою.")
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Кількість товару має бути невід'ємним цілим числом.")
        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("Ціна товару має бути невід'ємним числом.")

        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.price = price
        self.description = description

    def __str__(self):
        return f"Назва: {self.name}, к-сть: {self.quantity}, ціна: {self.price} грн."

    def __repr__(self):
        return f"<(Системна інформація) Назва: {self.name}, ID: {self.product_id}>"

    def update_quantity(self, change: int):
        """
        Оновлює кількість товару на складі.
        :param change: Величина зміни кількості (додатнє для надходження, від'ємне для відвантаження).
        """
        if not isinstance(change, int):
            print("Ви передали не число")
            return False

        if self.quantity + change >= 0:
            self.quantity += change
            print(f"Кількість '{self.name}' оновлено. Поточна кількість: {self.quantity}")
            return True
        else:
            print(f"Помилка: Недостатньо товару '{self.name}' на складі для відвантаження {abs(change)} одиниць.")
            return False


inventory: dict[int, Product] = {}
next_id: int = 1


def add_product(name: str, quantity: int, price: int | float, description: str | None = None):
    global next_id
    product = Product(next_id, name, quantity, price, description)
    inventory[next_id] = product
    next_id += 1
    print(f"Додано товар: {product}")


def find_product(query):
    found_products = []
    if query.isdigit():
        # Спробуємо шукати за ID, якщо запит - число
        product_id = int(query)
        if product_id in inventory:
            found_products.append(inventory[product_id])
    else:
        # Якщо не число, шукаємо за назвою (лінійний пошук)
        for product in inventory.values():
            if query.lower() in product.name.lower(): # Пошук без урахування регістру
                found_products.append(product)

    if found_products:
        print("Знайдені товари:")
        for p in found_products:
            print(p)
    else:
        print(f"Товар '{query}' не знайдено.")


def list_all_products():
    if not inventory:
        print("Склад порожній.")
        return

    products_list = list(inventory.values())
    print("\n--- Всі товари на складі (відсортовано за назвою) ---")
    for product in products_list:
        print(product)
    print("--------------------------------------------------")


if __name__ == '__main__':
    add_product("Стіл", 6, 800)
    add_product("Парта", 10, 1000)
    list_all_products()
