from client_taches import ClientTaches

def menu():
    print("\n=== MENU ===")
    print("1. Ajouter une tâche")
    print("2. Lister les tâches")
    print("3. Supprimer une tâche")
    print("4. Changer statut")
    print("0. Quitter")

client = ClientTaches()

while True:
    menu()
    choice = input("Choix : ")

    if choice == "1":
        titre = input("Titre : ")
        desc = input("Description : ")
        print(client.ajouter(titre, desc))

    elif choice == "2":
        rep = client.lister()
        for t in rep["taches"]:
            print(f"[{t['id']}] {t['titre']} - {t['statut']} ({t['description']})")

    elif choice == "3":
        id = int(input("ID : "))
        print(client.supprimer(id))

    elif choice == "4":
        id = int(input("ID : "))
        st = input("Nouveau statut (TODO/DOING/DONE) : ")
        print(client.changer_statut(id, st))

    elif choice == "0":
        break
