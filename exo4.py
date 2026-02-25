list_logs = ["user:admin:fail", "user:lucas:success", "user:admin:fail", "user:admin:fail",
"user:lucas:fail"]

dic = {}
blacklist = []

for logs in list_logs:
    _, nom, statut = logs.split(":")
    
    if statut == "fail":
        if nom not in dic:
            dic[nom] = 1
        else:
            dic[nom] += 1

for user in dic:
    if dic[user] >= 3:
        blacklist.append(user)

print("Fails :", dic)
print("Blacklist :", blacklist)