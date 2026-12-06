---
description: Le lecteur de carte d'accès, un bloc qui n'émet un signal redstone que lorsqu'on lui présente la bonne carte.
---

# Lecteur de Carte d'Accès

![Lecteur de Carte d'Accès](../../images/blocks/gui_card_reader.png){ .block-gui }

Le Lecteur de Carte d'Accès est un bloc orientable en pierre (dureté 3.5) possédant un état « alimenté ». Un clic droit avec une carte d'accès en main permet de le configurer ou de l'activer : si aucune contrainte n'est définie, la première carte de niveau présentée définit le niveau requis (le bloc ne s'activera alors qu'avec une carte de ce niveau ou supérieur), et une carte personnelle lie le bloc à cette carte précise (copies comprises, via un identifiant unique). Si une contrainte est déjà définie, présenter la bonne carte active le bloc pendant 60 ticks (3 secondes) : il émet alors un signal redstone de 15 sur tous les côtés (il peut se connecter à de la redstone). Un mauvais niveau ou une mauvaise carte affiche un message d'erreur. Ce bloc s'utilise avec les cartes d'accès, notamment dans des systèmes de contrôle d'accès complétés par le Clavier et le Piédestal.

## Obtention

Fabrication dans une table de craft (voir la recette ci-dessous).

## Utilisation

Un clic droit avec une carte d'accès en main : la première carte de niveau définit le niveau requis, une carte personnelle lie le bloc à cette carte, et présenter ensuite la bonne carte active le bloc pendant 3 secondes en émettant un signal redstone de 15, par exemple pour ouvrir une porte.

## Recette

<figure class="recette" markdown="span">
  ![Recette du Lecteur de Carte d'Accès](../../images/recipes/craft_card_reader.png)
  <figcaption>Recette du Lecteur de Carte d'Accès</figcaption>
</figure>

## Voir aussi

- [Cartes d'accès](../items/cartes-d-acces.md)
