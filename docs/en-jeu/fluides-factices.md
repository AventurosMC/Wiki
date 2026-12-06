---
description: Deux fluides aux textures familières mais aux comportements inversés, idéaux pour construire des pièges.
---

# Fluides factices

![Eau Sulfurique](../images/blocks/gui_sulfuric_water.png){ .block-gui }
![Fausse Lave](../images/blocks/gui_fake_lava.png){ .block-gui }

Deux fluides factices existent : l'Eau Sulfurique et la Fausse Lave. L'Eau Sulfurique adopte les textures de l'eau, mais inflige 4 dégâts de type « eau empoisonnée » à toute entité qui entre en contact avec elle (les objets et les bateaux y sont immunisés). La Fausse Lave adopte les textures, la luminosité (15), la densité (3000), la viscosité (6000) et la température (1300) de la lave, mais son comportement est inversé : elle s'écoule comme la lave, or elle éteint les entités qui y entrent et leur applique de la résistance au feu et de la régénération, et le jeu ne la traite pas comme de la vraie lave (elles n'y brûlent pas). Ces deux fluides sont particulièrement utiles pour construire des pièges : une fausse lave qui a l'air dangereuse mais soigne, ou une eau qui blesse. Un Seau d'Eau Sulfurique existe également.

## Obtention

Ces fluides ne possèdent pas d'item de bloc. Le Seau d'Eau Sulfurique se fabrique à l'établi : une recette sans forme combine un seau d'eau et une potion de poison fort, et la fiole est rendue. La Fausse Lave n'a pas de recette pour le moment : on la récupère avec un seau sur une source, ou on la trouve dans les pièges du serveur.

## Utilisation

Placer une source avec un seau pour créer un bassin de fluide factice, par exemple dans un piège. L'eau sulfurique blesse les entités qui tombent dedans ; la fausse lave éteint et régénère celles qui y entrent.

## Voir aussi

- [Lucky Block](blocs/lucky-block.md)
