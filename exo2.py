users = [" alice ", "BOB", " charlie", "ALICE", " Eve", "DAN"]
#Créer une nouvelle liste vide utilisateurs_propres.
utilisateurs_propres = []
#Parcourir la liste : supprimer les espaces, mettre en minuscules.
for i in range(len(users)):
    users[i] = users[i].lower().strip()
print(users)

# Condition d'arret

index_eve = users.index("eve")
for i in range(len(users)):
    users = users[:index_eve] #slicing
print(users)

#Nouvelle liste sans doublon
utilisateurs_propres = list(dict.fromkeys(users))
print(utilisateurs_propres)