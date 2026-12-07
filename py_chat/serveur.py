"""Serveur du chat de groupe py_chat.

Accepte plusieurs clients (un thread par client), demande le pseudo,
gère le menu et garde la conversation en mémoire.
"""

import socket
import threading
from datetime import datetime

HOTE = "127.0.0.1"
PORT = 6000

MENU = "1 : écrire un message   2 : voir la conversation >"

# Conversation partagée par tous les threads, protégée par un verrou.
conversation = []
verrou = threading.Lock()


def ajouter(ligne):
    """Ajoute une ligne à la conversation et l'affiche dans le terminal du serveur."""
    with verrou:
        conversation.append(ligne)
    print(ligne, flush=True)


def envoyer(fichier, *lignes):
    """Envoie une ou plusieurs lignes au client."""
    for ligne in lignes:
        fichier.write(ligne + "\n")
    fichier.flush()


def recevoir(fichier):
    """Lit une ligne envoyée par le client. Renvoie None si la connexion est fermée."""
    ligne = fichier.readline()
    if ligne == "":
        return None
    return ligne.rstrip("\r\n")


def demander_pseudo(fichier):
    """Demande un pseudo jusqu'à en obtenir un non vide. Renvoie None si le client part."""
    envoyer(fichier, "Choisissez un pseudo >")
    while True:
        pseudo = recevoir(fichier)
        if pseudo is None:
            return None
        pseudo = pseudo.strip()
        if pseudo:
            return pseudo
        envoyer(fichier, "Pseudo invalide.", "Choisissez un pseudo >")


def ecrire_message(fichier, pseudo):
    """Choix 1 : demande un message et l'ajoute à la conversation. Renvoie False si le client part."""
    envoyer(fichier, "Votre message >")
    message = recevoir(fichier)
    if message is None:
        return False
    # Aucune ligne de la conversation ne doit ressembler à une invite.
    message = message.strip().rstrip(" >")
    if not message:
        envoyer(fichier, "Message vide.", MENU)
        return True
    heure = datetime.now().strftime("%H:%M")
    ajouter(f"[{heure}] {pseudo} : {message}")
    envoyer(fichier, "Message envoyé.", MENU)
    return True


def voir_conversation(fichier):
    """Choix 2 : envoie toute la conversation."""
    with verrou:
        copie = list(conversation)
    envoyer(fichier, "--- conversation ---")
    if copie:
        envoyer(fichier, *copie)
    else:
        envoyer(fichier, "(vide)")
    envoyer(fichier, "--- fin ---", MENU)


def gerer_client(connexion):
    """Dialogue complet avec un client, exécuté dans son propre thread."""
    pseudo = None
    fichier = connexion.makefile("rw", encoding="utf-8", newline="\n")
    try:
        pseudo = demander_pseudo(fichier)
        if pseudo is None:
            return
        ajouter(f"*** {pseudo} s'est connecté(e)")
        envoyer(fichier, f"Bienvenue {pseudo} !", MENU)

        while True:
            choix = recevoir(fichier)
            if choix is None:
                break
            choix = choix.strip()
            if choix == "1":
                if not ecrire_message(fichier, pseudo):
                    break
            elif choix == "2":
                voir_conversation(fichier)
            else:
                envoyer(fichier, "Choix invalide.", MENU)
    except (ConnectionError, OSError):
        # Connexion coupée brutalement : on traite comme un départ.
        pass
    finally:
        if pseudo is not None:
            ajouter(f"*** {pseudo} s'est déconnecté(e)")
        try:
            fichier.close()
        except OSError:
            pass
        connexion.close()


def main():
    serveur = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serveur.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    serveur.bind((HOTE, PORT))
    serveur.listen()
    print(f"Serveur en écoute sur {HOTE}:{PORT}", flush=True)

    try:
        while True:
            connexion, _adresse = serveur.accept()
            threading.Thread(target=gerer_client, args=(connexion,), daemon=True).start()
    except KeyboardInterrupt:
        print("\nArrêt du serveur.")
    finally:
        serveur.close()


if __name__ == "__main__":
    main()
