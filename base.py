class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def __str__(self):
        return f"{self.nom} ({self.age} ans)"
    
p1 = Personne("Alice", 30)

print(p1) 

