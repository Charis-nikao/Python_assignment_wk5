# Parent class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.__storage = storage  # Encapsulation: private attribute

    def get_info(self):
        return f"{self.brand} {self.model} with {self.__storage}GB storage."

    def install_app(self, app_name):
        print(f"Installing {app_name}... 📲")

    def get_storage(self):
        return self.__storage

    def set_storage(self, new_storage):
        if new_storage > self.__storage:
            self.__storage = new_storage
            print(f"Storage upgraded to {self.__storage}GB! 🚀")
        else:
            print("New storage must be larger than current storage.")


# Child class inheriting from Smartphone
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)
        self.gpu = gpu

    # Polymorphism: Overriding get_info()
    def get_info(self):
        return f"{self.brand} {self.model} (Gaming Edition 🎮) with {self.gpu} GPU and {self.get_storage()}GB storage."

    def boost_mode(self):
        print(f"Boost mode activated! {self.gpu} GPU is running at max speed! ⚡")


# Creating objects
phone1 = Smartphone("Apple", "iPhone 15", 256)
gaming_phone = GamingPhone("Asus", "ROG Phone 7", 512, "Adreno 740")

# Using methods
print(phone1.get_info())
phone1.install_app("Instagram")
phone1.set_storage(512)
print(phone1.get_info())

print("\n--- Gaming Phone ---")
print(gaming_phone.get_info())
gaming_phone.install_app("Genshin Impact")
gaming_phone.boost_mode()
