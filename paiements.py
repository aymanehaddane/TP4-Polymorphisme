from abc import ABC, abstractmethod

class Paiement(ABC):
    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self._montant = float(montant)

    @abstractmethod
    def payer(self):
        pass

class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        if not numero.isascii() or not numero.isdigit() or len(numero) != 16:
            raise ValueError("Numéro de carte invalide.")
        total = 0
        for i, chiffre in enumerate(numero[::-1]):
            n = int(chiffre)
            if i % 2 == 1:
                n *= 2
                if n > 9:
                    n -= 9
            total += n
        if total % 10 != 0:
            raise ValueError("Numéro de carte invalide.")
        if not cvv.isdigit() or len(cvv) != 3:
            raise ValueError("CVV invalide.")
        self._numero = numero
        self._cvv = cvv

    def payer(self):
        return f"Paiement par carte bancaire : {self._montant:.2f} € confirmé."

class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        if "@" not in email or not token:
            raise ValueError("Informations PayPal invalides.")
        self._email = email
        self._token = token

    def payer(self):
        return f"Paiement par PayPal : {self._montant:.2f} € confirmé."

class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        if not wallet_id or not reseau:
            raise ValueError("Informations crypto invalides.")
        self._wallet_id = wallet_id
        self._reseau = reseau

    def payer(self):
        return f"Paiement par Crypto ({self._reseau}) : {self._montant:.2f} € confirmé."

def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())

if __name__ == "__main__":
    paiements = [
        CarteBancaire(100, "4242424242424242", "123"),
        CarteBancaire(200, "5555555555554444", "456"),
        PayPal(50, "ali@example.com", "test1"),
        PayPal(80, "sara@example.com", "test2"),
        Crypto(150, "wallet_demo1", "BTC"),
        Crypto(300, "wallet_demo2", "ETH")
    ]
    traiter_paiements(paiements)
