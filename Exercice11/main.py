## Écrivez votre code ici !
class BankAccount:
    def __init__(self, account_holder, balance=0.0):
        self.account_holder = account_holder
        self.balance = float(balance)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Dépôt de {amount} effectué. Nouveau solde: {self.balance}")
        else:
            print("Le montant du dépôt doit être positif.")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print(f"Retrait de {amount} effectué. Nouveau solde: {self.balance}")
        else:
            print("Montant invalide ou solde insuffisant.")

    def display_balance(self):
        print(f"Titulaire: {self.account_holder}, Solde: {self.balance}")


# Exemple d'utilisation
if __name__ == "__main__":
    compte = BankAccount("Michael Lardeux", 1500.0)
    compte.display_balance()
    compte.deposit(500.0)
    compte.withdraw(200.0)
    compte.withdraw(2000.0)  # Test solde insuffisant
    compte.deposit(-100.0)   # Test dépôt négatif
