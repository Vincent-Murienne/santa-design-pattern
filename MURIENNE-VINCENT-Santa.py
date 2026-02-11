class Commande:
    def __init__(self, facade):
        self.facade = facade

    def prepare(self, name, gift_type, message, transport):
        self.facade.main(name, gift_type, message, transport)

    def cancel(self):
        print("Commande annulée.")

class Fabrique:
    def main(self, name, gift_type, message, transport):
        # Factory
        gift = CreationCadeau.create_base(gift_type)

        # Decorator
        gift = CreationCadeau(gift)
        gift = Emballages(gift)
        gift = Rubans(gift)
        gift = Messages(gift, message)

        description_complete = gift.create_personalize()

        # Observer
        notification = Notification()
        notification.register(Lutin(name))
        notification.notify_all(description_complete)

        # Strategy
        if transport == "rennes":
            strategy = Rennes()
        elif transport == "traineau":
            strategy = Traîneau()
        elif transport == "drone":
            strategy = Drone()
        else:
            raise ValueError("Transport inconnu")

        livraison = Livraison(strategy)
        print(livraison.execute(transport))
        print("Commande terminée.\n")

class CreationCadeau:
    def __init__(self, gift):
        self.gift = gift

    @staticmethod
    def create_base(gift_type):
        if gift_type == "vêtement":
            return Vêtement()
        if gift_type == "jouet":
            return Jouet()
        raise ValueError("Unknown cadeu type")

    def create_personalize(self):
        return self.gift.__class__.__name__

# Factory
class Vêtement:
    def create_base(self):
        print(self.__class__.__name__, "est choisi")

class Jouet:
    def create_base(self):
        print(self.__class__.__name__, "est choisi")

# Decorator
class Emballages(CreationCadeau):
    def create_personalize(self):
        return self.gift.create_personalize() + " avec de l'emballage, "

class Rubans(CreationCadeau):
    def create_personalize(self):
        return self.gift.create_personalize() + "du ruban "

class Messages(CreationCadeau):
    def __init__(self, gift, message):
        super().__init__(gift)
        self.message = message

    def create_personalize(self):
        return self.gift.create_personalize() + f"avec comme message '{self.message}'."

# Observer
class Lutin:
    def __init__(self, name):
        self.name = name

    def notify(self, description):
        print(f"Le Lutin {self.name} prépare le cadeau : {description}")

class Notification:
    def __init__(self):
        self.observers = []

    def register(self, observer):
        self.observers.append(observer)

    def notify_all(self, description):
        for observer in self.observers:
            observer.notify(description)

# Strategy
class Livraison:
    def __init__(self, strategy):
        self.strategy = strategy

    def execute(self, transport):
        return self.strategy.select(transport)

class Rennes:
    def select(self, transport):
        return f"Par le mode de transport : {transport}"

class Traîneau:
    def select(self, transport):
        return f"Par le mode de transport : {transport}"

class Drone:
    def select(self, transport):
        return f"Par le mode de transport : {transport}"
    
# Test
fabrique = Fabrique()
commande = Commande(fabrique)
commandes = {
    1 : commande.prepare(name="Kévin", gift_type="jouet", message="Joyeux Noël", transport="drone"),
    2 : commande.prepare(name="Quentin", gift_type="vêtement", message="Profite bien", transport="rennes"),
}