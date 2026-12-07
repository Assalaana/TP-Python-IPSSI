"""Client du chat de groupe py_chat.

Le client ne connaît pas les règles du chat : il affiche les lignes
envoyées par le serveur jusqu'à une invite (ligne finissant par " >"),
puis lit une ligne au clavier et l'envoie au serveur.
"""

import socket

HOTE = "127.0.0.1"
PORT = 6000


def main():
    try:
        connexion = socket.create_connection((HOTE, PORT))
    except ConnectionRefusedError:
        print("Connexion refusée : le serveur n'est pas lancé.")
        return

    fichier = connexion.makefile("rw", encoding="utf-8", newline="\n")
    try:
        while True:
            ligne = fichier.readline()
            if ligne == "":
                print("Le serveur a fermé la connexion.")
                break
            ligne = ligne.rstrip("\r\n")

            if ligne.endswith(" >"):
                # Invite : on lit la réponse au clavier et on l'envoie.
                reponse = input(ligne + " ")
                fichier.write(reponse + "\n")
                fichier.flush()
            else:
                print(ligne)
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C, Ctrl+D (Linux/macOS) ou Ctrl+Z puis Entrée (Windows).
        print()
    except (ConnectionError, OSError):
        print("Connexion perdue avec le serveur.")
    finally:
        try:
            fichier.close()
        except OSError:
            pass
        connexion.close()


if __name__ == "__main__":
    main()
