votes = {'Alice': 0, 'Bob': 0, 'Charlie': 0}
voters = set()

while True:
    voter_id = input("ID électeur : ")
    if voter_id == "fin":
        break
    if voter_id in voters:
        print("Déjà voté !")
    name = input("Nom du candidat : ")
    if name in votes:
        votes[name] += 1
    voters.add(voter_id)

winner = max(votes, key=votes.get)
print("Votes :", votes)
print("Gagnant :", winner)