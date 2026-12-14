nxensit = [
    ("Ardit" , 85),
    ("Reiz" , 95),
    ("Dua" , 78),
    ("Elira" , 92),

]

renditja = sorted(nxensit, key=lambda
nxenes: nxenes[1], reverse=True)

for emri, piket in renditja:
    print(emri, "-",piket, "pike")
