from abc import ABC, abstractmethod
import re

class Paiement(ABC):
    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self._montant = float(montant)

    @abstractmethod
    def payer(self):
        pass

def numero_carte_valide(numero):
    chiffres = re.sub(r"\s+", "", str(numero))
    if not chiffres.isdigit() or not 12 <= len(chiffres) <= 19:
        return False
    total = 0
    for index, caractere in enumerate(chiffres[::-1]):
        chiffre = int(caractere)
        if index % 2 == 1:
            chiffre *= 2
            if chiffre > 9:
                chiffre -= 9
        total += chiffre
    return total % 10 == 0

class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        if not numero_carte_valide(numero):
            raise ValueError("Numéro de carte invalide (contrôle Luhn).")
        if not str(cvv).isdigit() or len(str(cvv)) not in (3, 4):
            raise ValueError("Le CVV doit contenir 3 ou 4 chiffres.")
        self._numero = re.sub(r"\s+", "", str(numero))
        self._cvv = str(cvv)

    def payer(self):
        return f"Paiement par carte bancaire confirmé : {self._montant:.2f} €."

class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email or ""):
            raise ValueError("Adresse e-mail invalide.")
        if not token:
            raise ValueError("Le token API est obligatoire.")
        self._email = email
        self._token = token

    def payer(self):
        return f"Paiement PayPal confirmé pour {self._email} : {self._montant:.2f} €."

class Crypto(Paiement):
    RESEAUX_AUTORISES = {"BTC", "ETH"}

    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        if not wallet_id:
            raise ValueError("L'identifiant du portefeuille est obligatoire.")
        reseau = reseau.upper()
        if reseau not in self.RESEAUX_AUTORISES:
            raise ValueError("Réseau non pris en charge (BTC ou ETH).")
        self._wallet_id = wallet_id
        self._reseau = reseau

    def payer(self):
        return f"Paiement Crypto ({self._reseau}) confirmé : {self._montant:.2f} €."

def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())

if __name__ == "__main__":
    # Données fictives : aucune transaction réelle n'est effectuée.
    paiements = [
        CarteBancaire(120, "4111111111111111", "123"),
        CarteBancaire(75, "4012888888881881", "456"),
        PayPal(45, "alice@example.com", "TOKEN_DEMO_ALICE"),
        PayPal(80, "bob@example.com", "TOKEN_DEMO_BOB"),
        Crypto(30, "wallet_demo_001", "BTC"),
        Crypto(60, "wallet_demo_002", "ETH"),
    ]
    traiter_paiements(paiements)
