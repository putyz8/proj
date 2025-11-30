import socket
import json

class ClientTaches:
    def __init__(self, host="127.0.0.1", port=5000):
        self.host = host
        self.port = port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect((host, port))

    def envoyer(self, data):
        self.sock.send((json.dumps(data) + "\n").encode())

    def recevoir(self):
        return json.loads(self.sock.recv(4096).decode())

    def ajouter(self, titre, description):
        self.envoyer({"action": "add", "titre": titre, "description": description})
        return self.recevoir()

    def lister(self):
        self.envoyer({"action": "list"})
        return self.recevoir()

    def supprimer(self, id):
        self.envoyer({"action": "del", "id": id})
        return self.recevoir()

    def changer_statut(self, id, statut):
        self.envoyer({"action": "statut", "id": id, "statut": statut})
        return self.recevoir()
