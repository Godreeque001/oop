class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self._storage = storage  

    def call(self, number):
        print(f"Calling {number} from {self.brand} {self.model}...")

    def get_storage(self):
        return self._storage

    def set_storage(self, storage):
        if storage > 0:
            self._storage = storage
        else:
            print("Invalid storage size.")

class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)
        self.gpu = gpu

    def play_game(self, game):
        print(f"Playing {game} on {self.brand} {self.model} with {self.gpu} GPU!")


if __name__ == "__main__":
    phone = Smartphone("Samsung", "Galaxy S21", 128)
    phone.call("123-456-7890")
    print("Storage:", phone.get_storage())

    gaming_phone = GamingSmartphone("Infinix", "ROG Phone 5", 256, "Adreno 660")
    gaming_phone.play_game("PUBG Mobile")
    print("Gaming Phone Storage:", gaming_phone.get_storage())
