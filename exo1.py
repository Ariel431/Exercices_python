# Énoncé
# Programmer le système de filtrage à l'entrée d'un club.
# Consignes
# 1. Demander l'âge (entier) et le statut de membre (booléen).
# 2. Si l'âge < 18 : Afficher "Accès refusé".
# 3. Si l'âge est entre 18 et 21 (exclu) ET n'est pas membre : Afficher "Accès autorisé, bracelet ROUGE"
# 4. Si l'âge >= 21 OU s'il est membre (et a au moins 18 ans) : Afficher "Accès total, bracelet VERT"

user_age = int(input("Veuillez entrer votre âge : "))
is_member = input("Statut de membre oui/non : ")

if user_age < 18:
    result = "Accès refusé"
elif user_age < 21 and is_member == "non":
    result = "bracelet ROUGE"
elif user_age >= 21 or (is_member == "oui" and user_age >= 18):
    result = "bracelet VERT"
else:
    result = "Âge mal donné ou mauvais statut de membre"

# Récapitulatif
print("Âge Membre Résultat")
print(f"{user_age} ans {is_member} {result}")
