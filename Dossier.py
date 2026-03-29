from Item import Item
import os
class Dossier(Item):
    def __init__(self, nom, path, creation, tailleMaximale=3000):
        super().__init__(nom, path, creation)
        self.tailleMaximale = tailleMaximale
        self.taille = 0
    
    def peutAjouter(self, tailleFichier):
        return self.taille + tailleFichier <= self.tailleMaximale
    
    def renommer(self, nom):
        ancien_path = os.path.join(self.path, self.nom)
        nouveau_path = os.path.join(self.path, nom)
        os.rename(ancien_path, nouveau_path)
        self.nom = nom
        
