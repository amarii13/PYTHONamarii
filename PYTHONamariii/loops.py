muajt = ["Janar", "Shkurt", "Mars", "Prill", "Maj", "Qershor",
         "Korrik", "Gusht", "Shtator", "Tetor", "Nentor", "Dhjetor"]

for muaji in muajt:

    print("\nMuaj:", muaji)

    if muaji == "Gusht":
        print("Gushti eshte muaji i pushimit.")
        continue

    pagesa = input("A e keni kryer pagesen (po/jo): ")

    if pagesa.lower() == "po":
        print("Pagesa per", muaji, "u regjistrua me sukses.")

    elif pagesa.lower() == "jo":
        print("Pagesa per", muaji, "nuk eshte kryer.")

    else:
        print("Pergjigje e pavlefshme.")
