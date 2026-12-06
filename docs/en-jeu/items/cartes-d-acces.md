---
description: Cartes d'accès de niveau 1 à 5 et carte personnelle, utilisées sur les contrôles d'accès.
---

# Carte d'Accès

<div class="icon-gallery" markdown>
![Carte d'Accès de Niveau 1](../../images/items/access_card_lv1.png){ .item-icon }
![Carte d'Accès de Niveau 2](../../images/items/access_card_lv2.png){ .item-icon }
![Carte d'Accès de Niveau 3](../../images/items/access_card_lv3.png){ .item-icon }
![Carte d'Accès de Niveau 4](../../images/items/access_card_lv4.png){ .item-icon }
![Carte d'Accès de Niveau 5](../../images/items/access_card_lv5.png){ .item-icon }
![Carte d'Accès Personnelle](../../images/items/access_card_personal.png){ .item-icon }
</div>

La carte d'accès est un item non stackable (une par pile) existant en 6 variantes : cinq cartes de niveau, de 1 à 5, et une carte personnelle.

## Obtention

Chaque variante de carte d'accès se fabrique à l'établi (voir la recette ci-dessous) : les cartes de niveau s'obtiennent avec des lingots de fer et une teinture dont la couleur détermine le niveau, et la carte personnelle avec des lingots de fer et du papier.

## Utilisation

Utilisez une carte d'accès (clic droit) sur un bloc [contrôle d'accès](../blocs/controle-d-acces.md) éteint pour l'activer.
Une carte de niveau N ouvre un contrôle dont le niveau requis est inférieur ou égal à N ; utilisée sur un contrôle non encore configuré, elle en définit le niveau requis.
La carte personnelle est liée à un identifiant unique (enregistré dans l'item) : la première utilisation sur un contrôle non configuré lie ce contrôle à la carte, et seules les cartes portant le même identifiant peuvent ensuite l'ouvrir.
Tant qu'il est activé, le contrôle d'accès émet un signal de redstone de puissance 15 pendant 3 secondes.

## Recette

<figure class="recette" markdown="span">
  ![Recette de la Carte d'Accès](../../images/recipes/craft_access_card.png)
  <figcaption>Recette de la Carte d'Accès</figcaption>
</figure>

La recette (deux rangées : lingots de fer au-dessus, teinture ou papier en dessous) produit la variante de carte correspondant à la teinture utilisée, ou la carte personnelle avec du papier.

## Voir aussi

- [Contrôle d'accès](../blocs/controle-d-acces.md)
