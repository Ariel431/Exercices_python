stock = ["Zelda", "Mario", "Elden Ring"]
#Ajouter "Halo" à la fin.
stock.append("Halo")
#Insérer "Cyberpunk" en deuxième position
stock.insert(1, "Cyberpunk")
#Supprimer le jeu situé à l'index 3
del stock[3]
#Trier la liste par ordre alphabétique.
stock.sort()
print(stock)
#['Cyberpunk', 'Halo', 'Mario', 'Zelda']
