import socket
import json
from gestionnaire import GestionnaireTaches

class ServeurTaches:
    def __init__(self, host="127.0.0.1", port=5000):
        self.host = host
        self.port = port
        self.gestionnaire = GestionnaireTaches()

    def demarrer(self):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.bind((self.host, self.port))
        s.listen(5)
        print("Serveur lancé sur", self.host, ":", self.port)

        while True:
            client, addr = s.accept()
            print("Client connecté:", addr)
            self.gerer_client(client)

    def envoyer(self, client, data):
        client.send((json.dumps(data) + "\n").encode())

    def recevoir(self, client):
        return json.loads(client.recv(4096).decode())

    def gerer_client(self, client):
        while True:
            try:
                req = self.recevoir(client)
            except:
                break

            action = req.get("action")

            if action == "add":
                t = self.gestionnaire.ajouter_tache(req["titre"], req["description"])
                self.envoyer(client, {"status": "ok", "id": t.id})

            elif action == "list":
                self.envoyer(client, {"status": "ok", "taches": self.gestionnaire.lister_taches()})

            elif action == "del":
                ok = self.gestionnaire.supprimer_tache(req["id"])
                self.envoyer(client, {"status": "ok" if ok else "error"})

            elif action == "statut":
                ok = self.gestionnaire.changer_statut(req["id"], req["statut"])
                self.envoyer(client, {"status": "ok" if ok else "error"})

        client.close()
