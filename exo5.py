distances = [150, 230, 310, 80]
# Distance totale

distance_total = 0
for i in range(len(distances)):
    distance_total+=distances[i]
print(f"Distance totale : {distance_total} km")
#Calculer la consommation (8L/100km) au prix de 1,90 €/L.
def Consommation(distance):
    quantite_litre = (distance * 8) / 100
    prix_carburant = quantite_litre * 1.90
    return round(prix_carburant , 4)

print(f"Budget carburant : {Consommation(distance_total)} €")

# le chauffeur s'arrête 45 min tous les 400 km cumulés — calculer le nombre de pauses.
def Pause(distance):
    total_pauses = distance // 400 #// Renvoie la partie entiere et ignore la decimale
    return total_pauses
    
print(f"Pauses : {Pause(distance_total)} (atteinte à 400km)")