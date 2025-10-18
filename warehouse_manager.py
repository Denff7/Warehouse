from warehouse import Product


class WarehouseManager:
    def __init__(self):
        self.inventory = {}
        self._next_id = 1
        self.some: bool = False

    def add_product(self, name, quantity, price, description = None):
        product = Product(self._next_id, name, quantity, price, description)
        self.inventory[self._next_id] = product
        self._next_id += 2
        print(f"Додано товар: {product}")

    def update_product_quantity(self, product_id: int, change: int) -> bool:
        """
        Оновлює кількість товару за його ID.

        Args:
            product_id (int): ID товару, кількість якого потрібно оновити.
            change (int): Величина зміни кількості.

        Returns:
            bool: True, якщо кількість успішно оновлено; False, якщо товар не знайдено
                  або операція відвантаження неможлива.
        """
        if product_id in self.inventory:
            product = self.inventory[product_id]
            return product.update_quantity(change) # Делегуємо оновлення методу класу Product
        else:
            print(f"Помилка: Товар з ID {product_id} не знайдено.")
            return False

    def find_product_by_id(self, product_id):
        found_products = []

        # Спробуємо шукати за ID, якщо запит - число
        product_id = int(product_id)
        if product_id in self.inventory:
            found_products.append(self.inventory[product_id])

        return found_products

    def find_product_by_name(self, name) -> list:
        found_products = []
        for product in self.inventory.values():
            if name.lower() in product.name.lower():  # Пошук без урахування регістру
                found_products.append(product)

        return found_products

    def find_product(self, query: str):
        if query.isdigit():
            found_products = self.find_product_by_id(query)
        else:
            found_products = self.find_product_by_name(query)

        if found_products:
            print("Знайдені товари:")
            for p in found_products:
                print(p)
        else:
            print(f"Товар '{query}' не знайдено.")

    def generate_low_stock_report(self, threshold: int = 10) -> list[Product]:
        """
        Формує звіт про товари з низьким запасом (кількість менша за поріг).

        Args:
            threshold (int): Поріг кількості, нижче якого товар вважається дефіцитним.

        Returns:
            List[Product]: Список товарів з низьким запасом.
        """
        if not isinstance(threshold, int) or threshold < 0:
            raise ValueError("Поріг має бути невід'ємним цілим числом.")

        low_stock_items: list[Product] = [
            product for product in self.inventory.values()
            if product.quantity < threshold
        ]

        if low_stock_items:
            print(f"\n--- Звіт про товари з низьким запасом (менше {threshold} од.) ---")
            for product in low_stock_items:
                print(product)
            print("-----------------------------------------------------------")
        else:
            print(f"На складі немає товарів з низьким запасом (нижче {threshold} од.).")
        return low_stock_items


if __name__ == '__main__':
    manager = WarehouseManager()

    manager.add_product("Ліхтар", 20, 300)
    manager.find_product("л")
