# TP : Eruption solaire et transit de Mercure, à partir des données AIA SDO

## Script get_index.sh
Le script se contente d'appeler `lynx` avec une URL formée par les arguments en entrée:
```bash
lynx -dump -listonly "https://www.dce-cs.fr/data/aia/images/$3/$2/$1/$4/"
```
avec
- `$1` : jour
- `$2` : mois
- `$3` : année
- `$4` : longueur d'onde (lambda)

L'énoncé suggère de télécharger le contenu de la page dans un fichier, puis de l'afficher avec cat.
On aurait pu donc faire:
```bash
lynx -dump -listonly "https://www.dce-cs.fr/data/aia/images/$3/$2/$1/$4/" > temp.txt
cat temp.txt
```

On stocke le résultat de cette commande dans un fichier `scripts/09_05_2016_211`


## Test du script decode_musset.awk

...

## Script extract_url.sh

On filtre l'entrée standard avec une expression régulière pour ne garder que les lignes contenant une URL:
```bash
awk '/https:\/\/.*\.jp2/ { print $2 }'
```

Le premier champ (`$1`) est un nombre que l'on ignore. Le second (`$2`) correspond à l'URL, donc c'est lui qu'on affiche.

__Test:__

```bash
% cat scripts/09_05_2016_211 | ./scripts/extract_url.sh | head -5
https://www.dce-cs.fr/data/aia/images/2016/05/09/211/2016_05_09__00_00_10_63__SDO_AIA_AIA_211.jp2
https://www.dce-cs.fr/data/aia/images/2016/05/09/211/2016_05_09__00_00_34_63__SDO_AIA_AIA_211.jp2
https://www.dce-cs.fr/data/aia/images/2016/05/09/211/2016_05_09__00_01_10_63__SDO_AIA_AIA_211.jp2
https://www.dce-cs.fr/data/aia/images/2016/05/09/211/2016_05_09__00_01_46_62__SDO_AIA_AIA_211.jp2
https://www.dce-cs.fr/data/aia/images/2016/05/09/211/2016_05_09__00_02_22_62__SDO_AIA_AIA_211.jp2
```

On obtient bien une liste des URLs.
