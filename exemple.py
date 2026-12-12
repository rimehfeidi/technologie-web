
ch = 3
print(ch)

classe = "3a9"
print(f"La classe est {classe}")

if ch == 3:
    print("Le chiffre est trois.")
else:
    print("Le chiffre n'est pas trois.")

print("Fin du programme.")

if classe.startswith("3"):
    print("La classe commence par 3.")


class Person:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def greet(self):
        print(f"Bonjour, je m'appelle {self.nom} et j'ai {self.age} ans.")


personne = Person("Alice", 25)
personne.greet()


class Student(Person):
    def __init__(self, nom, age, student_id):
        super().__init__(nom, age)
        self.student_id = student_id

    def greet(self):
        print(f"Bonjour, je m'appelle {self.nom}, j'ai {self.age} ans et mon ID étudiant est {self.student_id}.")


etudiant = Student("Ahmed", 22, 123)
etudiant.greet()
