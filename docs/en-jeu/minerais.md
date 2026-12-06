---
description: Les minerais personnalisés que vous trouverez sur le serveur.
---

# Les Minerais

Quatre minerais personnalisés sont disponibles : l'**Electronium**, l'**Aventurium**, le **Bedrockium** et le **Galactium**. Ces minerais ne peuvent être trouvés qu'en monde minage, accessible depuis le lobby du serveur faction, ou avec la commande `/minage`. Leur génération est détaillée dans la section « Génération des mondes » ci-dessous.

## L'Electronium

![Minerai d'Electronium](../images/blocks/gui_electronium_ore.png){ .block-gui }
Il se génère dans l'**overworld** ; les couches concernées sont indiquées dans la section « Génération des mondes ». Il ne peut être miné qu'avec une pioche en Diamant ou un niveau supérieur.

## L'Aventurium

![Minerai d'Aventurium](../images/blocks/gui_aventurium_ore.png){ .block-gui }
Il se génère également dans l'**overworld** ; voir la section « Génération des mondes » pour les couches. Vous devez disposer d'une pioche en Electronium ou un niveau supérieur pour le miner.

## Le Bedrockium

![Minerai de Bedrockium](../images/blocks/gui_bedrockium_ore.png){ .block-gui }
Il se génère aussi dans l'**overworld** ; voir la section « Génération des mondes » pour les couches. Vous devez disposer d'une pioche en Aventurium pour le miner.

## Le Galactium

![Minerai de Galactium](../images/blocks/gui_galactium_ore.png){ .block-gui }
Il se génère pour sa part dans le **nether** ; voir la section « Génération des mondes » pour les couches. Vous devez disposer d'une pioche en Fer ou un niveau supérieur pour le miner.

## Génération des mondes

![Minerai d'Aventurium](../images/blocks/gui_aventurium_ore.png){ .block-gui }
Chaque monde du serveur a ses propres règles de génération, appliquées à chaque génération de chunk. Les minerais personnalisés décrits ci-dessus ne se trouvent que dans le **monde minage**, accessible depuis le lobby du serveur faction ou avec la commande `/minage` (voir [les commandes](commandes.md)).

### Le monde minage

Le serveur compte deux mondes dédiés : le **monde minage** (environnement normal) et **son nether**. En monde minage, le cycle du jour et la météo sont désactivés et l'heure est fixée à midi. Une structure d'accueil est collée au spawn du monde minage. En monde minage, les dégâts entre joueurs sont annulés, sauf pour les joueurs déclarés attaquables.

#### Les veines de minerais

Dans le monde minage, la **lave** présente entre les couches 1 et 10 est remplacée par de l'air, puis des veines de minerais sont générées **dans la stone** :

| Minerai | Couches | Taille maximale d'une veine | Veines par chunk |
| ------- | ------- | --------------------------- | ---------------- |
| Bedrockium | 1 à 5 | 2 blocs | environ 1 chunk sur 4 |
| Aventurium | 1 à 8 | 3 blocs | environ 1 chunk sur 3 |
| Electronium | 1 à 12 | 5 blocs | environ 1 chunk sur 2 |

Dans le **nether du monde minage**, des veines de **Galactium** sont générées **dans le netherrack**, entre les couches **20 et 108** : de **4 à 8 veines par chunk**, de **4 blocs maximum** chacune.

#### Les arbres fossiles

En monde minage, environ **1 chunk sur 60** contient un **arbre fossile** enterré sous la surface, dans la stone : un tronc couché fait de blocs de bois fossile et de feuilles fossiles, parfois remplacées à 50 % par du minerai de charbon.

### Le monde faction

Dans l'overworld du monde faction, la végétation est enrichie :

- Des **troncs couchés au sol** (arbres tombés) apparaissent sur l'herbe et la terre : environ 0,3 % des colonnes en forêt de bouleaux et en forêt (troncs de 3 à 5 blocs), et jusqu'à 0,5 % en jungle et en taïga (troncs de 5 à 8 blocs).
- De la **lavande** pousse dans le biome **Lavender Field**, sur l'herbe et la terre.
- De l'**aventurinum** (une plante personnalisée) pousse sur l'herbe et la terre dans les biomes de forêt, plaines, collines, savane, marais et taïga : environ 1 % des chunks en contiennent, avec au maximum 1 plante par chunk.

## La fonte des minerais

Les minerais d'Electronium, d'Aventurium et de Bedrockium se minent en blocs de minerai, puis se fondent dans un **fourneau** :

| Minerai | Produit de la fonte | XP obtenue |
| ------- | ------------------- | ---------- |
| Minerai d'Electronium | ![Electronium](../images/items/electronium_item.png){ .item-icon } Electronium | 1,19 |
| Minerai d'Aventurium | ![Aventurium](../images/items/aventurium_item.png){ .item-icon } Aventurium | 1,4 |
| Minerai de Bedrockium | ![Fragment de Bedrockium](../images/items/bedrockium_fragment.png){ .item-icon } Fragment de Bedrockium | 1,75 |

Le minerai de Galactium ne se fond pas : il lâche directement **2 à 3 Pépites de Galactium** (davantage avec l'enchantement Fortune) et rapporte entre 2 et 5 points d'expérience. 9 pépites se recombinent en 1 Galactium.

<figure class="recette" markdown="span">
  ![Recette du Galactium](../images/recipes/craft_galactium.png)
  <figcaption>Recette du Galactium (depuis 9 pépites)</figcaption>
</figure>
<figure class="recette" markdown="span">
  ![Recette de la Pépite de Galactium](../images/recipes/craft_galactium_nugget.png)
  <figcaption>Recette de la Pépite de Galactium (depuis 1 Galactium)</figcaption>
</figure>

Le Bedrockium se travaille en deux étapes : 9 Fragments de Bedrockium donnent 1 Lingot de Bedrockium, et 1 Lingot se décompose à nouveau en 9 Fragments.

<figure class="recette" markdown="span">
  ![Recette du Lingot de Bedrockium](../images/recipes/craft_bedrockium_ingot.png)
  <figcaption>Recette du Lingot de Bedrockium (depuis 9 fragments)</figcaption>
</figure>
<figure class="recette" markdown="span">
  ![Recette du Fragment de Bedrockium](../images/recipes/craft_bedrockium_fragment.png)
  <figcaption>Recette du Fragment de Bedrockium (depuis 1 lingot)</figcaption>
</figure>

## Les blocs de stockage

Chaque matériau se compresse en un **bloc de stockage** à partir de 9 unités, et chaque bloc redonne 9 unités lorsque vous le cassez ou le re-fabrique :

| Bloc | Matériau requis | Matériau rendu | Pioche requise |
| ---- | --------------- | -------------- | -------------- |
| ![Bloc d'Electronium](../images/blocks/gui_electronium_block.png){ .item-icon } Bloc d'Electronium | 9 Electronium | 9 Electronium | Diamant ou mieux (niveau 3) |
| ![Bloc d'Aventurium](../images/blocks/gui_aventurium_block.png){ .item-icon } Bloc d'Aventurium | 9 Aventurium | 9 Aventurium | Electronium ou mieux (niveau 4) |
| ![Bloc de Bedrockium](../images/blocks/gui_bedrockium_block.png){ .item-icon } Bloc de Bedrockium | 9 Lingots de Bedrockium | 9 Lingots de Bedrockium | Aventurium ou mieux (niveau 5) |
| ![Bloc de Galactium](../images/blocks/gui_galactium_block.png){ .item-icon } Bloc de Galactium | 9 Galactium | 9 Galactium | Fer ou mieux (niveau 2) |

<figure class="recette" markdown="span">
  ![Recette du Bloc d'Electronium](../images/recipes/craft_electronium_block.png)
  <figcaption>Recette du Bloc d'Electronium</figcaption>
</figure>
<figure class="recette" markdown="span">
  ![Recette du Bloc d'Aventurium](../images/recipes/craft_aventurium_block.png)
  <figcaption>Recette du Bloc d'Aventurium</figcaption>
</figure>
<figure class="recette" markdown="span">
  ![Recette du Bloc de Bedrockium](../images/recipes/craft_bedrockium_block.png)
  <figcaption>Recette du Bloc de Bedrockium</figcaption>
</figure>
<figure class="recette" markdown="span">
  ![Recette du Bloc de Galactium](../images/recipes/craft_galactium_block.png)
  <figcaption>Recette du Bloc de Galactium</figcaption>
</figure>

## Paliers de pioche requis

Chaque minerai et chaque bloc de stockage exige une pioche d'un niveau minimal pour être récolté :

| Bloc | Niveau de pioche requis | Pioche minimale |
| ---- | ----------------------- | --------------- |
| Minerai d'Electronium / Bloc d'Electronium | 3 | Pioche en Diamant |
| Minerai d'Aventurium / Bloc d'Aventurium | 4 | Pioche en Electronium |
| Minerai de Bedrockium / Bloc de Bedrockium | 5 | Pioche en Aventurium |
| Minerai de Galactium / Bloc de Galactium | 2 | Pioche en Fer |

## Voir aussi

- [Les commandes](commandes.md)
- [Les armures](armures.md)
- [Les enchantements](enchantements.md)
- [Les items](items/index.md)
