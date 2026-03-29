from Item import Item
import os
class Fichier(Item):
    def __init__(self, nom, path, creation, taille):
        super().__init__(nom, path, creation)
        self.taille = taille
        self.dossier_parent = None
