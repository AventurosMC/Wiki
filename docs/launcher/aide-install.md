---
description: Installez le launcher d'Aventuros, préparez Java 25, ajoutez votre compte et lancez le jeu.
---

# Installer et lancer le jeu

## Télécharger le launcher

Téléchargez le launcher sur [notre site](https://aventuros.fr/#download), ou directement avec [ce lien](https://aventuros.fr/download/v2/Aventuros%20launcher.jar). Placez le fichier à un endroit facile d'accès, par exemple sur votre bureau ou dans votre dossier de jeux. C'est ce fichier que vous ouvrirez chaque fois que vous voudrez jouer.

Le launcher est un fichier `.jar` : il faut donc que Java soit installé sur votre ordinateur pour pouvoir l'ouvrir. N'importe quelle version à partir de Java 8 suffit pour le démarrer, mais le launcher et le jeu ont besoin de **Java 25**. Si vous n'avez encore aucune version de Java, installez directement Java 25 depuis [Adoptium](https://adoptium.net/temurin/releases/?version=25){target="_blank" rel="noopener"}.

Double-cliquez ensuite sur le fichier et patientez pendant le chargement.

!!! note
    Lorsqu'une nouvelle version du launcher est disponible, il la télécharge et redémarre tout seul. Il n'est pas nécessaire de le retélécharger depuis le site.

## Premier démarrage : Java 25

Si le launcher a été ouvert avec une version de Java plus ancienne que Java 25, il vous propose de redémarrer avec une version compatible. Il recherche lui-même les installations de Java 25 (ou plus récentes) présentes sur votre ordinateur.

<figure markdown="span">
  ![Choix de l'installation de Java](../images/launcher/launcher_java.png)
  <figcaption>Choix de l'installation de Java</figcaption>
</figure>

Trois choix s'offrent à vous :

- **Redémarrer avec cette version** : utilise l'installation compatible trouvée sur votre ordinateur, sélectionnée dans la liste. Ce bouton n'apparaît que si une installation a été trouvée.
- **Sélectionner une installation…** : vous permet d'indiquer vous-même le dossier d'installation de Java 25.
- **Télécharger Java 25** : le launcher télécharge une version portable de Java 25 (environ 50 Mo), qui ne sera utilisée que par le launcher et le jeu. C'est l'option la plus simple si vous ne savez pas quoi choisir.

Ce choix est mémorisé : vous n'aurez pas à le refaire aux prochains lancements.

!!! tip
    Si vous installez plus tard Java 25 sur votre ordinateur et ouvrez le launcher avec, il vous proposera de supprimer la version portable téléchargée précédemment, pour libérer de l'espace disque.

En cas de problème à cette étape, consultez la page [Dépannage](depannage.md#java).

## Ajouter votre compte

Au premier lancement, le launcher vous demande d'ajouter un compte.

<figure markdown="span">
  ![Ajout d'un compte dans le launcher](../images/launcher/launcher_ajout_compte.png)
  <figcaption>Ajout d'un compte dans le launcher</figcaption>
</figure>

- **Compte Microsoft** : si vous possédez Minecraft (compte premium).
- **Compte Aventuros** : si vous n'avez pas de compte Minecraft premium. Vous jouez alors avec un pseudo et un mot de passe propres à Aventuros.

Tous les détails (création d'un compte, anciens joueurs en crack, récupération de votre progression, plusieurs comptes…) se trouvent sur la page [Les comptes](comptes.md).

## L'écran principal

Une fois votre compte ajouté, le launcher affiche son écran principal.

<figure markdown="span">
  ![Écran principal du launcher](../images/launcher/launcher_principal.png)
  <figcaption>Écran principal du launcher</figcaption>
</figure>

- En haut, des liens vers ce wiki, notre Discord, le site d'Aventuros, ainsi que vers les **Options**.
- En bas à gauche, le compte utilisé. Cliquez dessus pour changer de compte ou en ajouter un autre. Pour un compte Aventuros, le lien « Gérer mon compte » permet de modifier votre pseudo ou votre mot de passe.
- En bas à droite, le bouton **Jouer**.

### Les options

<figure markdown="span">
  ![Options du launcher](../images/launcher/launcher_options.png)
  <figcaption>Options du launcher</figcaption>
</figure>

- **Mémoire allouée** : la quantité de mémoire vive (RAM) réservée au jeu, de 1,5 Go à 4 Go. 2 Go sont recommandés. Avec une version 32 bits de Java, elle est limitée à 2 Go.
- **Répertoire du jeu** : le dossier où sont téléchargés les fichiers du jeu. Cochez « Utiliser le répertoire par défaut » pour utiliser l'emplacement par défaut :

    | Système | Répertoire par défaut |
    | --- | --- |
    | Windows | `%APPDATA%\.Aventuros v2` |
    | macOS | `~/Library/Application Support/Aventuros v2` |
    | Linux | `~/.Aventuros v2` |

Les options sont enregistrées lorsque vous fermez cette fenêtre.

## Lancer le jeu

Lorsque vous êtes prêt, cliquez sur **Jouer** (ou appuyez sur Entrée). Le launcher se connecte à votre compte, puis vérifie les fichiers du jeu et télécharge ceux qui manquent ou qui ont été mis à jour. Vous pouvez suivre l'avancement grâce au texte et à la barre de progression situés en bas de la fenêtre. Le premier lancement est plus long, car tous les fichiers du jeu doivent être téléchargés.

Une fois cette étape terminée, le jeu se lance. Laissez le launcher ouvert pendant que vous jouez : il vous préviendra si le jeu plante ou doit être relancé après une mise à jour.

!!! note
    Les mises à jour ne suppriment pas vos réglages et vos ajouts personnels : options du jeu, packs de ressources, shaders et captures d'écran sont conservés.

## Se connecter au serveur

Une fois le jeu lancé, vous pouvez ajuster ses paramètres avec le menu des options. Cliquez ensuite sur le bouton « Se connecter » pour rejoindre le serveur.

<figure markdown="span">
  ![Menu principal du jeu](../images/launcher/game_main_menu.png)
  <figcaption>Menu principal du jeu</figcaption>
</figure>
