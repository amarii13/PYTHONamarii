piket = int(input("shkruaj piket e testit (0-100): "))

if piket >= 0 and piket <= 50:
    nota = 5
elif piket <= 60:
    nota = 6
elif piket <= 70:
    nota = 7
elif piket <= 80:
    nota = 8
elif piket <= 90:
    nota = 9
elif piket <= 100:
    nota = 10
else:
    print("piket duhet te jene nga 0 deri ne 100.")
    nota = None   
