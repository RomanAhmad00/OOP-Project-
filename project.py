class Food:
    def __init__(self, food_id, name, price):
        self.food_id = food_id
        self.name = name
        self.price = price


class OrderItem:
    def __init__(self, food, quantity):
        self.food = food
        self.quantity = quantity

    def calculate_subtotal(self):
        return self.food.price * self.quantity


class Order:
    def __init__(self, order_id, customer_name):
        self.order_id = order_id
        self.customer_name = customer_name
        self.__items = []
        self.__status = "Pending"

    def add_item(self, food, quantity):

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            return

        item = OrderItem(food, quantity)
        self.__items.append(item)

        print(food.name, "added successfully!")

    def calculate_total(self):
        total = 0

        for item in self.__items:
            total += item.calculate_subtotal()

        return total

    def show_order(self):

        print("\n========== ORDER DETAILS ==========")
        print("Order ID:", self.order_id)
        print("Customer Name:", self.customer_name)

        if not self.__items:
            print("Your order is empty!")
            return

        print("\nOrdered Items:")

        for item in self.__items:
            print(
                item.food.name,
                "x", item.quantity,
                "= Rs.", item.calculate_subtotal()
            )

        print("-----------------------------------")
        print("Total Bill: Rs.", self.calculate_total())
        print("Order Status:", self.__status)

    def confirm_order(self):

        if not self.__items:
            print("Cannot confirm an empty order!")
            return

        self.__status = "Confirmed"
        print("Your order has been confirmed successfully!")

    def update_status(self, new_status):

        valid_statuses = [
            "Pending",
            "Confirmed",
            "Preparing",
            "Out for Delivery",
            "Delivered"
        ]

        if new_status in valid_statuses:
            self.__status = new_status
            print("Order status updated successfully!")
        else:
            print("Invalid order status!")

    def get_status(self):
        return self.__status


# Available Food Items
menu = [
    Food(1, "Chicken Burger", 300),
    Food(2, "Pizza", 1200),
    Food(3, "Zinger Burger", 450),
    Food(4, "Sandwich", 250),
    Food(5, "Fries", 200)
]


# Display Food Menu
def show_menu():

    print("\n========== FOOD MENU ==========")

    for food in menu:
        print(
            food.food_id,
            food.name,
            "- Rs.",
            food.price
        )


