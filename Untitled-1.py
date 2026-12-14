cles = ["Nom", "Age", "Ville", "Filière"]
etudiant = dict.fromkeys(cles, "Non renseigné")

etudiant["Nom"] = input("Donner le nom de l'étudiant : ")
etudiant["Age"] = int(input("Donner l'âge de l'étudiant : "))

print(etudiant)