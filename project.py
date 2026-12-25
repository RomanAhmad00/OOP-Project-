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


# Main Program
def main():

    print("====================================")
    print("   ONLINE FOOD DELIVERY SYSTEM")
    print("      ORDER MANAGEMENT")
    print("====================================")

    customer_name = input("Enter Customer Name: ")

    order = Order(101, customer_name)

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. View Food Menu")
        print("2. Add Food to Order")
        print("3. View Order")
        print("4. Calculate Total Bill")
        print("5. Confirm Order")
        print("6. Update Order Status")
        print("7. Track Order")
        print("8. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            show_menu()

        elif choice == "2":

            show_menu()

            try:
                food_id = int(input("Enter Food ID: "))
                quantity = int(input("Enter Quantity: "))

                selected_food = None

                for food in menu:
                    if food.food_id == food_id:
                        selected_food = food
                        break

                if selected_food:
                    order.add_item(selected_food, quantity)
                else:
                    print("Invalid Food ID!")

            except ValueError:
                print("Please enter valid numbers!")

        elif choice == "3":

            order.show_order()

        elif choice == "4":

            print(
                "Total Bill: Rs.",
                order.calculate_total()
            )

        elif choice == "5":

            order.confirm_order()

        elif choice == "6":

            print("\nAvailable Statuses:")
            print("Pending")
            print("Confirmed")
            print("Preparing")
            print("Out for Delivery")
            print("Delivered")

            status = input("Enter New Order Status: ")

            order.update_status(status)

        elif choice == "7":

            print("\n========== ORDER TRACKING ==========")
            print("Order ID:", order.order_id)
            print("Current Status:", order.get_status())

        elif choice == "8":

            print("\nThank you for using our system!")
            break

        else:

            print("Invalid choice! Please try again.")


# Program Execution
if __name__ == "__main__":
    main()

