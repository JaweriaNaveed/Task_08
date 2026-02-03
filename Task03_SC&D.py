### FACTORY MODULE (ProductFactory.py or inside Controller)

class ProductFactory:
    """A factory class to create different types of products."""

    def create_product(self, product_type, name, price, **kwargs):
        product_type = product_type.lower()
        if product_type == 'electronic':
            return ElectronicProduct(name, price, **kwargs)
        elif product_type == 'book':
            return BookProduct(name, price, **kwargs)
        else:
            raise ValueError(f"Unknown product type: {product_type}")
        

### MODEL MODULE (ProductModel.py)

class Product:
    """Base Model class for all products."""
    def __init__(self, name, price):
        self.name = name
        self.price = float(price)

    def get_details(self):
        return f"Name: {self.name}, Price: ${self.price:.2f}"

class ElectronicProduct(Product):
    """Specific Model for electronic products, inheriting from Product."""
    def __init__(self, name, price, warranty_months):
        super().__init__(name, price)
        self.warranty_months = int(warranty_months)

    def get_details(self):
        # Overrides the base method to add specific detail
        base_details = super().get_details()
        return f"{base_details}, Type: Electronic, Warranty: {self.warranty_months} months"

class BookProduct(Product):
    """Specific Model for books, inheriting from Product."""
    def __init__(self, name, price, author):
        super().__init__(name, price)
        self.author = author

    def get_details(self):
        # Overrides the base method to add specific detail
        base_details = super().get_details()
        return f"{base_details}, Type: Book, Author: {self.author}"
    

### VIEW MODULE (ProductView.py)

class ProductView:
    """Handles all input and output operations."""

    def display_products(self, products):
        """Displays a list of product details."""
        print("\n--- Product Catalog ---")
        if not products:
            print("The catalog is currently empty.")
            return

        for i, product in enumerate(products, 1):
            # The View calls the Model's method to get formatted data
            print(f"[{i}] {product.get_details()}")
        print("-----------------------")

    def get_new_product_input(self):
        """Prompts the user for details for a new product."""
        print("\n--- Enter New Product Details ---")
        product_type = input("Enter Product Type (Electronic/Book): ").strip()
        name = input("Enter Name: ").strip()
        price = input("Enter Price: ").strip()

        # Gather specific details based on type
        extra_details = {}
        if product_type.lower() == 'electronic':
            extra_details['warranty_months'] = input("Enter Warranty (months): ").strip()
        elif product_type.lower() == 'book':
            extra_details['author'] = input("Enter Author: ").strip()

        return product_type, name, price, extra_details

    def display_message(self, message):
        """Displays a generic message to the user."""
        print(f"\n[INFO] {message}")


### CONTROLLER MODULE (ProductController.py)

# Assuming ProductFactory, Model classes, and ProductView are imported

class ProductController:
    """Processes input, updates the Model, and refreshes the View."""
    def __init__(self):
        self.products = []  # Model data storage (list of Product objects)
        self.view = ProductView()
        self.factory = ProductFactory() # INSTANTIATE THE FACTORY

    def run(self):
        """Main application loop."""
        while True:
            self.view.display_message("Current Products")
            self.view.display_products(self.products)

            print("\nOptions: (1) Add Product, (2) Exit")
            choice = input("Enter choice: ").strip()

            if choice == '1':
                self.add_product_action()
            elif choice == '2':
                self.view.display_message("Exiting Application. Goodbye!")
                break
            else:
                self.view.display_message("Invalid choice. Please try again.")

    def add_product_action(self):
        """Handles the logic for adding a new product."""
        try:
            # 1. Process Input (from View)
            product_type, name, price, extra_details = self.view.get_new_product_input()

            # 2. Update Model (using the Factory Pattern)
            # The Controller uses the Factory to get the correct object.
            new_product = self.factory.create_product(product_type, name, price, **extra_details)

            self.products.append(new_product)

            # 3. Refresh View (Display success message)
            self.view.display_message(f"Product '{name}' added successfully.")

        except ValueError as e:
            # Refresh View (Display error message)
            self.view.display_message(f"ERROR: {e}")
        except Exception as e:
            self.view.display_message(f"An unexpected error occurred: {e}")

# --- Application Entry Point ---
# If you run this file, it starts the application
if __name__ == "__main__":
    controller = ProductController()
    controller.run()