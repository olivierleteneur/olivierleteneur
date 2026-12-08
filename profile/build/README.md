# Fabriquer le README de profil

Le `README.md` de la racine et les images de `profile/design/` sont **générés** : on modifie les textes
dans `content.py`, puis on reconstruit.

Il faut Python 3 et Google Chrome (variable `CHROME` pour un autre chemin).

Voir ce qui serait écrit, sans rien écrire :

```bash
python3 profile/build/build.py --variant mix --dry-run
```

Reconstruire :

```bash
python3 profile/build/build.py --variant mix
```

Lancer les tests :

```bash
uv run --no-project --with pytest python -m pytest profile/build
```

Variantes : `bento`, `metro`, `editorial`, `mix` (mosaïque avec plan de métro).

Charte : lagune 1.0 (ardoise 1.0 pour la variante `metro`). Polices sous licence SIL OFL 1.1,
textes dans `charte/fonts/`.
