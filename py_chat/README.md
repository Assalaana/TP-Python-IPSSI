# py_chat · chat de groupe avec des sockets

Un serveur TCP (un thread par client) et un client texte, uniquement avec `socket` et `threading`.

## Lancer

Toujours le serveur d'abord, puis un client par terminal :

```
terminal 1 :  python serveur.py
terminal 2 :  python client.py
terminal 3 :  python client.py
```

Adresse : `127.0.0.1`, port `6000`.

## Fichiers

| fichier | rôle |
|---|---|
| `serveur.py` | accepte les clients, demande le pseudo, gère le menu, garde la conversation en mémoire |
| `client.py` | affiche les lignes du serveur jusqu'à une invite (` >`), puis envoie ce que l'on tape |

Pour quitter un client : Ctrl+C (ou Ctrl+D sous Linux et macOS).
