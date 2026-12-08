# Kompleta Gramatiko Detaloza — transcription LaTeX

Transcription diplomatique de *Kompleta Gramatiko Detaloza di la Linguo
Internaciona Ido*, L. de Beaufront, Editerio Meier-Heucke, Esch-Alzette
(Luxemburgia), 1925. Ouvrage dans le domaine public (publié en 1925 ;
auteur mort en 1935).

Objectif : **une ligne du fac-similé = une ligne du PDF**, même pagination,
même folios, mêmes coupures, mêmes changements de corps.

---

## 1. État d'avancement

| Étape | État |
|---|---|
| Découpage du scan en feuillets | fait (240 feuillets) |
| Relevé de structure | fait (§ 3) |
| Calibration | fait (§ 4), vérifiée sur le folio 11 |
| Syllabateur ido (`outils/silabifo.py`) [`tools/syllabify.py` now] | fait (§ 6) |
| Contrôles automatiques (`outils/controles.py`) [`tools/checks.py`] | fait ; le 11 (cardage) reste en échec sur **7** pages, à moins de 3,8 mm ; le 10 signale le folio 136, une fausse alerte [measured 5 December 2026: the line is flush, the detector misses its pale « = »] [6 December 2026, on the whole scan: 7 pages, two of them over 3.8 mm -- folio 130's notes, corrected, and folio 195, a slip of the detector; now **5** pages, all under 3.8 mm. See « Checks 8 to 12 against the scan, 6 December 2026 ».] [None since the same day: check 11 passes -- four of the five set on their measured whites and leading, the fifth a weld of the detection, « Check 11's five pages, 6 December 2026 ». On the scan, on `main` after #98: worst drift 14 px (1.14 mm), folio 32; check 10's folio 136 the one failure of checks 8 to 12. See « The scan's run on main, after #98, 7 December 2026 ».] [None the same evening: check 10 reads folio 136's « = » on the scan's image and notes it, as composed. See « Check 10 reads the ink the mask leaves out ».] |
| Transcription | feuillets 5–7 et 9 (relevés), 15 à **238** (227 pages sur 240) ; le corps du volume, les dix appendices, le TABELO et les annonces sont clos [The whole volume since: leaves 3 to 238, **236 pages**, the front matter in `content/00-front-matter.tex`.] |
| Reste | le liminaire (feuillets 1–4, 8, 9–14) et les gardes (239–240) [Nothing: leaves 3, 4, 8 and 9 to 14 are composed; leaves 1, 2, 239 and 240, the boards and the endpapers, left the volume by decision -- « Les clichés sont détourés, et la reliure sort du volume ».] |

Le projet compile en permanence (`make -f komp.mk` ou `pdflatex main.tex`).
Le fichier de compilation s'appelle `komp.mk` et non `Makefile` : le pont
vers le disque refuse d'ecrire un fichier portant ce dernier nom.
[`build.mk` since 25 August 2026 (23a3d74): `make -f build.mk all`, then
`make -f build.mk verify` -- see CLAUDE.md.]

---

## 2. Le fac-similé

`de Beaufront 1925.pdf` : 121 pages produites par Simple Scan, images JPEG
RGB à 300 dpi. La page 1 et la page 121 sont des images simples (plats de
la reliure) ; les 119 autres sont des **doubles pages**.

`outils/split_spreads.py` détecte la pliure (colonne la plus sombre au
centre de l'image) et découpe : **240 feuillets**, `scan/pages/f0001.jpg` …
`f0240.jpg`.

**Correspondance : `folio imprimé = numéro de feuillet − 4`.**
Vérifiée à la lecture directe sur les feuillets 11 (p. 7), 30 (p. 26),
232 (p. 228), et par OCR du folio sur 35 feuillets répartis de 10 à 234.

---

## 3. Relevé de structure

### 3.1 Découpage du volume

| Feuillets | Folios | Contenu |
|---|---|---|
| 1–2 | — | Plat avant, percaline brune, titre doré : `L. DE BEAUFRONT` / filet orné / `KOMPLETA GRAMATIKO` / `DETALOZA` |
| 3 | — | Couverture imprimée : auteur, titre, `DI LA`, `LINGUO INTERNACIONA`, `IDO`, **vignette** (étoile à six branches, `LINGUO INTERNACIONA / IDO / DI LA DELEGITARO`), éditeur, `1925`, `Imprimita en Luxemburg.` — `Preco : 2 Suisa Franki.` |
| 4 | — | verso blanc |
| 5 | 1 | Faux-titre |
| 6 | 2 | blanc |
| 7 | 3 | Titre |
| 8 | 4 | verso |
| 9–12 | 5–8 | **AVERTO** (avant-propos), avec notes |
| 13 | 9 | Titre de partie : `Iᵃ PARTO` / filet / `MORFOLOGIO E SINTAXO` |
| 14 | 10 | blanc |
| 15–118 | 11–114 | **Première partie** — texte |
| 119 | 115 | Titre de partie : `DUESMA PARTO` / filet / `VORTIFADO` / `PER DERIVO O PER KOMPOZO` |
| 120 | 116 | blanc |
| 121–180 | 117–176 | **Deuxième partie** — texte, se termine par `FINO.` |
| 181–182 | 177–178 | blancs |
| 183–228 | 179–224 | **APENDICI** (10 appendices, § 3.2) |
| 229–235 | 225–231 | **TABELO** — index analytique |
| 236 | 232 | Liste des `APENDICI` ; **fleuron** ; `MONDO-BIBLIOTEKO` ; `RADIO-LEXIKI` |
| 237–238 | 233–234 | Annonces de l'éditeur (`MONDO — Revuo por la Mondo-Linguo`, périodiques et ouvrages idistes) |
| 239–240 | — | Garde et plat arrière |

### 3.2 Les dix appendices (d'après la liste, folio 232)

1. L'acentizo en Ido — 179
2. La pluralo per *-i* — 183
3. Genro e maskulismo — 188
4. Substantivigo dil adjektivo — 195
5. Ca, ta e qua — 205
6. La Konjugo-sistemo di Ido — 206
7. Vortordino — 215
8. Puntizado — 217
9. Nomi. Adresi — 222
10. Formuli di politeso en letri — 223

### 3.3 La règle d'enrichissement

C'est la règle la plus importante pour transcrire ce livre juste, et elle
est parfaitement systématique :

* **gras** = la lettre ou la forme *idiste* citée en vedette — le `u` de
  « La sono **u** devas », le `w` de « la litero **u** = **w** », les
  lettres de l'alphabet énumérées ;
* *italique* = tout ce qui est cité d'une **autre langue** — valeur
  phonétique, mot étranger, titre d'ouvrage : « **c** = *c* Germana en
  *Ceres* o *z* Italiana en *zio*, o *ts* ».

Une même lettre change donc de casse dans la même ligne selon qu'elle
désigne l'ido ou une langue nationale. C'est discret et facile à manquer :
les premières pages transcrites contenaient six omissions de ce type,
toutes du même genre.

### 3.4 Éléments récurrents

* **Folio** : centré en tête, sous la forme `— 26 —` (demi-cadratins de part
  et d'autre). Pas de titre courant.
* **Titres de section** : capitales espacées, grasses, centrées, suivies
  d'un point : `ALFABETO.`, `PRONUNCO DIL VOKALI.`
* **Paragraphes numérotés** : `21. — ` en début d'alinéa, le numéro en
  chiffres romains droits.
* **Notes de bas de page** : filet court (~25 mm) à gauche, puis les notes
  dans un corps plus petit, appelées `(1)`, `(2)`.
* **Styles** : romain pour le texte ; *italique* pour les mots cités, les
  titres d'ouvrages et de revues (*Progreso*, *Grammaire complète*) ;
  **gras** pour les formes ido en vedette ; petites capitales pour les noms
  propres (`COUTURAT`, `DYER`, `MEIER`).
* **Espacement à la française** avant `; : ! ?` et à l'intérieur des
  guillemets `« »` : nettement visible (`kontenas 26 literi : kin vokali,`).
  Les macros du préambule le reproduiront.
* **Marques de cahier** : un chiffre au pied de la première page de certains
  cahiers (un `8` au bas du folio 225). **À relever systématiquement.**
* **Filets** : filet court sous l'auteur au titre ; filet sous les titres de
  partie ; filet de note ; filet long avant le fleuron du folio 232.

---

## 4. Calibration

Toutes les mesures sont prises sur le scan à 300 dpi, après désinclinaison
et égalisation locale du fond (`outils/page.py`). Le bloc de texte est
repéré **par les glyphes eux-mêmes** : on ne peut pas se fier au recadrage
sur « la zone claire », la tranche des feuillets voisins étant claire elle
aussi. Les composantes connexes de taille de caractère sont soudées en
lignes, et les composantes hautes et étroites (tranches) sont rejetées.

### 4.1 Résultats

| Grandeur | Mesure | Valeur retenue |
|---|---|---|
| Justification | médiane 91,69 mm sur 223 pages, σ = 1,36 mm | `\VUtexteLargeur = 91.69mm` |
| Interlignage du corps | 41 px (mode net, 85 pages) = 3,47 mm | `\VUinterligne = 9.88pt` |
| Interlignage des notes | 33,25 px = 2,82 mm | `\VUinterligneNote = 8.01pt` |
| Approche des notes | +78 millièmes de cadratin | `\VUtrackingNote = 78` |
| Hauteur d'x, corps | 1,729 mm = 4,92 pt TeX | — |
| Hauteur d'x, notes | 1,338 mm = 3,81 pt (0,774 × corps) | — |
| Ordonnée du folio | médiane 221 px = 18,71 mm | `\VUfolioY = 18.71mm` |
| Ordonnée de la 1ʳᵉ ligne | médiane 287 px = 24,30 mm | `\VUmargeSup = 24.30mm` |
| Hauteur du bloc | jusqu'à 1850 px = 156,63 mm | `\VUtexteHauteur = 132.4mm` |
| Format du papier | image 117,2 × 176,9 mm, rogne et ombre déduites | 116 × 182 mm |

La dispersion de 1,36 mm sur la justification vient de la numérisation
(distance variable au capteur : la largeur des images de double page va de
2680 à 2818 px), pas de l'imprimé : les valeurs individuelles se groupent
très serré autour de 91,7 mm sur les pages de texte plein.

### 4.2 Choix du corps et de la fonte

Deux critères indépendants, tous deux sans échelle :

1. **Hauteur d'x rapportée à la justification** : 1,729 / 91,69 = 0,018 86.
2. **Chasse** : largeur naturelle, mesurée par `\settowidth`, de six lignes
   pleines relevées à la main sur le folio 26, comparée aux 260,7 pt de la
   justification.

Résultats à 10 pt nominal (`outils/fontes.tex`), corps déduit du critère 2,
hauteur d'x qui en résulte comparée aux 4,92 pt mesurés :

| Fonte | Corps déduit | Hauteur d'x obtenue | Écart |
|---|---|---|---|
| Latin Modern (cmr) | 10,12 pt | 4,36 pt | −11 % |
| Times (ptm) | 11,10 pt | 5,09 pt | +3,5 % |
| Palatino (ppl) | 10,04 pt | 4,86 pt | −1,2 % |
| New Century (pnc) | 9,56 pt | 4,61 pt | −6,3 % |
| Utopia (put) | 9,92 pt | 4,97 pt | +1,0 % |
| **XCharter** | **10,16 pt** | **4,94 pt** | **+0,4 %** |

**Retenu : XCharter à 10,2 pt.** C'est la seule fonte disponible ici qui
satisfasse les deux critères à moins de 0,5 % : romaine de transition à
fort œil, empattements fins et horizontaux, axe vertical — la famille du
caractère employé par l'imprimeur luxembourgeois. Latin Modern, souvent
choisi par réflexe pour un imprimé de cette époque, donne des lettres
visiblement trop petites pour la chasse : à la taille qui fait tomber les
lignes au bon endroit, sa hauteur d'x est inférieure de 11 %.

Le choix est isolé dans une seule constante (`\VUfonte`) : il pourra être
changé sans toucher au contenu.

### 4.3 Le gras vient d'une autre famille

Le gras du fac-similé est un **demi-gras étroit**, comme il est d'usage
dans les fontes allemandes et luxembourgeoises de l'époque : il n'est pas
proportionné à son romain. Celui de XCharter est large.

Mesure sur le folio 12, ligne « la chefa esforco di la voco :… » : le
passage gras occupe 575 px, soit 138,5 pt, contre 151,4 pt en XCharter
gras à 10,2 pt — **9 % de trop**, assez pour que « neutra. » ne tienne
plus dans la ligne.

La première hypothèse était que le typographe avait serré cette ligne.
Elle est fausse, et c'est la mesure qui l'a dit : les blancs inter-mots
du fac-similé y valent 3,85 pt, contre 2,6 pt dans ma composition. Les
espaces de l'original sont **plus larges** que les miennes, et la ligne
tient quand même : ce sont donc les lettres qui sont trop larges, pas les
espaces qui sont trop grandes.

Vérification du romain, sur quatre lignes du folio 11 entièrement
romaines : écart médian **−0,9 %**. Le romain est juste ; seul le gras
est en cause. (Au passage, la calibration du § 4.2 s'appuyait sur six
lignes du folio 26 dont plusieurs sont en gras dans l'original : son
accord à 0,4 % tenait pour partie de la chance. Le contrôle sur lignes
purement romaines, lui, est propre.)

Deux remèdes, tous deux essayés :

| | corps requis | écart de largeur | effet visible |
|---|---|---|---|
| XCharter gras réduit | 9,2 pt | −10 % | capitales grasses nettement rapetissées |
| **newtx gras** | **10,0 pt** | **−2 %** | hauteur de capitale à 1,4 % de la mesure |

**Retenu : newtx gras à 10,0 pt** (`\VUfonteGras`, `\VUcorpsGras`), employé
par la macro `\VUgras`. Mélanger deux familles est inhabituel, mais c'est
ici le parti le plus fidèle : l'original fait exactement cela — un romain
large et un demi-gras étroit qui ne sont pas de la même coupe.

> **À revérifier** après composition des cinq premières pages, par
> juxtaposition à 300 dpi (contrôle 8). Si la chasse dérive, c'est le corps
> qu'il faut reprendre, pas les espaces.

---

## 5. Vérification du folio 11

Première page de texte courant composée, avec titre de section, alinéas
numérotés et bloc de notes. Résultat mesuré sur le rendu à 300 dpi :

| | fac-similé | composé |
|---|---|---|
| ordonnée de la 1ʳᵉ ligne | 461 px | 460 px |
| pas des lignes | 40,0 px | 41,0 px |
| nombre de lignes | 32 | 32 |

Toutes les coupures tombent au même endroit qu'à l'original. Les huit
contrôles passent. La juxtaposition est dans `controle/juxta/`.

Deux écarts subsistent, tous deux documentés au § 8.

---

## 6. Syllabation de l'ido

La règle est énoncée par l'ouvrage lui-même, appendice *Puntizado*,
folio 220, sous le titre **Seko di la Vorti. [D. 485]** : la coupure est
libre, à deux conditions seulement — chaque partie doit contenir une
voyelle, et les digrammes ou diphtongues ne doivent pas être divisés.
Le livre donne ses propres exemples : *mustar* se coupe en `mu-star`,
`mus-tar` ou `must-ar` ; mais *neutro* et *mashino* se coupent `neu-tro`
et `ma-shino`, jamais `ne-utro` ni `mas-hino`.

Inventaire retenu, tiré du corps de l'ouvrage :

* digrammes : `ch`, `sh`, `qu` (folio 13, « Pronunco dil konsonanti e
  digrami » ; folio 14 : *q* est toujours suivi de *u*) ;
* diphtongues : `au`, `eu` (folio 17) ;
* `gn` n'est **pas** un digramme : le livre l'écrit `reg-no`, `dig-na`.

`outils/silabifo.py` implémente cette règle et se vérifie sur les
exemples du livre. Il sert de **contrôle** : le contrôle 3 vérifie que
chaque `\cc` encodé est conforme à D. 485. Une coupure non conforme est
soit une coquille de l'original, soit une erreur de relevé.

Comme la règle ido est aussi permissive, un fichier `\hyphenation{...}`
n'apporterait presque rien : la césure automatique de TeX est de toute
façon désactivée, toutes les coupures étant relevées une par une.

---

## 7. Macros

| Macro | Rôle |
|---|---|
| `\nl` | fin de ligne **sans** trait d'union |
| `\cc` | fin de ligne **avec** trait d'union (le trait est composé) |
| `\parsuite` | `\parfillskip=0pt` : justifie la dernière ligne d'un alinéa |
| `VUpage` | une page du fac-similé, dans une minipage de hauteur fixe |
| `\VUfolio` | folio centré `— n —` |

### Les notes sont interlettrées

Deux mesures se contredisaient sur le corps des notes : la hauteur d'x
donnait 7,8 pt, la largeur des lignes en réclamait 9,3. Aucun corps ne
satisfait les deux — parce que l'original ne joue pas sur le corps mais
sur l'**approche** : les notes sont composées interlettrées, usage courant
pour le petit texte de cette époque.

Sans cela mes lignes de note naissaient 15 % trop courtes, et TeX comblait
en étirant les espaces-mots, qui devenaient béants. Mesure sur quatre
lignes de note entièrement romaines du folio 14 : +77, +83, +79, +75
millièmes de cadratin. Retenu : **+78**.

Conséquence pour les contrôles : `pdftotext` lit l'approche comme une
espace (« vokali e , o »). Les lignes de note se comparent donc blancs
ôtés, comme les lignes d'apparat.

### Le gras est proportionnel, jamais absolu

`\VUgras` fixait d'abord le corps en dur à 10,0 pt. Dans les notes,
composées à 7,9 pt, les lettres grasses ressortaient donc d'un tiers trop
grosses. Le gras est maintenant défini par un **rapport** au corps courant
(`\VUratioGras` = 0,98) : il suit le texte, les notes, ou tout autre corps
où il apparaît.

### Les espaces-mots sont insécables

`\nl` force une coupure à la fin de la ligne, mais n'empêche pas TeX d'en
placer une **avant** si la matière ne tient pas. Une ligne 0,7 % trop
large se recoupait donc toute seule, en silence, sans même produire
d'`Overfull \hbox` — c'est arrivé au folio 13. Les espaces rendus
insécables, le seul point de coupure légal d'une ligne est celui que le
relevé a placé : une ligne trop large devient un `Overfull \hbox`, que le
contrôle 1 inventorie. La faute passe du silence au bruit. Les espaces
gardent toute leur élasticité : la justification est intacte.

### Toute ordonnée se mesure depuis le FOLIO

C'est la règle qui a manqué trois fois, sous trois déguisements : blocs de
notes, titres de section, puis blocs de notes à nouveau. Chaque image du
scan a son propre décalage vertical — le papier n'y occupe pas la même
place. Une ordonnée lue sur le bord de l'image est donc fausse d'une
quantité qui varie d'une page à l'autre, jusqu'à 10 mm.

La seule référence sûre est le **folio**, dont la position composée est
fixée par `\VUfolioY`. Toute ordonnée se calcule donc ainsi :

    ordonnée = \VUfolioY + (y_mesuré − y_folio) × 25,4/300

`\VUmargeSup` ne convient **pas** comme référence : c'est la position
médiane de la première ligne de corps sur l'ensemble du volume, et une
page qui ouvre par un titre n'y place pas sa première ligne. Au folio 18,
la mesurer depuis `\VUmargeSup` donnait 71,63 mm au lieu de 84,75, et le
bloc de notes remontait dans le texte courant.

### Un titre peut se trouver au-dessus de la marge

Le folio 18 ouvre par un titre de section placé à 20,57 mm du bord, soit
**au-dessus** de `\VUmargeSup` (24,30 mm) : le blanc qui le précède est
donc négatif. Posé positif, il repoussait les douze lignes de corps par
dessus le bloc de notes, et le texte se composait par-dessus lui-même.
Le contrôle 2 l'a vu immédiatement — il extrayait deux lignes fondues en
une (`laniucelo`), signature d'un chevauchement.

`\VUmargeSup` est la position **médiane** de la première ligne, pas un
plancher : sur une page qui ouvre par un titre, l'ordonnée se mesure comme
partout ailleurs et le blanc peut être négatif.

### Fin d'alinéa : `\parplein` et `\VUcontinue`

`\parfillskip` est un paramètre **global**. Posé une fois au début d'une
page, il justifiait la dernière ligne de tous les alinéas suivants — au
folio 15, plusieurs fins de paragraphe se retrouvaient tirées jusqu'à la
marge. `\parplein` l'enferme donc dans un groupe refermé aussitôt après le
`\par` qui l'utilise, et **termine** l'alinéa au lieu de l'ouvrir.
`\parsuite` est conservé sous son ancien nom mais ne doit plus servir.

`\VUcontinue` ouvre un alinéa qui continue la page précédente : pas de
renfoncement, la ligne reprend au fer à gauche. Le folio 15 commence ainsi
par la fin d'un mot coupé au folio 14.

`\\` n'est **jamais** employé : il désactive la justification de la ligne.
`\hyphenpenalty`, `\exhyphenpenalty` et `\pretolerance` interdisent à TeX
de décider lui-même d'une coupure ; toutes les coupures sont relevées.

---

### Placement absolu

Les lignes d'apparat (titres, faux-titre), le folio et les blocs de notes
sont placés à une **ordonnée mesurée** et occupent une hauteur nulle :
aucun ne peut en déplacer un autre, ni migrer d'une page à l'autre. Le
texte courant, lui, s'écoule normalement depuis `\VUmargeSup` avec un
interlignage fixe — c'est ainsi que l'original est composé.

Conséquence pratique : **`\VUnotes` se déclare en tête de page**, juste
après `\begin{VUpage}`, même si les notes se composent en bas. Le
contrôle 2 rétablit l'ordre visuel avant de comparer.

---

## 7 bis. La page est justifiée VERTICALEMENT : le cardage

Découvert au folio 30, après vingt et une pages composées, et c'est le
manquement le plus grave relevé jusqu'ici.

Le compositeur ne laisse pas ses pages finir où elles veulent. Mesure
faite sur les feuillets 20 à 39 (`outils/lignesbase.py`) : **la dernière
ligne de base tombe à 145,3 mm sous le folio, à 0,3 mm près, quel que
soit le nombre de lignes de la page** — 36 lignes au feuillet 34, 48 au
feuillet 33, même bas de page. Les deux seules exceptions du lot sont les
feuillets 22 et 26, qui terminent une section et s'arrêtent plus haut.

Quand la matière ne remplit pas la justification, il répartit le surplus.
Deux moyens, tous deux visibles :

* des **lames uniformes entre toutes les lignes du corps** : le pas passe
  de 41,45 px (interlignage courant, 9,88 pt) à la valeur propre à la
  page. Le feuillet 34 est à 43,11 px, soit 10,38 pt ;
* des **blancs plus larges aux articulations** : fin d'alinéa, ouverture
  d'une énumération, reprise du discours après des exemples.

Le premier moyen a failli m'échapper. Un pas de 43,11 px au lieu de 41,45
peut passer pour un défaut du scan ; trois mesures le réfutent :

1. la largeur pleine des lignes vaut 1083 px au feuillet 34 comme
   partout ailleurs — l'échelle horizontale est normale ;
2. le pas des **notes** de la même page vaut 32,83 px, exactement comme
   aux feuillets 30, 32, 35, 36, 37 — un étirement vertical du scan les
   aurait allongées elles aussi ;
3. la distance du folio à la première ligne de base vaut 114,3 px au
   feuillet 34 comme aux feuillets 28, 32 et 38.

Le scan est donc juste dans les deux axes, et c'est bien le plomb qui est
cardé.

**Le blanc ordinaire entre alinéas — et sa correction.** Sur les
feuillets 15 à 44, les excès mesurés se répartissent en deux
populations : 27 valeurs sur 32 se serrent entre 7 et 9 px — médiane
7,71 px = **1,86 pt** —, les autres sont franchement plus grandes (16 px
et au-delà) et propres à leur page. Je composais la première à zéro :
d'où une dérive qui atteignait 104 px (8,8 mm) au folio 12.

Mais **ce blanc n'est pas une constante du volume**, et l'avoir cru l'a
été une erreur symétrique de la première. Au feuillet 20, les seize pas
du corps valent tous 41,0 à 41,9 px, frontières d'alinéa comprises :
cette page-là n'en a aucun. Les six `\VUblancAlinea` que j'y avais posés
la faisaient descendre de 32 px sur sa hauteur.

La règle est donc : **une frontière sans excès mesuré n'est pas une
frontière sans mesure, c'est une frontière sans blanc.**
`poser_cardage.py` sait maintenant ôter un blanc autant qu'en poser, et
le balayage des 28 pages composées a fait tomber les échecs du contrôle
11 de huit à cinq.

Le bloc de notes, lui, n'en a pas : les pas du feuillet 34 valent 32,8 px
d'un bout à l'autre, y compris à la reprise de la note (2). `\VUnotes`
pose donc `\parskip` à zéro.

**Les trois macros.**

| macro | rôle |
|---|---|
| `\VUinterlignePage{10.38pt}` | pas propre à une page cardée ; juste après `\begin{VUpage}` |
| `\VUblancAlinea` | blanc ordinaire entre deux alinéas, 1,86 pt |
| `\VUblanc{3.75pt}` | blanc plus large à une articulation ; l'excès mesuré, **diminué** du blanc ordinaire quand il le remplace |

`\VUblancAlinea` s'écrit, il n'est pas mis en `\parskip` : au sommet
d'une minipage la colle de `\parskip` subsiste et décalerait toute la
page d'autant. Il obéit donc à la même règle que les coupures de ligne —
ce qui est composé est écrit.

**L'outil.** `python3 outils/cardage.py 34` rend le pas régulier de la
page et la liste des excès, chacun converti en `\VUblanc` prêt à poser.
Il travaille sur les lignes de base, jamais sur les hauts de ligne : le
haut dépend des ascendantes et bruite de ± 8 px, de quoi noyer un blanc
d'un point et demi.

**Le contrôle.** Le contrôle 11 compare la position verticale de chaque
ligne composée à celle de son modèle, décalage constant retiré. C'est lui
qui aurait dû exister depuis le début : les contrôles 2 et 10 étaient
tous deux satisfaits pendant que la page dérivait de 8 mm. Le texte était
juste ligne à ligne, mais aucune ligne ne tombait en face de la sienne.

---

## 7 ter. Le premier tableau (folio 31)

Il ne se laisse pas décrire comme une grille. « Superlativo » et
« de o ek » tombent **à mi-hauteur** entre deux lignes, chacun centré sur
la portée de l'accolade qui le désigne. Les six rangs, eux, sont bien sur
la grille du volume : lignes de base à 413, 454, 495 px pour le groupe
« Komparativo », 561, 602,5 et 643,5 px pour le groupe « Superlativo »,
soit le pas courant de 41 px.

La règle du volume est donc tenue — un rang du fac-similé fait une ligne
du composé — et chaque élément est posé à l'abscisse relevée :

| macro | rôle |
|---|---|
| `\VUrang{...}` | un rang, c'est-à-dire une ligne |
| `\VUcase{41.15mm}{Supereso}` | matière posée à l'abscisse relevée, sans largeur propre |
| `\VUdecale{-0.5\baselineskip}{...}` | ce qui est posé entre deux lignes |
| `\VUaccolade{22.4pt}` | accolade de la hauteur relevée |

Les quatre accolades, étendues relevées au fac-similé (seuil 180,
fenêtres étroites autour de chaque trait) :

| accolade | portée | y | hauteur | centre |
|---|---|---|---|---|
| Komparativo | Supereso → infreso, par egaleso | 382–498 | 116 px = 27,9 pt | 440 |
| relatanta / absoluta | rangs B et C | — | 72 px = 17,4 pt | 607,5 |
| Supereso / infreso | rangs A et B | 531–596 | 65 px = 15,7 pt | 566 |
| maxim / minim | rangs A et B, **fermante** | 543–612 | 69 px = 16,6 pt | 577,5 |

La quatrième est une accolade **fermante** : elle rassemble ce qui est à
sa gauche et désigne « de o ek », à sa droite. Son centre tombe d'ailleurs
sur la ligne de base de ces mots. Les trois autres sont ouvrantes, la
pointe au milieu de leur portée.

Une accolade se pose **hauteur et profondeur nulles**. Sans cela, celle de
27 pt du groupe « Komparativo » faisait une ligne de 27 pt de haut, et le
rang suivant s'en trouvait écarté : la rangée « egaleso » tombait plus
loin de « Supereso » que de « infreso ». Le centre d'une accolade posée
sur une ligne de base tombe sur l'axe mathématique, soit 10,4 px au-dessus
de cette ligne à 300 dpi : c'est de là que se comptent les déplacements
relevés.

Quatre pièges, tous rencontrés :

**Une suite de `\VUcase` laissée libre dans le paragraphe ne tient pas.**
À l'intérieur d'une `VUpage` — où l'espace est active et l'espace-mot
élastique — TeX trouvait à couper entre les boîtes : chaque élément du
tableau descendait d'une ligne, et le tableau se composait en escalier.
Enfermés dans la boîte de `\VUrang`, ils n'offrent plus aucun point de
coupure. Le même code hors de `VUpage` fonctionnait, ce qui a coûté
plusieurs essais avant de regarder au bon endroit.

**Les accolades n'ont pas de correspondance Unicode.** Elles viennent de
la fonte d'extension mathématique, et `pdftotext` les rend en caractères
arbitraires, variables selon la pièce d'accolade employée : on a vu
0x1A, 0x08, « ( », « n » et « o ». Une liste de caractères à écarter ne
tient donc pas ; le critère sûr est structurel. Quand l'accolade est plus
haute que la ligne, elle obtient une ligne à elle : `lignes_pdf` écarte
les lignes d'un seul caractère — le volume n'en a aucune de légitime, la
plus courte relevée en compte cinq (« rozi. »). Quand elle tombe à la
hauteur d'un rang, elle se mêle à ses mots : le contrôle 2 compare alors
le rang **sans ses jetons d'une lettre**, des deux côtés. Ce que cela
coûte doit se dire : le « o » de « de o ek » n'est plus vérifié par le
contrôle 2 au folio 31 ; tout le reste du rang l'est, et le contrôle
l'annonce à chaque exécution.

**Un élément posé entre deux lignes sort du rang pour `pdftotext`**, qui
le rejette sur une ligne à lui. Deux remèdes selon le sens : « de o ek »
est recollé au rang par le contrôle 2, tant que la réunion rapproche du
relevé ; « Superlativo » est rattaché au rang du dessus, abaissé d'une
demi-ligne, plutôt qu'au rang du dessous relevé d'autant — la position
composée est la même, et c'est ainsi que l'extraction le groupe.

La graisse suit la règle du volume : la colonne des formes citées (plu,
tam, min, kam, maxim, minim, tre) est en gras ; les noms des degrés
(Supereso, egaleso, infreso, relatanta, absoluta) et « de o ek » sont en
romain. Vérifié à la loupe sur un agrandissement × 3 — la mesure de
densité d'encre seule ne tranchait pas, le demi-gras étroit n'étant
guère plus dense que le romain.

---

## 7 quater. Deux réglages faux du cardage, et comment ils sont sortis

Neuf pages gardaient un résidu vertical de 1,3 à 2,4 mm que je mettais
sur le compte du bruit de mesure. C'était faux : deux réglages étaient en
cause, et l'un et l'autre se lisent dans un seul chiffre.

**L'interlignage courant était trop court de 0,11 pt.** `\VUinterligne`
valait 9,88 pt, tiré du **mode des hauts de ligne** relevé sur 85 pages :
41 px à 300 dpi. Mais le haut d'une ligne dépend des ascendantes qu'elle
porte — c'est la raison même pour laquelle `outils/lignesbase.py` existe
— et le mode d'une grandeur bruitée tombe sur l'entier le plus proche.
41 px n'était pas une mesure, c'était un arrondi. Sur les lignes de base,
le pas vaut 41,45 px, soit 9,986 pt. L'écart de 0,43 px par ligne est
invisible sur une ligne ; sur les quarante d'une page il fait 17 px, soit
1,4 mm — exactement le résidu inexpliqué. Posé à 9,99 pt, il tombe :
douze pages en échec au contrôle 11 avant, cinq après. Essais voisins :
9,94 pt en laisse huit, 9,96 pt cinq, 10,02 pt sept. On retient la valeur
**mesurée**, non la meilleure du balayage.

La leçon est étroite et vaut d'être retenue : **le mode d'une grandeur
bruitée n'est pas sa valeur, c'est l'entier le plus proche de sa valeur.**
Partout où une mesure est tombée sur un entier rond, se demander si
l'entier vient de l'objet ou de l'arrondi.

**Et `\VUblanc` recevait l'excès diminué du blanc ordinaire.**
`poser_cardage` calculait `excès − 1,86 pt` — ce que le préambule
documentait comme voulu. Mais `\VUblanc` **remplace** le
`\VUblancAlinea`, il ne s'y ajoute pas : chaque articulation était donc
7,7 px trop serrée. À un blanc large par page, l'erreur restait sous la
tolérance et ne se voyait nulle part ; aux folios 59 et 63 elle a fait
basculer le contrôle 11. Les 47 valeurs déjà posées ont été relevées de
1,86 pt ; les blancs placés à la main, reconnaissables à leur commentaire
propre, portaient déjà l'excès entier et n'ont pas été touchés.

Les deux erreurs allaient dans le même sens — page trop haute — et se
sont donc additionnées sans jamais se compenser, ce qui explique qu'aucun
essai de réglage isolé n'avait rien donné auparavant.

---

## 7 quinquies. Les signatures de cahier

Le fac-similé porte un **chiffre nu au pied de la première page de chaque
cahier**, à gauche, sous le bloc de texte. Je les avais laissés passer
pendant soixante pages ; l'un d'eux — le `3` du folio 65 — est apparu
dans une juxtaposition et j'ai balayé le volume pour trouver les autres.

Le relevé est complet et régulier : feuillets 37, 69, 101, 133, 165, 197,
229, soit les folios 33, 65, 97, 129, 161, 193, 225, portant 2, 3, 4, 5,
6, 7, 8. Les cahiers font donc **seize feuillets, trente-deux pages**, et
le premier n'est pas signé — usage courant. Un huitième cahier serait
signé 9 au folio 257, qui n'existe pas : le volume s'arrête avant.

Deux mesures, prises sur les sept :

* abscisse **2,88 mm** de la marge de gauche (médiane ; les sept valeurs
  vont de 2,71 à 3,30 mm, la dispersion venant du scan) ;
* le chiffre a exactement la hauteur de ceux du folio, 27 px : il est
  composé **au corps courant**, pas en petit.

L'ordonnée, elle, se passe **page par page**, comme celle de `\VUnotes`,
et c'est le folio 225 qui l'impose : sa page finit une section et
s'arrête court, et son chiffre remonte à 146,4 mm quand les six autres
tombent tous à 168,7 mm. La signature suit donc la **dernière ligne de
la page**, non une ordonnée absolue du volume. Une constante — qui aurait
marché sur six pages sur sept — l'aurait trahi sans rien signaler.

Trois des sept sont posées : folios 33, 65 et 97. La quatrième s'est
signalée d'elle-même — le `4` du folio 97 est apparu dans la
juxtaposition, à l'endroit exact que le relevé annonçait. Restent les
folios 129, 161, 193 et 225, dont les ordonnées sont déjà mesurées.

Limite consignée : **aucun contrôle ne vérifie la signature.** Du côté du
fac-similé le détecteur ne la voit pas (elle tombe sous le bloc de
texte) ; du côté composé, `lignes_pdf()` écarte les lignes d'un seul
caractère. Les deux côtés l'ignorent donc symétriquement, ce qui vaut
mieux qu'un faux écart, mais laisse le placement non vérifié : il a été
contrôlé à l'œil sur les folios 33 et 65, et devra l'être sur les cinq
autres à mesure qu'ils se composeront.

---

## 8. Les douze contrôles

`python3 outils/controles.py` les lance tous ; `outils/controles.py 3 5`
n'en lance que certains. Ils sont à relancer après chaque lot.

Deux d'entre eux méritent un mot :

Le **contrôle 3** ne se contente pas de vérifier qu'un `\cc` tombe entre
deux lettres : il passe la coupure au syllabateur et la refuse si elle
viole D. 485.

Le **contrôle 10** est né d'un défaut que le contrôle 2 ne pouvait pas
voir. Une espace rendue active a le code de catégorie 13 et non 10 : TeX
ne l'escamote donc plus après un mot de contrôle, et `\noindent en`
composait une espace bien réelle en tête de ligne. Le contrôle 2 compare
du texte, et son texte est dépouillé de ses blancs de bord — l'écart lui
était invisible, alors qu'il saute aux yeux en géométrie : la ligne
commençait à 159 px quand toutes les autres commencent à 144.

Le contrôle vérifie donc que chaque début de ligne occupe l'une des trois
seules positions possibles : la marge, la marge plus un renfoncement
(d'alinéa ou de note), ou le centre. L'espace active escamote maintenant
d'elle-même quand rien n'a encore été composé sur la ligne, ce qui rétablit
le comportement normal de TeX.

Le **contrôle 9** a été ajouté après coup : le contrôle 2 compare le
texte, pas le balisage, et un passage en gras oublié lui échappait — c'est
arrivé au folio 11, où l'énumération des lettres de l'alphabet est en gras
dans l'original. Il compare la quantité d'encre de chaque ligne,
fac-similé contre composé, groupée par corps (texte courant, note, ligne
d'apparat) d'après le relevé lui-même.

Deux approches ont été essayées et abandonnées avant celle-là. Comparer
l'encre de la ligne entière sans grouper : le rapport est dominé par le
corps, pas par la graisse, et le contrôle signalait treize lignes sur une
page correcte. Comparer le profil d'encre *le long* de la ligne, pour
localiser la zone fautive : le décalage des mots entre les deux
compositions produit un bruit qui noie le signal — le test donnait
exactement le même résultat avec et sans le gras.

Sa sensibilité est mesurée, non supposée : sur la ligne des consonnes du
folio 11, le retrait du gras fait passer l'écart de 0 à **+24 %**. Mais
quelques lettres grasses isolées dans une ligne romaine restent sous les
+5 % : **il attrape les enrichissements étendus, pas les ponctuels.**

Le **contrôle 4** a d'abord été écrit naïvement — signaler tout `\nl`
entre deux fragments alphabétiques — et signalait alors une ligne sur
deux, donc rien. Il ne signale plus que la vraie signature d'un trait
d'union perdu : la soudure des deux fragments est un mot attesté ailleurs
dans le relevé, **et** l'un des deux fragments n'est jamais attesté comme
mot entier.

---

## 8 bis. Coupure de mot d'une page à l'autre

Le fac-similé coupe un mot au pied du folio 14, la fin passant au folio 15
(`be-` / `zonus`). Le contrôle 3 cherche donc la suite d'un mot coupé dans
le **même flux** — le texte courant continue en texte courant, la note en
note — et au besoin sur la page suivante. Le bloc de notes étant ramené en
fin de page pour l'ordre visuel, sans ce filtre il cherchait la fin du mot
dans l'appel de note qui le suit. Quand la page suivante n'est pas encore
relevée, il diffère la vérification au lieu de conclure.

## 8 ter. Ce qui a été réparé avant de reprendre la transcription

Quatre défauts, découverts en chaîne à partir d'un seul symptôme — onze
écarts inexpliqués au contrôle des fins de ligne.

1. **Ordonnée des blocs de notes.** Elles étaient lues sur le `y` brut du
   scan, qui inclut le décalage propre à chaque image. Il faut la calculer
   relativement à la première ligne de corps. Au folio 15, l'erreur valait
   8,5 mm. `outils/filet.py` détecte le filet **en tant que filet** (trait
   horizontal continu, tolérant de petites coupures) au lieu de le
   confondre avec le plus grand blanc de la page — ce qui échouait sur
   toute page portant un titre de section. L'outil signale les pages où sa
   référence est douteuse (celles qui ouvrent sur un titre) au lieu de
   rendre un chiffre faux en silence.

   Dérive verticale après correction, sur les cinq pages de texte :
   +1,96 %, −0,31 %, +1,11 %, +0,25 %, −0,92 %, soit 2,3 mm au pire contre
   10,1 mm avant.

2. **Longueur du filet** : 18,0 mm mesurés, contre 20,5 posés au jugé.

3. **Fin d'alinéa confondue avec `\nl`.** L'analyseur du relevé
   transformait toute fin d'alinéa en `\nl`, si bien que le contrôle
   réclamait « pleine » une ligne qui doit être courte. Une fin d'alinéa
   porte maintenant sa propre marque (`pf`).

4. **Le folio comptait comme une ligne de texte** dans la comparaison,
   décalant toute la page d'un rang.

Et une leçon de méthode : la vérification des fins de ligne se fait
**contre le relevé**, non contre le fac-similé. Le relevé sait déjà quelles
lignes terminent un alinéa ; passer par le fac-similé imposait un
appariement, dont le moindre glissement produisait une douzaine de faux
positifs. Le contrôle le plus fiable est celui qui interroge la source la
mieux connue.

## 8 quater. Coût des contrôles

`outils/cache.py`. Les contrôles 8, 9 et 10 refaisaient chacun le même
travail : rendre la page composée à 300 dpi, et analyser le feuillet du
fac-similé — dont la désinclinaison essaie cinquante et une rotations.

Deux caches, de natures différentes. Le **fac-similé ne change jamais** :
son analyse est écrite sur disque une fois pour toutes. Les 240 feuillets
ont été préchauffés en 100 secondes ; ce coût ne se représentera plus. Le
**composé change à chaque compilation** : il est rendu en une seule passe
pour tout le document, partagée par les trois contrôles.

| | avant | après |
|---|---|---|
| suite complète, 10 pages | 27 s | 8,3 s |

Le temps restant est presque entièrement celui de `pdftoppm` sur le PDF
composé, qui croît linéairement : de l'ordre d'une à deux minutes pour le
volume entier. Ce n'est plus un obstacle.

**Mais les contrôles n'étaient pas le goulot.** Ils vérifient ; ils ne
transcrivent pas. Le coût réel d'une page est la lecture du fac-similé à
pleine résolution — trois ou quatre bandes d'image à lire à l'œil, les
coupures relevées une par une, et pour chaque lettre citée l'arbitrage
entre gras et italique. C'est irréductible tant que le relevé est fait à
la main.

Ce qui débloquerait le volume est d'une autre nature : un **générateur de
premier jet**, qui produirait le relevé mécaniquement et laisserait à la
relecture le rôle de vérifier plutôt que de saisir. Les pièces existent
déjà — les boîtes de lignes du fac-similé donnent les coupures sans OCR,
et la mesure d'encre par mot permettrait de classer gras, italique et
romain. Il resterait à écrire l'OCR ligne à ligne et le classifieur, puis
à mesurer leur taux d'erreur avant de leur faire confiance.

## 8 quinquies. Le premier jet automatique : ce qui marche, ce qui ne marche pas

Mesuré contre les dix pages relevées à la main, qui servent de vérité
terrain.

**Le texte : environ 3 %.** L'OCR ligne à ligne — chaque boîte de ligne
découpée, agrandie, lue seule — donne 2,5 à 5,3 % d'erreur par caractère
sur les pages où l'alignement tient. Les coupures de ligne, elles, ne
passent pas par l'OCR : elles viennent des boîtes du fac-similé et sont
déjà fiables. C'est utilisable comme brouillon.

Un premier chiffre de 48 % venait d'un décalage d'un rang, le folio étant
compté d'un côté et pas de l'autre — le même défaut qui avait neutralisé
le contrôle 10. En se fiant à la détection géométrique du folio plutôt
qu'à sa lecture, on tombe à 16 %, et à ~3 % sur les pages alignées.

**L'enrichissement : échec.** `outils/enrichi.py` mesure pour chaque mot
l'épaisseur du trait et la pente du cisaillement, normalisées par la
médiane de la ligne. Résultat sur 1214 mots :

| | |
|---|---|
| exactitude du classifieur | 74,6 % |
| **exactitude en prédisant « romain » partout** | **86,9 %** |
| gras — rappel / précision | 46 % / 16 % |
| italique — rappel / précision | 76 % / 41 % |

**Le classifieur fait moins bien que de ne rien classer.** Il désigne 157
mots romains comme gras et manque 31 gras sur 70.

La cause est la même particularité typographique qui a compliqué la
composition : le gras du fac-similé est un **demi-gras étroit**, non
proportionné à son romain — c'est pour cela qu'il a fallu lui donner une
autre famille. Étroit *et* gras, son rapport encre/largeur recouvre celui
du romain, et la mesure d'épaisseur ne les sépare plus. Ce qui rend cette
typographie intéressante est exactement ce qui met le détecteur en échec.

**Conséquence.** Le premier jet peut porter le texte, pas les
enrichissements — or ceux-ci sont la moitié du travail sur ce livre, et
la moitié où se sont logées toutes les erreurs signalées à la relecture.
La transcription reste donc page à page, avec l'OCR comme brouillon.

### Et par le contenu ? Essaye aussi, echoue aussi

L'enrichissement de ce livre etant **semantique** et non decoratif, on
peut esperer le deduire du texte plutot que de l'image.
`outils/enrichi_texte.py` : lexique ido tire des mots composes en romain,
lexique etranger tire des mots en italique, plus des indices de contexte
(noms de langue, marqueurs de citation). Validation croisee, chaque page
classee avec un lexique construit sans elle.

| | |
|---|---|
| exactitude | 64,8 % |
| référence « tout romain » | 80,2 % |
| rappel du gras | 37 % |

Encore moins bon que le classifieur visuel. La règle « mot absent du
lexique ido → étranger » noie tout : avec dix pages, le lexique est trop
maigre, et 633 mots romains sont pris pour de l'italique.

En cherchant ensuite les régularités dans les données plutôt que dans mes
suppositions, le signe `=` est apparu 24 fois devant un passage
italique — piste apparemment forte. Vérifiée, elle se dissout : de part et
d'autre de `=`, les deux voisins sont italiques (20 et 24 contre 4 et 1
gras). Le gras se trouve plus à gauche, séparé du signe.

**Le fond du problème.** La règle est réelle, et un lecteur l'applique
sans peine — mais elle repose sur la distinction entre un mot *employé* et
un mot *mentionné*, qui demande le sens de la phrase et non des indices
locaux. Les deux sont en ido et se ressemblent en tout point.

Le lexique grandit toutefois à chaque page transcrite. L'essai mérite
d'être refait quand il couvrira cinquante pages plutôt que dix.

### Les lignes « à 94 % » : le contrôle mesurait la mauvaise chose

Le contrôle 10 déclarait courtes des lignes que le relevé donne pleines,
sur les folios 18 et 19. Deux hypothèses ont été proposées et démenties
par la mesure : les blancs du titre, puis l'élasticité de l'espace-mot —
cette dernière après avoir constaté que l'espace du fac-similé vaut
4,58 pt contre 2,84 pour XCharter. Posée telle quelle, cette valeur faisait
passer les échecs de 7 à 48 : les 4,58 pt sont la largeur **après**
justification, non au repos. J'avais mesuré le résultat, pas le réglage.

La réponse est venue de `\tracingparagraphs`, qui donne la décision de TeX
et non son résultat : **`b=0`**, badness nulle. TeX considérait ces lignes
comme parfaitement remplies — et il avait raison.

Une première ligne d'alinéa est **renfoncée de `\VUalinea`** : sa largeur
vaut donc 94 % de la justification alors que son bord droit touche
exactement la marge. Le contrôle comparait des largeurs ; ce qui définit
une ligne pleine, c'est qu'elle **atteigne la marge de droite**. Corrigé,
les sept échecs tombent à un.

Leçon de méthode : quand deux hypothèses successives sont démenties, le
problème est souvent dans l'instrument et non dans l'objet. Observer la
décision plutôt que le résultat l'a montré en une commande.

### Clipper, ne pas rejeter

`text_region` rejetait les composantes débordant de la colonne de texte.
Au folio 20, quatre lignes très chargées en italique se soudent en **une
seule composante de 165 px de haut** — le pli du papier, visible en
diagonale sur ce feuillet, fait le pont entre elles. Cette composante
unique dépassait la colonne de **trois pixels**, et les quatre lignes
disparaissaient d'un coup : un dixième de la page.

Une composante qui déborde un peu reste du texte. On lui **coupe ce qui
sort** au lieu de la jeter. Les comptes de lignes des douze feuillets déjà
transcrits sont inchangés ou meilleurs, et les justifications restent
entre 91,4 et 92,5 mm.

Reste une ligne très courte (« rozi. », cinq caractères) qui passe encore
sous le seuil d'encre de `lines_of`. Elle n'affecte que le relevé
géométrique du fac-similé, non la transcription : l'appariement du
contrôle 9 tolère un manquant, et le contrôle 10 compare le composé au
relevé, pas au fac-similé.

### Le folio pâle du feuillet 26

Sur ce feuillet le folio est trop pâle pour franchir le seuil de
`folio_ligne` : la page se relève donc sans lui, et toute ordonnée
calculée à partir de sa première ligne détectée est fausse de 5 mm.
Position relevée à la main : y = 165. À traiter proprement en abaissant
le seuil de `folio_ligne`, ce qui n'a pas encore été fait — les deux
tentatives précédentes de toucher à un seuil de détection ont chacune
cassé autre chose, et le cas mérite d'être mesuré sur plusieurs feuillets
avant d'être corrigé.

### Une énumération est une suite d'alinéas

Sous « 12. — », le fac-similé aligne une douzaine d'entrées courtes. Je
les avais chaînées par des coupures explicites, ce qui leur ôtait leur
renfoncement **et** les faisait justifier de force. Mesure : elles
commencent toutes à +4,5 à +4,8 mm de la marge — soit `\VUalinea` — et
leurs largeurs vont de 29 % à 96 % de la justification.

Chaque entrée est donc un **alinéa à part entière** : le renfoncement et
la dernière ligne courte viennent alors tout seuls. Quand une entrée
déborde sur une seconde ligne, celle-ci revient au fer à gauche, comme
n'importe quelle continuation d'alinéa. Composé : +4,66 mm et des largeurs
de 29 à 95 %, contre 29 à 96 % au fac-similé.

**Et un piège du relevé lui-même :** un commentaire LaTeX contenant `\nl`
est découpé par le parseur, qui sépare les lignes avant de retirer les
commentaires. Le contrôle 2 l'a vu immédiatement — du texte de commentaire
apparaissait dans le relevé. Ne pas écrire de macro de coupure dans un
commentaire.

### Le détecteur de filet échoue sur les pages à notes très longues

Au folio 29, dix lignes de corps pour trente-huit de notes : le filet
remonte si haut que le bloc de notes le suit de très près, et
`outils/filet.py` ne le trouve pas — sa condition « rien d'autre sur la
ligne du filet » n'est plus vérifiée. Relevé à la main : y = 610.

L'outil rend `None` plutôt qu'une valeur fausse, ce qui est le
comportement voulu. À reprendre si le cas se répète.

## 8 sexies. Deux soupçons du contrôle 9 écartés au folio 32

Le contrôle 9 a signalé deux lignes portant plus d'encre au fac-similé
qu'au composé — la signature d'un enrichissement oublié. Vérification
faite sur un agrandissement, les deux sont des faux positifs :

* la ligne de note « grande, kande li laudas… » (+ 15 %) est
  entièrement romaine ;
* la dernière ligne du corps, « Lu (quale li) esas uzata *por la 3
  genri* (2)… » (+ 24 %), porte exactement les enrichissements composés.

Le rapport d'encre supporte mal les lignes courtes et les lignes très
enrichies : le demi-gras étroit y pèse peu, l'italique beaucoup. C'est
une limite connue du contrôle, qui n'émet d'ailleurs que des notes.

## 8 septies. Une ligne de note trop pâle au feuillet 37 — et pourquoi je n'ai pas corrigé le détecteur

La ligne « *lua, lia.* » — courte, entièrement en italique — porte 537
pixels d'encre sur 88 colonnes : c'est bien une ligne. Mais sa projection
horizontale culmine à 50 quand le seuil de la page, calculé sur son
maximum, est à 48. Le fac-similé est donc relevé à 40 lignes au lieu de
41, la mise en correspondance glisse d'un rang, et les contrôles 9 et 11
ne couvrent plus la page.

Deux réparations ont été essayées et **toutes deux abandonnées** :

* couper les bandes trop hautes à leur vallée la plus creuse — sans
  effet, car les deux lignes ne sont pas soudées : la seconde est
  simplement invisible au seuil ;
* rattraper les lignes pâles dans les trous, avec un seuil abaissé au
  quart — cela retrouve des lignes ailleurs qui n'en sont pas : les
  folios 19, 20 et 23, jusque-là justes, se mettaient à dériver de 15 à
  40 px.

Le détecteur est donc laissé tel quel et la page transcrite à la main,
ses 41 lignes relevées à l'œil. **Le cas s'est reproduit au feuillet 40**,
dont la dernière ligne de note (« XI, 296.) ») culmine à 68 : le relevé
donne 37 lignes pour 38 — celui-là, le rattrapage des lignes pâles le
retrouve depuis. Mais deux autres lui échappent encore, trop courtes
pour franchir le critère d'encre : « lua, lia. » au feuillet 37 (0,086)
et « en -u. » au feuillet 46 (0,07), contre 0,12 exigés. Il faut s'attendre à le revoir chaque fois
qu'une ligne courte tombe en fin de note, et vérifier ces pages-là par
la juxtaposition. C'est la même limite que le folio pâle du
feuillet 26. Baisser un seuil global pour une page sur quarante coûte
plus qu'il ne rapporte ; la vérification de cette page-là se fait par la
juxtaposition visuelle, où la composition se superpose exactement au
modèle.

## 8 octies. Le contrôle 9 a eu raison contre moi (folio 35)

Deux lignes — « De ta regulo konsequas ke : » et celle qui la suit —
paraissaient grasses sur une vue d'ensemble de la page, et je les avais
composées ainsi. Le contrôle 9 les a signalées à −24 % et −17 % : le
composé plus chargé que le modèle. Vérification à l'agrandissement × 1,9,
elles sont en romain ; ce qui les alourdissait n'était que l'encre
étalée dans le papier.

C'est la première fois que ce contrôle corrige une lecture faite à l'œil
plutôt que l'inverse. Il vaut donc mieux, sur une ligne signalée, aller
voir à fort grossissement que se fier à l'impression d'ensemble — le
demi-gras étroit de ce livre se distingue mal du romain empâté à taille
réelle.

## 8 nonies. Un folio réduit à ses deux chiffres (feuillet 42)

Les cadratins qui encadrent le folio sont plats et larges : le masque de
glyphes les rejette (rapport largeur/hauteur supérieur à 12). D'ordinaire
cela ne fait rien, mais au feuillet 42 il ne reste alors que « 38 »,
soudé sur 60 px — moins que les 0,04 W = 63 px exigés d'une ligne par
`text_region`. La page était relevée **sans folio**, avec une ligne de
moins que la réalité, et les contrôles 9 et 11 la sautaient.

`folio_ligne` accepte désormais un second masque, fouillé si le premier
ne donne rien : le masque de glyphes brut, borné à la colonne de texte.
Le folio se retrouve, et la couverture du contrôle 11 passe de 16 à
19 pages — le folio 22, jusque-là non mesuré, y a gagné le blanc de
36,7 px qui lui manquait devant son paragraphe 12.

## 8 decies. Quand ce sont les lignes COMPOSÉES qui se soudent (folio 39)

Jusqu'ici les défauts de découpage venaient du fac-similé. Au folio 39
c'est le rendu de ma propre page qui en souffre : deux lignes très
chargées en gras se soudent dans la projection du PNG rendu à 300 dpi —
une bande de 72 px portant 15 253 pixels d'encre, soit exactement deux
lignes. Le composé est relevé à 35 lignes pour 36, et les contrôles 9
et 11 sautent la page.

Ce n'est pas une erreur de composition : le contrôle 2 déclare la page
identique ligne à ligne au relevé, le contrôle 10 vérifie ses débuts et
fins de ligne, et la juxtaposition la superpose au modèle. Mais cela
rappelle que `cache.compose` découpe le composé avec la même méthode
fragile que `page.py` découpe le fac-similé, et qu'elle mériterait le
même soin — le rattrapage des lignes pâles n'a d'équivalent d'aucun côté
pour les lignes soudées.

## 8 undecies. Un pli du papier qui masque le folio (feuillet 48)

Le pli traverse la page en diagonale et coupe la hauteur du folio. Le
trait qu'il laisse portait l'étendue de la bande à 396 px, centrée à
0,703 : `folio_ligne` rejetait le folio comme trop large et décentré, et
la page se relevait avec une ligne de moins.

Le détecteur examine désormais les **amas** de la bande, séparés par plus
de 40 px de blanc, et non son étendue totale ; le premier amas qui a la
taille et la position d'un folio est retenu. Le pli forme un amas à part,
trop étroit et trop à droite, et n'est plus confondu avec le chiffre.

## 8 duodecies. Le premier jet automatique, mesuré sur 36 pages

Mesure refaite au folio 44, avec 36 pages de vérité terrain au lieu des
dix du premier essai (`python3 outils/premierjet.py`, environ 9 minutes).

Sur les 24 pages où le compte de lignes concorde, le taux d'erreur par
caractère de l'OCR ligne à ligne est de **4,1 % en médiane** — soit deux
caractères faux par ligne de cinquante-cinq. Les dix autres pages
affichent 10 à 85 %, mais ce n'est pas l'OCR qui échoue : ce sont les
pages dont le relevé du fac-similé perd une ligne courte, ce qui décale
la comparaison, plus le tableau du folio 31, qui n'est pas du texte
courant.

Ce que cela change et ce que cela ne change pas :

* les **coupures de ligne** viennent de la géométrie, pas de l'OCR :
  c'est la partie difficile, et elle est déjà fiable ;
* les **lettres** peuvent venir du premier jet : la relecture n'a plus à
  saisir, seulement à corriger deux caractères par ligne ;
* l'**enrichissement**, lui, n'est pas fourni du tout, et **67 % des
  1319 lignes relevées en portent un**. C'est là que passe le temps, et
  les deux classifieurs essayés ont perdu contre la ligne de base (74,6 %
  contre 86,9 % pour le visuel, 64,8 % contre 80,2 % pour le lexical).

Conclusion : le premier jet supprime la saisie, non la lecture. Il permet
de traiter plusieurs folios par tour, mais pas de se passer de l'œil.

## 8 terdecies. Quatre folios en un tour : ce que l'essai a montré

Premier lot de quatre (folios 45 à 48) au lieu d'un. Résultat honnête :
**les contrôles 1 à 10 passent tous**, 1499 débuts de ligne vérifiés, et
le texte des quatre pages est juste du premier coup. Mais deux choses ont
coûté des passes supplémentaires, et ce sont les mêmes deux qui
résistaient déjà à l'unité :

* **le blanc au-dessus d'un titre.** Au folio 46 mon `\VUsaut` estimé
  était trop grand de 89 px, et le bloc de notes — placé, lui, à
  l'ordonnée relevée — s'est retrouvé par-dessus les dernières lignes du
  corps. Le contrôle 2 l'a vu immédiatement (« -os En » au lieu de la
  ligne attendue), mais il a fallu mesurer puis recomposer. **La leçon
  est de mesurer le blanc du titre sur les lignes de base AVANT de
  composer**, comme aux folios 36 et 38, jamais de l'estimer ;
* **le cardage fin.** Les folios 47 et 48 gardent 1,3 et 2,2 mm de
  dérive, avec un profil en deux marches que ni `poser_cardage` ni une
  reprise à la main n'ont réduit.

Conclusion : quatre folios par tour est tenable pour le **texte**, qui
est le gros du travail ; ce qui ne suit pas est le réglage vertical des
pages à titre. Le rythme raisonnable est donc de quatre folios quand
aucun ne porte de titre, deux quand l'un d'eux en porte un.

## 8 quaterdecies. Deux lectures démenties à l'agrandissement

Signalées par l'utilisateur, et instructives dans les deux sens :

* au folio 45, « Plure = pluri kune. » n'est pas la suite de l'alinéa du
  folio précédent : le fac-similé la renfonce de 49 px, soit le
  renfoncement ordinaire. J'avais mis un `\VUcontinue` de trop ;
* aux folios 46 et 47, le mot « ton » n'est pas en petites capitales. À
  taille réelle ses lettres en ont l'air ; à l'agrandissement × 2,4 ce
  sont des bas-de-casse ordinaires.

Le second cas est le pendant exact de celui du folio 35, où le contrôle 9
m'avait corrigé une lecture faite à l'œil. La règle qui se dégage vaut
pour tout le volume : **à taille réelle, la graisse et la casse de ce
caractère ne se jugent pas.** Un doute se tranche à l'agrandissement, pas
autrement.

Troisième occurrence au folio 51, et je m'y suis trompé **deux fois** :
d'abord en composant les trois dernières lignes du corps entièrement en
gras, puis, l'erreur signalée, en les passant entièrement au romain. La
vérité est entre les deux, et c'est exactement la règle d'enrichissement
du volume : les lignes sont romaines, les deux séries de verbes cités —
« venar, arivar, kreskar » et « frapar, donar, lektar » — sont en gras.

La densité d'encre, que j'avais cru pouvoir ériger en critère, ne
tranchait pas : elle donnait 7,3 à 8,9 pour des mots dont les uns sont
gras et les autres romains, parce qu'elle dépend de la forme des lettres
autant que de leur graisse. Ce qui tranche est l'**épaisseur du fût** —
la longueur médiane des séquences horizontales de pixels encrés :

| | fût médian |
|---|---|
| « tam », « kam » (gras, folio 31) | 4,0 à 5,0 px |
| « egaleso » (romain, folio 31) | 3,0 px |
| « frapar, donar, lektar » (folio 51) | 4,0 px |
| « quale en la transitivi » (folio 51) | 3,0 px |

`outils/graisse.py` rend ce verdict amas par amas. **Sa limite est
inscrite dans son en-tête et a été constatée dès le premier emploi** : la
mesure ne vaut que là où le papier est plat. Sur la ligne qui franchit le
pli du feuillet 55, l'outil déclare gras jusqu'aux mots dont on sait
qu'ils sont romains. Un verdict uniforme sur toute une ligne est le signe
qu'elle traverse un pli ou l'ombre de la reliure.

## 8 quindecies. Le folio ôté trop tard (contrôle 10)

Le contrôle 10 ôtait le folio de la liste des lignes composées **entre**
ses deux boucles : celle des fins de ligne travaillait donc alignée, mais
celle des débuts était décalée d'un rang, `lg[k]` répondant pour la ligne
précédente. Le défaut est resté invisible tant qu'aucune page n'avait de
ligne au renfoncement inhabituel ; au folio 50 il a accusé un rang de
tableau d'un « espace parasite » de 120 px qui était en réalité son
renfoncement relevé — l'exemption des rangs ne tombait pas sur la bonne
ligne.

Le folio est désormais ôté une seule fois, avant les deux boucles.

## 8 sexdecies. Le dépistage de la graisse à l'échelle du volume : essai raté

Trois erreurs de graisse signalées en six tours donnaient à penser qu'il
en restait. J'ai donc passé `outils/graisse.py` sur les 46 pages
composées, en confrontant la part d'amas jugés gras à la part de
caractères que j'avais enfermés dans un `\VUgras`.

**L'essai a échoué**, et c'est instructif. Le balayage a signalé 313
lignes, dont les premières au folio 12 — page vérifiée trois fois et
confirmée par le lecteur. Ce ne sont pas 313 erreurs mais un faux positif
systématique, et sa cause se mesure : à 300 dpi l'épaisseur du fût ne
prend que deux valeurs utiles, 3 ou 4 pixels. Les distributions par page
sont indiscernables — médiane 3 à 4, neuvième décile 4,0 — que la page
soit presque toute romaine ou chargée de gras. En suréchantillonnant la
bande d'un facteur 4 on gagne un peu de finesse, pas assez : au folio 51
les mots gras rendent 4,00 et les romains 3,75.

Ce que la mesure sait faire, et qui reste acquis, est de **comparer deux
amas voisins d'une même ligne** : même encre, même papier, même instant
de numérisation. C'est ainsi qu'elle a tranché les verbes cités du
folio 51. Elle ne sait pas juger une ligne dans l'absolu, ni comparer
deux pages.

Le dépistage à l'échelle du volume reste donc à inventer. Le contrôle 9 a
le bon principe — la même mesure des deux côtés, mon encre contre celle
du modèle — et sa faiblesse est ailleurs : son appariement glisse dès
qu'une ligne courte manque au relevé. **C'est là qu'il faut travailler,
et non chercher un meilleur juge de graisse.**

## 8 septendecies. Écrire les frontières d'alinéa dès la composition

Au folio 55 j'ai d'abord laissé des lignes blanches nues, sans marqueur,
en me disant que `poser_cardage` les remplirait. Il ne le peut pas : il
remplace un `\VUblancAlinea`, il n'en invente pas. Résultat, six
frontières sont restées à zéro là où le fac-similé met ses 8 px, et la
page dérivait de 64 px sur sa hauteur — le contrôle 11 l'a vue, mais
après coup.

**La règle est donc d'écrire `\VUblancAlinea` à chaque frontière dès la
composition**, sans se demander si le fac-similé en veut un : l'outil
l'ôtera si la mesure dit zéro, et l'ajustera sinon. Un marqueur de trop
se corrige tout seul ; un marqueur manquant ne se voit qu'à la dérive.

## 8 undevicies. Six folios en un tour (58 à 63)

Le rythme demandé — quatre à six folios par tour — tient, à une
condition : **mesurer tout le lot d'un coup avant d'écrire une ligne.**
Les six feuillets 62 à 67 ont été passés en une commande à
`cardage.py`, `filet.py` et à la géométrie des lignes, puis les dix-huit
bandes d'image lues d'affilée. Aucun des six n'a exigé de retour au
scan, sauf quatre agrandissements ponctuels pour trancher une graisse
douteuse (`-e` du folio 58, `to esas` et `France` des notes) — et les
quatre ont démenti ma première lecture, ce qui confirme qu'un doute de
graisse ne se tranche jamais à la taille de la bande.

Ce lot-là a rendu davantage que six pages : c'est en le composant que
les deux réglages faux du cardage sont sortis (§ 7 quater). Ils étaient
sous les yeux depuis quarante pages, invisibles tant qu'aucune page ne
portait à la fois beaucoup de lignes et un blanc large.

Deux pièges rencontrés, tous deux attrapés par les contrôles :

* **Le `§` écrit `\S{}`.** `texte_nu` ne le rend pas, `pdftotext` si :
  le contrôle 2 signalait un écart qui n'existait pas dans le PDF. Écrire
  le caractère littéral `§`, comme au folio 15.
* **Chaque note est un alinéa.** Aux folios 59, 60, 62 et 63 j'avais
  enchaîné les notes (1), (2), (3)… par des `\nl`, en les prenant pour
  les lignes d'un même bloc. Le fac-similé renfonce le premier mot de
  chacune : ce sont des alinéas. Enchaînées, la dernière ligne de chaque
  note se trouvait justifiée de force — c'est ainsi que le contrôle 10 a
  vu « donema. » tirée à 22 % de la mesure.

---

## 8 vicies. Six autres folios (64 à 69), et une ligne qui manque

Deuxième lot de six. Même méthode qu'au § 8 undevicies : tout mesurer
d'un coup, lire les dix-huit bandes d'affilée, ne retourner au scan que
pour les doutes de graisse. Quatre agrandissements cette fois, et
**les quatre ont démenti ma première lecture** — « diferanta kam ici? »
du folio 65 n'est pas gras, « (Progreso, II, 165.) » du folio 68 n'est
pas italique, « Me ne savas precize... » du folio 69 n'est pas gras. Le
compte est maintenant de huit démentis sur huit. La règle est donc
ferme : **une graisse douteuse ne se tranche jamais à la taille de la
bande**, seulement à l'agrandissement.

Le folio 67 portait le premier titre depuis longtemps, `PREPOZICIONI.`.
Blancs mesurés sur les lignes de base *avant* de composer, comme la leçon
du folio 46 l'exige : 123,3 px au-dessus, 90,4 px au-dessous, d'où 6,92
et 4,14 mm à ajouter au pas. Corps et interlettrage tirés de
`outils/apparat.py 71 --regle PREPOZICIONI. 13 --gras`.

Une ligne du fac-similé échappe encore au détecteur : le `homi.` du
folio 65, deux syllabes en italique au haut d'un bloc de notes, trop peu
d'encre pour franchir le seuil. C'est le septième cas (feuillets 37, 46,
53, 57, 60, 61, 69). La page est composée à la main et les contrôles 9 et
11 la sautent, les comptes divergeant d'une unité. Le dommage reste
borné parce que la ligne manquante est **dans les notes** : `poser_cardage`
n'apparie que les frontières du corps, dont les indices sont tous
antérieurs, et aucun blanc ne glisse. Si un jour la ligne manquante tombe
dans le corps, ce ne sera plus vrai.

---

## 8 unetvicies. Douze folios (70 à 81), et la ligne manquante passe dans le corps

Deux lots de six dans le même tour. Le rythme tient, et les contrôles ont
attrapé tout ce qu'ils devaient attraper. Trois choses valent d'être
notées.

**Le détecteur de lignes a raté quatre lignes de plus, et trois d'entre
elles sont dans le corps.** `kazo.` au folio 76, `yare.` au folio 80,
`longa.` au folio 81 — toutes courtes, toutes en fin d'alinéa, trop peu
d'encre pour franchir le seuil. C'est exactement le cas que j'avais
annoncé comme dangereux au § 8 vicies : tant que la ligne manquante était
dans les *notes*, `poser_cardage` ne s'en apercevait pas, parce qu'il
n'apparie que les frontières du corps, toutes d'indice inférieur. Dans le
corps, tous les indices suivants glissent d'une unité et l'outil poserait
chaque blanc une ligne trop haut, **sans rien signaler**.

Ces trois pages ont donc été cardées **à la main**, sur les lignes de
base, la ligne manquante rétablie à son pas. Le calcul est simple et vaut
d'être écrit une fois : si deux lignes de base successives sont séparées
de 105,9 px là où le pas régulier vaut 41,5, ce n'est pas un blanc de
64,4 px — c'est une ligne manquante *plus* un blanc de 23,0 px. Les
blancs ainsi retrouvés (23,0 à 28,6 px) tombent exactement dans la
fourchette des autres ouvertures de paragraphe numéroté de ces pages,
ce qui les confirme.

**Deux pages sans notes du tout.** Folios 71 et 75 : `outils/filet.py`
rend « filet non trouvé », et c'est ici la bonne réponse, pas un échec.
Le signe qui distingue les deux cas est le pas : une page à notes a un
bloc de pas courts (33 px) ; ces deux-là n'ont que des pas de 39 à 42.

**Un pli du papier faisait accuser une page juste.** Le contrôle 10
signalait au folio 79 une première ligne au fer à gauche alors qu'à
l'agrandissement elle est nettement renfoncée. La cause : une pliure
traverse la marge de gauche du feuillet 83, et le détecteur prend sa
trace pour le début de la ligne. Le remède reprend le raisonnement déjà
employé dans `outils/page.py` pour le folio — **lire en amas, non en
étendue** : un pli donne un amas mince (≤ 7 px) séparé du reste de la
ligne par un blanc bien plus large qu'une espace-mot (≥ 22 px), une
lettre touche ses voisines. Le contrôle ne corrige pas la mesure, il la
**déclare non faite** et le dit. Passé sur les 73 pages, le détecteur ne
se déclenche que sur celle-là.

---

## 8 duoetvicies. Le dépistage des lignes manquantes (`outils/lignes_manquantes.py`)

Six lignes du fac-similé ont échappé au détecteur en vingt-quatre pages :
`homi.` (f69), `kazo.` (f80), `yare.` (f84), `longa.` (f85), `pos til.`
(f86), `pro li.` (f91). Toutes courtes, toutes en fin d'alinéa, toutes
trop pâles pour franchir le seuil d'encre. Je les ai trouvées une à une,
à l'œil, en relisant les bandes — méthode qui marche et **qui ne se
vérifie pas**. Sur les 165 pages restantes, elle finirait par en laisser
passer une, et une ligne absente **dans le corps** décale toutes les
frontières suivantes : `poser_cardage` poserait chaque blanc une ligne
trop haut sans rien signaler.

Elles se signalent pourtant seules. **Un pas double n'est pas un blanc.**
Un pas de 82,8 px là où le pas régulier vaut 41,5 n'est pas un blanc de
41,3 px, c'est une ligne manquante suivie d'un pas ordinaire. Le critère
est la proximité au *double*.

Ce critère seul ne suffit pas, et il a fallu le mesurer pour s'en
apercevoir : passé sur les six cas connus, il n'en trouvait que trois.
Trois corrections l'ont complété, chacune tirée d'un cas réel :

* **Le pas se mesure localement.** Le bloc des notes est composé à
  34,6 px, le corps à 41,5. Juger une ligne de note au pas du corps
  faisait manquer `homi.`, dont le double vaut 69 px et non 83.
* **Une ligne manquante peut être suivie d'un blanc.** `kazo.` et
  `longa.` donnent 105,9 px — ni *p* ni 2*p*. L'outil rend donc les
  **deux lectures** de tout grand pas : « blanc de x » ou « ligne
  manquante + blanc de y ». Il ne tranche pas ; il ne peut pas.
* **Un blanc ne peut pas être négatif.** Sans ce garde-fou, l'outil
  signalait vingt-deux pas pour six feuillets, dont dix-neuf avec un
  « blanc » de −13 à −18 px. Du bruit pur.
* **Un pas se mesure entre deux lignes, donc la dernière échappe au
  test.** `pos til.` termine sa page : rien ne la suit. Elle se voit à
  l'encre restant **sous** la dernière ligne détectée — 868 px là où
  elle manque, 4 à 65 px sur les feuillets sains.

Ce qu'il vaut, mesuré : sur les six feuillets où une ligne manque
vraiment, il les trouve **tous les six** ; sur six feuillets sains déjà
composés et vérifiés (70 à 75), il signale **sept faux positifs**. Ce
n'est donc pas un verdict, c'est un dépistage : il ramène la recherche de
« relire chaque ligne de chaque page » à « vérifier un endroit par
page ». Le verdict « double net, aucun blanc » s'est jusqu'ici toujours
révélé juste ; les « deux lectures » se tranchent à l'œil.

**À lancer sur tout un lot avant de composer, jamais après.**

*Note de fonctionnement* : la suite complète dépasse maintenant deux
minutes (101 pages, douze contrôles, un rendu à 300 dpi par page). La
lancer avec un délai large, ou par contrôle isolé —
`python3 outils/controles.py 12` — pendant la composition d'un lot.

---

## 8 teretvicies. Une bande peut en cacher deux (folio 87)

Le dépistage des lignes manquantes a payé dès son premier emploi : il a
trouvé `tismo.` au folio 86 et `pro li.` au folio 87, cette dernière avec
le verdict le plus sûr qu'il rende — « double net, aucun blanc », 82,8 px
pour un pas local de 41,5. Les deux pages sont cardées à la main.

Mais le folio 87 a fait échouer deux contrôles à la fois, et le défaut
n'était **pas** dans la page. Le contrôle 10 l'accusait d'un `\VUcontinue`
de trop ; le contrôle 11 y voyait 48 mm… 48 px de dérive. Rendue, la page
est juste : « 105. » est bien renfoncé.

La cause est dans le découpage de MA page composée, non dans le modèle.
`cache.compose` sépare les lignes sur les rangées **sans** encre. Il
suffit qu'un jambage touche l'ascendante de la ligne suivante pour
qu'aucune rangée ne soit vide : les deux premières lignes du corps se
sont soudées en une seule bande, qui a pris l'abscisse de la **seconde**
— au fer à gauche. Le fac-similé ne montre pas le défaut, son
interlignage étant plus large : c'est un artefact de ma composition, et
il se corrige à la source plutôt que dans chaque contrôle.

Toute bande sensiblement plus haute que la médiane de la page est donc
fendue à la rangée la moins encrée de sa partie centrale. Avec un
garde-fou, mesuré lui aussi : posé sans lui, le fendeur a coupé les
**accolades** du tableau du folio 31 et rendu un fragment d'accolade à
+21 px de la marge — que le contrôle 10 a aussitôt signalé, à juste
titre. On exige donc que chaque morceau porte au moins 40 % de l'encre
d'une ligne médiane. Un fragment d'accolade n'y arrive pas, la bande
reste entière, et l'on préfère une bande soudée — que les contrôles
savent signaler — à une bande inventée.

Le gain se mesure : les débuts de ligne vérifiés passent de 2834 à 2995,
et le contrôle 11 couvre 56 pages au lieu de 50, des pages entières
n'étant plus écartées pour cause de comptes divergents.

---

## 8 quateretvicies. La fenêtre du détecteur de filet commençait trop bas

Le dépistage des lignes manquantes s'est retourné contre moi au premier
lot suivant : sur les feuillets 93 et 97, il annonçait un « pas local de
33,1 px » pour des lignes de **corps**, qui en valent 41,5, et concluait
à trois lignes manquantes imaginaires.

La cause remonte à `outils/filet.py`. Privé du filet, le pas local
retombe sur la médiane de **toute** la page — qui, sur une page chargée
de notes, vaut celui des notes. Or le détecteur de filet échouait
précisément sur ces deux feuillets-là.

**Premier remède, essayé et rejeté.** Élargir la fermeture morphologique
de 7 à 11 px les trouve : le détecteur passe de 20 à 16 échecs sur 93
feuillets. Mais il rend alors de **faux** filets — au feuillet 93,
`y = 1680` sur 140 px là où le vrai est à 782 avec ses 213 px
réglementaires : une ligne de texte soudée passait pour un filet. Un
détecteur qui se trompe en silence vaut moins qu'un détecteur qui échoue,
et le remède est écarté.

**La vraie cause.** La fenêtre de recherche partait de 0,45 × H : elle
supposait que le bloc des notes occupe au plus la moitié inférieure de la
page. C'est vrai de presque toutes — mais le feuillet 97 est aux trois
quarts en notes et son filet tombe à 0,29 × H ; celui du 93 à 0,40 × H.
Fenêtre ramenée à 0,25 × H, **onze** feuillets sont récupérés (22, 33,
36, 51, 53, 65, 69, 73, 74, 93, 97) et les échecs tombent de 20 à 9.

La vérification est indépendante et vaut d'être notée : quatre de ces
onze filets — ceux des feuillets 65, 69, 73 et 74 — avaient été relevés
**à la main** lors de leur composition, à 926, 638, 859 et 879 px. Le
détecteur corrigé rend exactement ces quatre valeurs. Ce n'est pas moi
qui confirme l'outil, ce sont deux mesures indépendantes qui concordent.

Leçon générale, la troisième du même genre après le mode arrondi (§ 7
quater) et le pli du papier (§ 8 unetvicies) : **quand un outil échoue,
chercher son hypothèse cachée avant d'élargir ses seuils.** Élargir le
seuil traitait le symptôme et fabriquait des faux positifs ; l'hypothèse
fausse — « les notes sont dans la moitié basse » — était réparable
exactement.

---

## 8 quinetvicies. Ce que seule la juxtaposition attrape

Les folios 88 et 89 portaient chacun une ligne invisible au détecteur —
`sur...).` et `S. ó, ú.` — l'une et l'autre annoncées par
`outils/lignes_manquantes.py` avant que je compose, et vérifiées à
l'agrandissement. C'est le régime de croisière voulu : l'outil dit où
regarder, l'œil tranche, la page est cardée à la main.

Deux fautes ont pourtant survécu à tous les contrôles automatiques, et
il faut dire pourquoi.

* **`Sufias` pour `Suficas`** (folio 88). Aucun contrôle ne pouvait la
  voir : le contrôle 2 compare mon PDF à **mon propre relevé**, et les
  deux portaient la même faute. C'est la juxtaposition du contrôle 8 —
  fac-similé et composé côte à côte — qui l'a rendue visible, puis
  l'agrandissement qui l'a confirmée.
* **`rempl-/sesas` pour `rempla-/sesas`** (folio 89). Le contrôle 3
  vérifie que chaque `\cc` tombe entre deux lettres et respecte D. 485 —
  ce que les deux coupures font. Le `a` est simplement effacé par le
  scan, et seul l'agrandissement montre qu'il y avait quelque chose.

La leçon n'est pas nouvelle mais elle mérite d'être écrite : **les
contrôles vérifient la fidélité du composé au relevé, jamais celle du
relevé au fac-similé.** Cette seconde fidélité-là n'a qu'un juge, la
juxtaposition, et elle se regarde page par page. Ne pas la sauter sous
prétexte que les douze contrôles passent.

Le folio 110 l'a confirmé une fois de plus, et pour la **graisse** cette
fois : j'y avais composé en gras tout un alinéa (« Remarkez, ke la
propoziciono… ») et l'expression « por ke », que le fac-similé donne en
romain. Les douze contrôles passaient. Seule la juxtaposition l'a montré,
et l'agrandissement l'a confirmé — huitième et neuvième démentis d'une
lecture de graisse sur neuf.

---

## 8 sesetvicies. Une bande soudée, et l'espace à la française

Le dépistage a gagné un troisième test, et le contrôle 2 a perdu un faux
échec. Les deux viennent du même lot.

**Une bande peut en cacher deux, du côté du fac-similé aussi.** J'avais
réparé ce défaut dans `cache.compose` pour ma page composée (§ 8
teretvicies) sans voir qu'il valait aussi pour le modèle. Au feuillet 97,
la dernière bande mesure 57 px pour une médiane de 27 : elle porte les
deux dernières lignes de la note (17). Ni le pas double ni l'encre de
queue ne la voient — le pas la compte pour une seule ligne, et rien ne la
suit. `lignes_manquantes.py` signale désormais toute bande sensiblement
plus haute que la médiane locale. Passé sur dix feuillets déjà composés
et vérifiés (70 à 79), il n'en signale aucune ; sur le 97, il trouve la
bonne.

**L'espace à la française faisait échouer deux pages justes.** Le source
écrit `if;` ; c'est `\VUespacePonct` qui pose l'espace au moment de
composer. Le relevé, lui, lit le source et rend `if;`. Restait
`pdftotext`, qui n'annonce l'espace que lorsqu'elle dépasse son seuil
géométrique : après une lettre romaine il ne la voit pas, après une
**italique** — dont la correction s'ajoute à l'espace — il la voit. D'où
deux échecs aux folios 90 et 91, `E. if ;` contre `E. if;`, sur des pages
parfaitement justes. Quatre-vingts pages avaient passé par chance.

`_norm` normalise donc l'espace devant `; : ! ?` des **deux** côtés, comme
elle le faisait déjà devant `,` et `.`. Ce que cela coûte se nomme : le
contrôle ne peut plus voir une espace à la française manquante. Mais elle
ne peut pas manquer sur *une* ligne — elle vient d'une macro posée une
fois pour tout le volume, vérifiée à l'œil au folio 12. Un défaut global
resterait visible, un défaut local est impossible : la normalisation ne
masque donc rien de réel.

Troisième `\S{}` écrit pour `§` (après les folios 59 et 90) : le relevé
ne le rend pas, `pdftotext` si. Écrire toujours le caractère littéral.

**Le folio 93 a cumulé les trois défauts du détecteur** — filet à 0,29 H,
ligne `hike.` invisible, dernière bande soudée — et les trois ont été
annoncés par `lignes_manquantes.py` avant que je compose. C'est
exactement ce que l'outil est là pour faire, et c'est la première page
où il l'a fait seul, sans que j'aie rien cherché à l'œil.

Reste une faute qu'il ne pouvait pas voir et que le contrôle 10 a prise :
j'avais de nouveau enchaîné les dix-sept notes par des `\nl` au lieu de
les traiter en alinéas. Le fac-similé renfonce le premier mot de chacune.
Troisième récidive (folios 59-63, 74, 93) : **dans un bloc de notes,
chaque note est un alinéa, jamais une ligne de plus.**

---

## 8 septetvicies. Le deuxième tableau du volume (folio 94), et une limite du dépistage

Le folio 94 ouvre la matière des nombres : un titre `NOMBRI.`, et le
deuxième tableau du volume après celui du folio 31. Celui-ci est plus
simple — quatre rangs, deux colonnes, et des **points de conduite**. Les
abscisses se relèvent comme au folio 31, en amas, la marge du bloc à
x = 225 px : les mots à 7,7 mm, la première colonne de chiffres à
50,6 mm, la seconde à 69,3 mm, et l'en-tête à 45,8 et 73,4 mm.

Les points, eux, tombent sur une **grille régulière** de pas 4,68 mm
(21,61 / 26,28 / 30,96 / 35,63 / 40,30 mm) : chaque rang porte ceux qui
suivent son mot — cinq pour « Miliono », trois pour « Quadriliono ». Un
des points de la deuxième rangée est trop pâle pour être mesuré ; la
grille dit où il est, et c'est plus sûr que la mesure.

**Une limite du dépistage, nommée.** `lignes_manquantes.py` a signalé ici
deux pas doubles, aux lignes 6 et 7. Ce ne sont pas des lignes absentes :
ce sont les blancs du **titre**. Un titre précédé d'un blanc de 40 px
donne un pas de 82 px, que le test lit comme un double. L'outil ne peut
pas les distinguer — et c'est précisément pourquoi il rend deux lectures
au lieu de trancher. Le réflexe à garder : sur une page qui porte un
titre, les deux pas qui l'encadrent sont toujours signalés, et ce sont
toujours des blancs.

Quatrième `\VUcontinue` de trop (après les folios 45, 55 et 21), attrapé
par le contrôle 10 comme les trois précédents. Le contrôle 2 a par
ailleurs révélé que `pdftotext` pose une espace **après un exposant**,
même devant une parenthèse fermante : `(1,000,000^2 )`. `_norm` la
normalise désormais comme elle le faisait déjà devant `,` et `.` — le
contrôle 6 vérifie par ailleurs qu'aucune ligne ne commence par une
parenthèse fermante, donc rien n'est masqué.

---

## 8 duodetricies. Contrôle 12 — chaque note est un alinéa

Quatre récidives de la même faute (folios 59-63, 74, 93, 106) : les notes
d'un bloc enchaînées par des `\nl` au lieu d'être traitées en alinéas. Le
fac-similé renfonce le premier mot de chacune. Le contrôle 10 la
rattrapait à chaque fois, mais **après coup et par un symptôme indirect**
— « le relevé la donne pleine mais elle ne fait que 17 % ». On mesure
donc la chose elle-même : le fac-similé renfonce *n* lignes du bloc, le
source doit y compter *n* alinéas.

Écrit, le contrôle a trouvé **deux fautes que rien n'avait vues** — folios
101 et 104, où deux notes étaient enchaînées. Le contrôle 10 ne pouvait
pas les voir : leurs lignes ne sont ni trop courtes ni trop longues, elles
sont simplement au mauvais endroit.

Trois faux positifs ont dû être écartés avant cela, et chacun a appris
quelque chose :

* **Un alinéa ouvert par `\VUcontinue` n'est pas renfoncé** — c'est la
  suite d'une note commencée au folio précédent. Quatre pages justes
  accusées.
* **Une bande soudée fausse l'abscisse** : soudée à sa voisine, une bande
  prend le `x0` de la plus à gauche, et une ligne renfoncée passe pour
  être à la marge. La page est déclarée non jugée.
* **Une trace parasite dans la marge aussi.** Au folio 29, `Decido 586` se
  mesure à +7 px là où l'agrandissement la montre renfoncée comme ses
  deux voisines : deux mouchetures de 2 et 6 px traînent dans sa marge.
  Le détecteur écrit pour le pli du folio 79 ne les voyait pas — il
  n'examinait que l'amas de tête. **Les traces vont par plusieurs** : il
  saute désormais tous les amas minces avant de mesurer le blanc.

C'est la troisième fois qu'une mesure d'abscisse est défaite par de la
saleté ou un pli, et la troisième fois que le remède est le même : lire
en amas, jamais en étendue, et déclarer non mesuré plutôt que d'accuser.

**Quatrième faux positif, et il portait sur la marge elle-même.** Le
contrôle prenait la marge du bloc pour le **minimum des abscisses des
lignes de note** — ce qui suppose qu'au moins une ligne du bloc soit au
fer à gauche, c'est-à-dire qu'au moins une note occupe deux lignes. Au
folio 114 les deux notes tiennent chacune sur une ligne : toutes deux
renfoncées, le minimum *valait* le renfoncement, l'écart tombait à zéro,
et le contrôle accusait de `\nl` une page qui n'en portait pas.

Deux remèdes ont été essayés, et le premier était pire que le mal :

* **Médiane des abscisses du corps** : vingt et une pages justes mises en
  échec. Le corps du folio 34 est une liste dont seize lignes sur vingt
  sont renfoncées de 52 px — leur médiane *est* le renfoncement.
* **Constante du recueil** : impossible. Le rognage suit le bord du
  papier et non la justification, si bien que la marge oscille de 49 à
  280 px selon le feuillet, recto et verso alternés.

La marge se mesure donc page à page et sur **toutes** les bandes, tête de
page exceptée : corps ou notes, une page en porte toujours quelques-unes
au fer. On en prend le **décile** et non le minimum, pour qu'une saleté
isolée ne la tire pas vers la gauche ; et si le minimum s'en écarte de
plus de 10 px, quelque chose traîne hors justification et la page n'est
pas jugée. Les 68 pages à notes passent.

La leçon vaut plus que le correctif : **une référence prise à l'intérieur
de l'échantillon qu'on mesure s'effondre dès que l'échantillon est
homogène.** Elle valait pour le minimum pris dans les notes ; elle valait
encore pour la médiane prise dans un corps tout renfoncé.

---

## 8 undetricies. L'ornement de fin de partie

Le folio 114 ferme la première partie, et la juxtaposition l'a montré ce
qu'aucun contrôle ne cherchait : sous le bloc de notes, dans le blanc,
**un filet court et centré**. Rien ne le signalait — les contrôles
comparent le composé au relevé, et le relevé ne le portait pas.

Mesures au feuillet 118 : 305 px = **25,8 mm**, centre à 766 px quand le
milieu de la justification est à 766,5 — centré, donc. Son profil
d'encre est celui du filet de note (pic à 209 contre 193, même
demi-largeur de deux rangées) : c'est le même filet maigre, seule la
longueur change. Il est distant du filet de note de 275 px = 23,3 mm, et
c'est ainsi que son ordonnée a été posée, faute d'un rognage mesuré pour
ce feuillet : 147,14 mm. Le composé le rend à 275 px du filet de note, à
moins d'un pixel.

D'où `\VUornement{ordonnée}`, bâti comme `\VUnotes` — placé en tête de
page, de hauteur nulle, il ne pousse rien.

Deux choses à retenir :

* **Les contrôles ne cherchent que ce qu'on leur a décrit.** Un filet que
  le relevé ignore est invisible à tous les douze. Seule la juxtaposition
  le montre, et il faut regarder **le blanc** de la page autant que son
  texte.
* Ajouter une macro muette oblige à l'inscrire dans `MUETTES` de
  `controles.py`, sans quoi son argument se lit comme du texte : le
  contrôle 2 a ouvert le folio 114 sur une ligne « 147.14mm ».

Le second ornement du volume est à attendre à la fin de la deuxième
partie, et ainsi de suite : à chaque fin de partie, regarder le blanc.

---

## 8 vicies. Le faux-titre de la deuxième partie (feuillets 119-120)

Le feuillet 119 est une page d'apparat, bâtie comme le faux-titre du
volume : trois lignes placées chacune à son ordonnée mesurée, de hauteur
nulle, plus le filet court. Le feuillet 120 est blanc — le détecteur n'y
trouve aucune ligne, comme au feuillet 6.

**La graisse de `VORTIFADO`.** À première vue la ligne est grasse : elle
est plus noire que ses deux voisines. Elle ne l'est pas, et les deux
mesures qui le montrent valent d'être retenues.

* Les rapports fût/capitale de la page — 0,140, 0,175, 0,160 — tombent
  tous dans la fourchette du faux-titre du feuillet 5, dont les trois
  lignes sont romaines et donnent 0,152, 0,167 et 0,146. **Le fût ne
  sépare rien**, une fois de plus.
* Ramenée par interpolation à la hauteur de capitale de `LINGUO
  INTERNACIONA IDO`, la ligne lui est superposable : mêmes empattements,
  même O, même R. C'est le même romain, plus grand.

Ce qui trompe l'œil, c'est le corps : 14,17 pt contre 10,10 et 8,86 pt
sur la même page. **Une ligne plus grande paraît plus grasse.** C'est la
dixième fois qu'une graisse jugée à vue se révèle fausse à
l'agrandissement, et la première où la cause est la taille.

**L'interlettrage d'`apparat.py` demande une retouche sur le composé.**
L'outil déduit l'interlettrage de la largeur mesurée et d'une largeur nue
estimée par une composition d'essai. Cette estimation se dégrade quand la
ligne porte beaucoup de blancs de mot : `PER DERIVO O PER KOMPOZO` en
compte quatre et sortait 2,54 mm trop courte, soit 4,3 %. Corrigés sur le
composé (201 → 219 et 227 → 261), les quatre écarts de la page tombent à
0,08, 0,00, 0,08 et 0,51 mm — mieux que le faux-titre du volume, déjà
accepté, qui est à 0,26, 0,42 et 1,27 mm.

La règle générale : **`apparat.py` donne un point de départ, pas une
valeur** ; toute ligne d'apparat se remesure sur le composé.

---

## 8 unvicies. Les titres, et le biais d'`apparat.py`

Six folios composés d'un coup (117 à 122) ont apporté **neuf lignes de
titre**, plus que tout le reste du volume réuni. Trois choses en sont
sorties.

**Le folio manquant.** Le folio 117 ouvre la deuxième partie et **ne
porte pas de folio courant** : la tête de page est nue, vérifié à
l'agrandissement. Son champ folio reste donc vide. À l'inverse le folio
122 en porte un que le détecteur de lignes **n'a pas vu** — la première
bande de sa géométrie est le titre `AFIXI.`, non le folio. Les deux cas
se sont présentés dans le même lot, en sens contraires : **la tête de
page se regarde, elle ne se déduit pas du relevé géométrique.**

**Le sous-titre.** Sous `DERIVADO PER AFIXI.` et sous `REGULI DI
DERIVADO *.`, le fac-similé pose des lignes centrées en **bas de casse
italique, au corps du texte courant** — hauteur de capitale 21 px comme
les lignes de corps, contre 29 px pour le titre qui les surmonte.
`\VUtitre` les composerait en demi-gras capitales. D'où `\VUsoustitre`,
même macro sans la fonte grasse. Il a fallu l'inscrire dans `APPARAT` de
`controles.py`, faute de quoi le contrôle 2 lisait ses mesures comme du
texte.

**`apparat.py` surestime l'interlettrage du demi-gras d'environ 6 %.**
Les six titres en capitales sont sortis de 0,76 à 3,22 mm trop larges,
soit un écart constant de −32 à −48 millièmes de cadratin à retrancher.
Le biais n'avait jamais sauté aux yeux parce que jusqu'ici les titres
venaient un par page. Corrigés sur le composé, les neuf titres tombent à
0,51 mm au pire, et sept d'entre eux sous 0,2 mm.

**Piège de mesure, à ne pas refaire :** j'ai d'abord voulu corriger en
comparant la **largeur de boîte** LaTeX (`\settowidth`) à la largeur
mesurée au fac-similé. Les deux ne sont pas commensurables — la boîte
contient les approches latérales et l'interlettrage traînant du dernier
caractère, le fac-similé ne donne que l'**encre**. La correction se
mesure sur la page composée, jamais sur une boîte.

---

## 8 duovicies. La rousseur et la lettre cassée

Six folios de plus (123 à 128), tous des pages de corps sans titre. Deux
choses en sont sorties, l'une sur l'outil, l'autre sur le livre.

**Le test de queue s'est encore trompé, deux fois de suite.** Aux
feuillets 128 et 129 il annonçait « dernière ligne manquante probable »
sur 549 et 764 px d'encre sous la dernière ligne détectée. Agrandie, il
n'y a là que de la **rousseur** — des piqûres de papier, denses mais
sans structure de ligne. C'est la deuxième famille de faux positifs de ce
test après le folio 101, et la leçon ne change pas : **le dépistage
signale, il ne tranche pas.** Un signalement se lit au fac-similé avant
de composer quoi que ce soit.

En regard, le verdict **« double net, aucun blanc »** a de nouveau eu
raison : au feuillet 132 il annonçait une ligne perdue dans le bloc de
notes, et elle y était — `IV, 68.)`, deuxième et dernière ligne de la
note (2), longue de 160 px seulement. Le détecteur perd les lignes très
courtes. Ce verdict-là ne s'est encore jamais trompé.

**Une lettre cassée n'est pas une coquille — mais on transcrit quand
même ce qui est imprimé.** La note (4) du folio 128 porte `automooilo`.
Agrandi dix fois, le constat est net : la lettre litigieuse n'a **aucune
encre au-dessus de la hauteur d'x**, alors que la hampe du `l` voisin,
huit pixels plus loin, et le point du `i` s'impriment noirs et pleins.
C'est un `o`. Que la cause soit une sorte cassée dans la casse du
compositeur ou une erreur de composition, la transcription diplomatique
donne la page telle qu'elle est et signale l'écart — elle ne restitue pas
un `b` que le papier ne porte pas.

---

## 8 tervicies. Le premier démenti du « double net », et deux erreurs à moi

Six folios de plus (129 à 134). Le lot a démenti deux choses que je
tenais pour acquises, et l'une des deux était mon propre travail.

**« Double net, aucun blanc » a enfin tort.** Le verdict n'avait jamais
failli en cent vingt pages. Au feuillet 136 il annonçait une ligne
perdue ; le profil d'encre sur **toute la largeur de la page** donne zéro
pixel encré des rangées 768 à 819, deux poussières exceptées. La cause
est identifiée et elle est structurelle : le blanc qui **précède** un
titre centré vaut ici presque exactement deux pas, ce que le dépisteur
lit comme un double net sans blanc. Le verdict reste le plus sûr des
trois, mais il n'est plus infaillible, et **la page à titre est sa zone
aveugle**.

**Un cadrage qui commence après la marge fait disparaître un mot.** Le
dépisteur signalait de l'encre sous la dernière ligne du feuillet 137.
Je l'ai agrandie et déclarée jambage — mon cadrage partait de x = 120
quand la marge de la page est à x = 71. Le mot était coupé hors du
cadre ; je n'en voyais que la fin, qui ressemble en effet à une descente
de jambage. Le releveur, lui, a mesuré l'encre à x 71–160 et l'a lue :
c'était un mot entier, seul sur sa ligne. **Un cadrage de vérification
part toujours de la marge de la page, jamais d'une valeur ronde.**

**Le blanc d'un titre est l'excès, pas l'excès moins le pas.** Aux
feuillets 135 j'ai posé 4,13 mm et 0,85 mm là où il fallait 7,74 et
4,45 : j'avais retranché le pas une seconde fois d'une valeur qui
l'était déjà. Le dépisteur donne le blanc, `\VUsaut` le prend tel quel.

**Ce qui reste ouvert, et pourquoi je ne l'ai pas forcé.** Deux pages du
lot gardent une dérive : le folio 130, dont le titre ouvre la page et
tombe 2,54 mm trop bas, et le folio 131, dont la dérive s'accumule ligne
à ligne jusqu'à 4,70 mm malgré `\VUinterlignePage`. J'ai essayé un
`\VUsaut` négatif au folio 130 : la juxtaposition montre le titre venu
buter dans le folio courant, c'est-à-dire un remède pire que le mal.
Je l'ai retiré. **Une page à titre en tête n'obéit pas au même modèle
vertical que les autres, et ce modèle reste à établir** — sur mesures,
pas sur essais.

---

## 8 quatervicies. Douze folios d'un coup, et ce que la panne a appris

Le lecteur a demandé douze folios. Les douze agents lancés ensemble ont
**tous été tués par une surcharge serveur** (529) après avoir dépensé
près d'un million de jetons, et leurs transcriptions ont été perdues :
`SendMessage` répond « No transcript found ». Relancés **par vagues de
quatre**, les douze ont abouti sans un seul échec.

**La leçon est opérationnelle et vaut d'être retenue : quatre agents en
parallèle passent là où douze échouent.** Le débit réel est meilleur en
trois vagues de quatre qu'en une vague de douze, puisqu'une vague perdue
est intégralement à refaire.

**Cinq lignes invisibles retrouvées sur ce lot, toutes très courtes.**
C'est désormais la signature du défaut : le détecteur perd les lignes de
moins de 200 px, et le dépisteur les déclare « sans blanc » parce que
leur encre par rangée tombe à 30 px là où une ligne pleine en donne 300.
La consigne de relevé le dit maintenant explicitement, et deux releveurs
ont trouvé leur ligne sur ce seul indice. L'une d'elles n'était **pas
signalée du tout** (feuillet 147) : elle a été trouvée parce que le
compte des lignes ne tombait pas juste.

**Un filet que l'outil ne voit pas.** Au feuillet 143 le filet des notes
est si pâle qu'il ne devient continu qu'à un seuil de 210, quand le
détecteur seuille à 185 — d'où « filet introuvable » et l'impossibilité
de dépister la page. Trouvé au profil d'encre, il est à sa place
ordinaire, long de 210 px. **Un filet introuvable n'est pas un filet
absent** ; c'est un seuil trop haut.

**Ce qui reste ouvert.** Le contrôle 10 signale au folio 136 un
`\VUcontinue` de trop : le fac-similé donnerait la première ligne à
+60 px de la marge, le composé à +10. Le releveur soutient que le +60
est un artefact — la ligne commence par un signe « = » très pâle dont le
détecteur ne saisit que la moitié droite. L'agrandissement va dans son
sens, mais la mesure au pixel est brouillée par l'ombre de reliure de ce
feuillet. **Je laisse le contrôle en échec plutôt que de trancher sur
une mesure que je sais contaminée.** [Measured on the photographed spread on
5 December 2026: the line is flush, 1 px left of the margin, and its
« = » is the palest glyph that opens a line on the page. The +60 is the
detector's, and the transcription stands; the flag stays until the check
is changed. See « The first line of folio 136 is flush », at the end.]
[Changed on 7 December 2026: check 10 reads the « = » on the scan's
image and notes the page. On the scan the « = » is not pale -- darkest
pixel 0 -- but thin, and the line detector leaves it out. See « Check 10
reads the ink the mask leaves out ».]

---

## 8 quinvicies. Seize folios, et un filet perdu pour un pixel

Seize folios en quatre vagues de quatre — la cadence trouvée au lot
précédent, après qu'une vague de douze eut été entièrement perdue. Les
quatre vagues ont abouti sans un échec.

**Le filet perdu pour un pixel.** Trois feuillets du lot étaient déclarés
« filet introuvable », donc non dépistables. Le relevé du feuillet 162 a
trouvé le filet à la main *et* diagnostiqué la cause dans
`outils/filet.py`. Le test « rien d'autre sur la ligne du filet » sommait
l'encre jusqu'à `span[1]`, borne que `text_region` ne rogne pas toujours :
la tranche du feuillet voisin comptait comme de l'encre. Le total sortait
à **7 pour un seuil de 6** — un pixel de trop. Une marge de 25 px retirée
à droite récupère le feuillet 162 (à l'ordonnée exacte mesurée à la main)
et le feuillet 164.

**Deux feuillets restent hors de portée, et pour une autre cause : le
filet y est trop pâle.** Au feuillet 143 il ne devient continu qu'à un
seuil de 210, au feuillet 163 qu'à **220**, quand l'outil seuille à 185.
Les deux ont été mesurés à la main. Abaisser le seuil global serait
tentant et dangereux — il ferait passer du texte pour du filet. On note
donc la limite plutôt que de la forcer.

**Neuf lignes invisibles retrouvées**, toutes très courtes, deux d'entre
elles sans qu'aucun dépistage les ait signalées — trouvées parce que le
compte des lignes ne tombait pas juste.

**Une ligature parasite.** Le folio 150 cite le suffixe `-ij-` ; la fonte
le composait en **ĳ**, la ligature néerlandaise. Le contrôle 2 l'a vu.
Rompue par `\/`. À surveiller partout où le livre cite `ij`.

**Une exception admise au contrôle 3.** Le folio 160 coupe
`flor(kultiv)isto` entre `flor-` et sa parenthèse ; le tiret est bien
imprimé, vérifié à l'agrandissement. La règle D. 485 ne parle que de
syllabes et ne prévoyait pas la parenthèse. Le contrôle l'admet
désormais en tête de suite, le reste de la règle valant toujours.

---

## 8 sesvicies. Le filet manqué pour deux raisons différentes

Quatre folios de plus (163 à 166), et une leçon d'outil qui vaut d'être
notée parce que je m'y suis trompé.

**Le filet du feuillet 169 n'était pas trop pâle.** Aux feuillets 143 et
163, la cause était le seuil — le trait n'y devient continu qu'à 210 et
220 quand l'outil seuille à 185. J'ai supposé la même cause ici. Le
releveur a montré que non : au seuil ordinaire le filet passe déjà le
test de longueur (186 px), et c'est le **test du reste** qui le rejette.
Deux saletés à x 1301-1335 — la tranche du feuillet voisin — donnent
`reste = 23` pour un seuil de 6, alors que la colonne de texte s'arrête
vers 1170. La marge fixe `BORD = 25`, posée après le feuillet 162, ne
suffit pas à cette distance.

**Deux causes distinctes derrière le même message d'erreur.** « Filet
introuvable » recouvre au moins un problème de seuil et un problème de
borne droite. Les confondre conduit à corriger la mauvaise.

**Et le remède évident ne marche pas.** J'ai essayé de remplacer la marge
fixe par une borne mesurée — la dernière colonne portant de l'encre sur
au moins vingt rangées. Le détecteur a alors échoué sur **tous** les
feuillets, y compris ceux qu'il trouvait auparavant. Je n'ai pas cherché
plus loin et j'ai remis l'état antérieur : `BORD = 25` retrouve les
feuillets 162, 164 et 169, et laisse le 143 et le 163 au relevé manuel.
**Un outil qui marche pour trois pages sur cinq vaut mieux qu'un outil
cassé pour cinq sur cinq**, et la borne juste reste à trouver.

---

## 8 septvicies. Seize folios, et la troisième cause du filet perdu

Seize folios en quatre vraies vagues de quatre. **La leçon de méthode du
tour précédent était la bonne, et je l'avais mal appliquée** : décrire une
vague puis n'envoyer qu'un agent ne parallélise rien. Quatre appels dans
*un seul message* s'exécutent ensemble ; c'est ce qui a permis les seize.

**« Filet introuvable » recouvre TROIS pannes distinctes.** Aux deux
déjà connues — seuil trop haut (feuillets 143, 163, 173, 175, 177) et
saleté hors colonne (169) — le feuillet 180 en ajoute une troisième :
**le filet est au-dessus de la fenêtre de recherche**. `filet.py` part de
0,25 H ; sur cette page presque vide, qui clôt la deuxième partie, le
bloc de notes remonte à y = 377 quand la fenêtre commence à 520. Le filet
passe les deux tests — il n'est jamais examiné. Le même message d'erreur
a donc maintenant trois causes, et chacune appelle un remède différent.

**Un contrôle qui plante ne vérifie plus rien, et il l'a fait en
silence.** Le contrôle 9 levait une exception sur le feuillet 182, verso
blanc : le fac-similé y porte sept bandes parasites (pli, bord de page)
quand le composé n'a aucune ligne, et `larg.max()` sur un tableau vide
arrête le contrôle **entier**. Il ne jugeait donc plus aucune page du
volume. Corrigé par une garde explicite.

**Les pages d'appendice n'ont pas de notes**, et il fallait le prouver
plutôt que le supposer : les releveurs ont vérifié le profil d'encre aux
trois seuils sous la dernière ligne. Ce qui apparaît à 210 et 220 est le
fond du papier, uniforme, sans structure — pas un filet.

**Neuf lignes invisibles retrouvées**, toutes très courtes. L'une d'elles
valide la correction de cadrage tirée du feuillet 137 : le signalement
« encre sous la dernière ligne » s'était révélé trois fois de la rousseur,
et une fois un mot entier que j'avais pris pour un jambage faute d'avoir
cadré à gauche de la marge. Le releveur, cadrant 47 px avant la marge,
l'a lu sans hésiter.

---

## 8 duodetricies. L'astérisme, et ce qu'un ornement neuf coûte

Quatre folios seulement ce tour-ci, et il faut dire pourquoi : **un
ornement inconnu du volume a mangé le temps de trois vagues.**

Le folio 186 porte un **astérisme** — trois astérisques en triangle,
entre deux alinéas, là où la première partie se contentait d'un filet.
Mesures : les deux astérisques bas à x 798 et 858, celui du haut à 828,
soit exactement leur milieu ; un vrai triangle isocèle, centré sur la
justification. D'où `\VUasterismo`.

**Trois erreurs successives, qui valent d'être notées parce qu'elles
tiennent toutes au même malentendu.**

1. *L'ordonnée brute du scan.* J'ai posé l'ordonnée lue sur l'image
   préparée, sans le décalage de rognage propre au feuillet. L'ornement
   est tombé en plein texte. L'ordonnée d'un élément placé se calcule
   **toujours** relativement à la première ligne de corps de la même
   page, jamais en absolu sur le scan.
2. *Le `\baselineskip` dans le vbox.* Ma macro plaçait le second rang
   par `\vskip \VUasterismoHaut - \baselineskip`, ce qui mêlait un
   réglage mesuré à un ressort ambiant. `\offinterlineskip` et un
   `\vskip` nu font ce qu'on croit qu'ils font.
3. **La faute de fond : un ornement de hauteur nulle n'ouvre pas son
   blanc.** `\VUasterismo` ne pousse rien, comme `\VUornement` ; mais
   l'astérisme, lui, est *dans le flux* du fac-similé et y occupe
   82,5 px. Sans `\VUsaut`, tout le texte qui suit remontait, et
   l'ornement, posé juste, chevauchait des lignes qui n'étaient pas à
   leur place. **Un élément placé absolument suppose que le flux réserve
   sa place** : les deux vont ensemble, et je les avais dissociés.

Reste une limite consignée plutôt que forcée : le contrôle 2 lit les
astérisques comme la fin de la ligne précédente, l'ornement tombant à sa
hauteur. Même famille que le `FINO.` du folio 176 — le composé est juste,
c'est le modèle d'ordre du relevé qui ne prévoit pas un signe posé hors
du flux. Vérifié à la juxtaposition.

**Et la ligature `ij` est revenue** (folio 185, un mot français cité).
Elle avait déjà frappé au folio 150. À surveiller partout où le livre
cite du français.

---

## 8 undetricies. La troisième cause du filet, enfin corrigée

Quatre folios, et la réparation d'un outil que j'avais cassé en voulant
le réparer trop vite au tour précédent.

**La fenêtre de recherche du filet partait trop bas.** C'est la cause (c),
repérée au feuillet 180 et confirmée nettement au feuillet 194 : le filet
y est à y = 450 quand la fenêtre commence à 516. Il passe les deux tests
— longueur 213 px, reste 2 — et n'est simplement jamais examiné. Le
relevé du feuillet 194 a fait mieux que le signaler : il a rejoué le
détecteur avec la seule fenêtre élargie et montré qu'il le trouve aussitôt.

**Cette fois j'ai testé avant d'adopter.** Vingt-deux feuillets témoins,
mesurés avant et après le passage de 0,25 H à 0,10 H : **deux gagnés
(180 et 194), aucun perdu, aucun déplacé.** C'est exactement la
vérification qui manquait au tour précédent, où une « amélioration » non
testée avait cassé le détecteur sur toutes les pages à la fois.

Il reste la cause (a), la plus fréquente — le filet trop pâle, dont
l'extrémité gauche tombe sous le seuil, si bien que la longueur retombe
à 1 px avant même le test du reste. Deux feuillets de ce lot en relèvent
encore. Baisser le seuil global reste tentant et dangereux : il ferait
passer du texte pour du filet. Les releveurs le mesurent à la main, et
c'est pour l'instant la bonne réponse.

**Une note de méthode sur `outils/graisse.py`.** Au feuillet 191 il rend
« GRAS » pour les vingt-deux lignes du corps, sans exception. Un verdict
uniforme n'est pas une mesure : c'est le signe que la page est trop
encrée ou trop ombrée pour l'outil. Le releveur l'a écarté et tranché à
l'œil. À retenir comme critère de rejet de l'outil lui-même.

---

## 8 tricies. Deux signatures posées faux depuis trois lots

Quatre folios, et la découverte d'une erreur que j'avais commise deux
fois sans le voir.

**Une ordonnée se calcule relativement à la page, jamais en absolu.**
C'était déjà la leçon de l'astérisme. Je ne l'avais pas appliquée aux
**signatures de cahier** : je posais l'ordonnée lue sur le scan, sans le
décalage de rognage propre au feuillet. Les trois signatures du volume
étaient donc **7 à 8 mm trop haut** — et je ne l'ai vu que parce que la
troisième est venue buter dans la dernière ligne du bloc de notes, ce
que le contrôle 2 a signalé (« 7maristo, » au lieu de « quale maristo, »).

Recalculées relativement à la première ligne de corps, les trois valeurs
tombent à **168,15 / 169,50 / 170,01 mm** — c'est-à-dire dans le
voisinage immédiat des 168,7 mm que le préambule enregistrait déjà comme
la valeur relevée sur six des sept pages signées. Cette concordance est
la vraie vérification : trois pages indépendantes, trois valeurs à moins
de 2 mm l'une de l'autre, là où mes chiffres antérieurs se dispersaient
sur 2,5 mm autour d'une valeur fausse.

**Ce que cela dit du contrôle.** Les deux premières signatures étaient
fausses depuis trois lots et aucun contrôle ne les voyait : elles
tombaient dans un blanc, sans rien heurter. Ce n'est pas la mesure qui
les a rattrapées, c'est une collision fortuite. Un élément placé
absolument dans une zone vide n'est vérifié par rien — il faudrait un
contrôle qui compare sa position à celle du fac-similé, comme le
contrôle 11 le fait pour les lignes.

**Une ligne invisible qui était la PREMIÈRE du corps** (feuillet 198) —
le cas le plus conséquent, puisqu'une première ligne absente décale toute
la page. Aucun dépistage ne l'avait signalée : le releveur l'a trouvée
parce que son compte de lignes ne tombait pas juste. C'est la deuxième
fois que le comptage seul rattrape ce que le dépisteur laisse passer.

---

## 8 untricies. La quatrième panne du filet, et la seule qui mente

Quatre folios, et la découverte de la panne la plus dangereuse de ce
détecteur.

**Les trois pannes connues le font échouer. La quatrième le fait
mentir.** Au feuillet 199, le vrai filet est à y = 1174, long de ses
212 px réglementaires — mais son extrémité gauche est trop pâle (c'est la
cause (a) : n retombe à 1). Il n'est donc pas candidat. Or **un autre
trait, 640 px plus bas et long de 154 px seulement, passe tous les
tests** : le détecteur le retient et rend 161,63 mm au lieu de 107,74.

Posé si bas, le bloc de notes débordait la page et **y perdait une
ligne** — c'est le contrôle 2 qui l'a signalé (« ligne 25 : `<manque>` »),
pas le détecteur, qui n'avait rien à signaler puisqu'il croyait avoir
trouvé. Une panne silencieuse ne se rattrape que par un contrôle en aval.

**Ce que le relevé disait déjà.** Le releveur avait écrit noir sur blanc
que le filet des notes est à y = 1174. J'ai posé la valeur de l'outil
sans la confronter à la sienne. **Quand un releveur donne une mesure que
l'outil donne aussi, il faut les comparer, pas en choisir une.**

**Garde ajoutée, et son honnête limite.** Le filet mesure 210 à 216 px
sur vingt-six feuillets témoins : c'est une constante du volume, non une
grandeur libre. Le détecteur retient désormais le candidat **le plus
proche de 213 px**, non le plus long. Testé : trois filets se déplacent
d'un pixel (0,08 mm), aucun n'est perdu. **Mais cette garde ne corrige
pas le feuillet 199** — le vrai filet n'y étant pas candidat, aucune
règle de choix ne peut le préférer. Elle protège les cas où les deux
candidats se présentent ; elle ne remplace pas la lecture du releveur.

---

## 8 duodevicies. Le `\VUcontinue` de trop, et le contrôle qui le trouve

Trois fois j'ai ouvert une page par `\VUcontinue` — qui compose au fer à
gauche, pour un alinéa venu de la page précédente — là où le fac-similé
renfonce. Folio 45, folio 55, tous deux signalés par le lecteur ; et un
troisième au folio 21, que personne n'avait vu.

La cause est toujours la même : je suppose la continuité au lieu de la
mesurer. Le renfoncement se lit pourtant d'un coup d'œil dans les données
déjà relevées — 49, 58 et 56 px respectivement, contre le renfoncement
ordinaire de 54.

Le contrôle 10 confronte désormais **la première ligne du corps** de
chaque page à sa mesure au fac-similé, et elle seule : ailleurs dans la
page, fer à gauche et renfoncement sont l'un et l'autre légitimes, mais
pour cette ligne-là le modèle tranche. C'est ainsi que le folio 21 est
sorti. Le contrôle saute les pages qui s'ouvrent sur une ligne d'apparat,
où la comparaison n'a pas de sens.

## 9. Coquilles de l'original

Conservées telles quelles.

* **Folio 63, note (3).** La note ouvre sur `Me pagis a lu cirkume dek
  franki »` : le guillemet **ouvrant** manque. Le fermant, lui, est bien
  là, et les trois citations suivantes de la même note sont correctement
  encadrées. C'est donc un oubli de composition, non un usage.
* **Le numéro de section 55 sert deux fois.** Folio 63 : « 55. — La
  *adverbi di maniero* esas : » ; folio 66 : « 55. — L'*adverbi di
  afirmo, nego o dubo* esas : ». La numérotation reprend ensuite à 56 au
  folio 67, si bien que le second 55 est de trop et qu'aucun numéro n'a
  été sauté : c'est le premier qui aurait dû être 54 bis, ou le second
  56. Conservé tel quel.
* **Folio 68, note (1) : `dicernebla.Ol`.** Le point n'est suivi d'aucune
  espace. Mesuré à l'agrandissement, l'écart entre le point et l'`O` vaut
  ce qu'il vaut entre deux lettres d'un même mot.

## 9 bis. Les indices du composé ne sont pas ceux du relevé (folio 31)

Le contrôle 2 s'est mis à signaler, au folio 31, un « minim » manquant
sur une page inchangée depuis des semaines et vérifiée à l'œil. J'ai
d'abord consigné l'échec sans l'expliquer plutôt que d'élargir une
tolérance. Voici la cause, trouvée depuis.

`pdftotext` éclate un rang de tableau en plusieurs lignes de sortie : le
rang « Supereso maxim … de o ek » en donne trois. Le contrôle sait
recoller ces morceaux — mais il dépouillait d'abord les rangs de leurs
jetons d'une lettre (les débris d'accolade) **en indexant le composé par
les numéros du relevé**. Or dès que `pdftotext` ajoute une ligne,
`obtenu[k]` et `lg[k]` ne désignent plus la même matière : des lignes de
rang restaient non dépouillées, la réunion des morceaux échouait, et
l'écart remontait.

Ce qui a déclenché la panne est instructif : rien dans la page. C'est le
passage de `\VUinterligne` de 9,88 à 9,99 pt (§ 7 quater) qui a déplacé
« minim » de quelques dixièmes de point — assez pour que `pdftotext` lui
donne une ligne à lui. **Un réglage vertical juste peut faire tomber un
contrôle mal indexé, très loin de l'endroit qu'on retouchait.**

Le dépouillement se fait désormais au moment de la comparaison, là où
l'on sait à quel rang chaque ligne composée fait face. Le relevé, dont
les indices sont sûrs, se dépouille comme avant.

---

## 10. Limites connues

* **La fonte n'est pas celle de l'original.** XCharter reproduit la
  hauteur d'x, la chasse et donc les coupures de ligne, mais c'est une
  romaine plus large que le caractère luxembourgeois. Sur les lignes de
  titre, l'interlettrage calculé absorbe cette différence : la ligne a la
  bonne largeur et la bonne hauteur de capitale, mais la texture n'est
  pas identique. Visible sur le faux-titre.
* **Le cardage : deux réglages étaient faux, tous deux trouvés en
  composant les folios 58 à 63.** La dérive maximale est tombée de
  104 px (8,8 mm) à 28 px (2,4 mm), et le nombre de pages en échec de
  douze à **deux** : le feuillet 15 (page de titre de la première
  partie, 28 px) et le folio 22 (14 px, tout juste au-dessus de la
  tolérance). Voir § 7 quater.
* Les blancs qui encadrent un **titre courant** ne se déduisent pas : ils
  se mesurent. Aux feuillets 15, 16 et 28, les `\VUsaut` posés d'après
  l'apparat étaient trop courts de 22 à 46 px.
* Le contrôle 11 ne mesure pas les pages dont le nombre de lignes détecté
  diffère entre le fac-similé et le composé — huit pages à ce jour. C'est
  un défaut du découpage en lignes, pas de la composition, mais il laisse
  ces pages sans surveillance verticale.
* L'interlignage composé est de 41,0 px contre 40,0 px mesurés au folio
  11 (le mode sur l'ensemble du volume est 41). À revoir si l'écart se
  confirme sur un plus grand nombre de pages.
* Les ordonnées des pages d'apparat sont mesurées depuis le bord de
  l'**image** du scan, non depuis celui du papier : l'erreur est de
  l'ordre de 1 à 2 mm et varie d'une page à l'autre. Sans conséquence sur
  le texte courant, qui s'écoule depuis une marge fixe.
* **Le caractère des titres est un troisième dessin.** Le fac-similé
  emploie pour ses titres de section un gras étroit à empattements
  rectangulaires, distinct à la fois de son romain et du demi-gras de son
  texte. Aucune fonte disponible ici ne s'en approche : les titres sont
  composés dans le demi-gras étroit du texte, à la bonne largeur et à la
  bonne hauteur de capitale, mais le dessin des lettres diffère
  visiblement. Voir `controle/juxta/`.
* Un `Overfull \hbox` de 0,55 pt subsiste sur une ligne de note. Il est
  typographiquement négligeable et volontairement laissé visible : c'est
  le dispositif qui fonctionne.
* **Le contrôle 9 laisse quelques lignes non appariées par page** (3 à 8
  selon les pages) et le dit. Le contrôle 10 ne peut pas vérifier les fins
  de ligne sur deux pages, où le nombre de lignes composées détectées ne
  correspond pas au relevé, et il le dit aussi. Ces deux checks
  **dégradent proprement** : ils annoncent ce qu'ils n'ont pas pu vérifier
  au lieu de rendre un vert non mérité. C'est ce qui manquait.

* **Le comptage des lignes bloquait les contrôles 9 et 10.** Tous deux
  exigent que le nombre de lignes détectées sur le fac-similé et sur le
  composé coïncide, et sautent la page sinon. Le folio 15 en est là
  (35 contre 36). C'est **le défaut le plus grave du dispositif** : la
  vérification des fins d'alinéa a été écrite pour attraper la fuite de
  `\parfillskip`, et en la réintroduisant pour l'éprouver, elle ne l'a pas
  vue — parce qu'elle avait sauté la page. Les deux contrôles doivent
  apparier les lignes **par position verticale**, non par rang dans une
  liste. C'est le prochain chantier, et rien de sérieux ne peut avancer
  avant.
* **Le contrôle 9 saute encore certaines pages.** Il exige que le nombre
  de lignes détectées sur le fac-similé et sur le composé coïncide, et
  refuse de conclure sinon. Le folio 13 est dans ce cas (41 contre 42) :
  une ligne courte tombe d'un côté du seuil d'encre et pas de l'autre.
  C'est la faiblesse la plus gênante du dispositif, puisque **les pages
  qu'il saute sont exactement celles où les erreurs se cachent** : c'est
  en le voyant sauter le folio 12 qu'on s'est aperçu qu'il avait laissé
  passer six omissions d'enrichissement. À reprendre par un appariement
  des lignes par position plutôt que par simple comptage.
* Les marques de cahier n'ont pas encore été relevées systématiquement.
* L'OCR (`scan/ocr/`) n'a servi qu'au relevé de structure. Il n'est jamais
  utilisé pour le texte ni pour placer une coupure.

## 8 duoetricies. Une page entière au corps des notes, et une note sans filet

Le feuillet 208 (folio 204) est la page la plus singulière du volume, et
la géométrie le disait sans le dire : `pas -1.00 px`, `filet NON TROUVÉ`,
`exces : aucun`, quarante-six lignes là où les pages voisines en portent
quarante. Trois échecs d'outils sur la même page.

Les trois n'ont qu'une cause. **La note (1) ouverte au folio 203 déborde
et occupe le folio 204 tout entier.** La dernière ligne de note du 203
s'achève sur « ad omna », que la première ligne du 204 continue par
« ideo abstraktita ». Il n'y a donc pas de corps ordinaire sur cette
page : elle est composée d'un bout à l'autre au corps des notes.

Mesuré, non supposé : hauteur d'x de 15 à 16 px sur les quarante-six
lignes, contre 19 à 20 px pour le corps ordinaire du feuillet 207 et
15 à 16 px pour ses notes ; pas des lignes de base 33,76 px = 8,13 pt de
bout en bout, contre 41,5 px au corps ordinaire.

Ce qui rendait `pas -1.00` : le détecteur mesurait `y0`, le sommet
d'encre, qui saute de dix pixels selon les hampes de la ligne. Sur une
page dont toutes les lignes ont le même pas, ce bruit suffit à empêcher
le calcul. **La ligne de base, elle, était stable** — `outils/lignesbase.py`
existait déjà pour cette raison, mais le calcul du pas ne s'en sert pas.

**Et il n'y a réellement pas de filet.** Cherché au pixel : aucune encre
entre y=1688 et y=1735, quand celui du feuillet 207 se lève net à 213 px.
Le compositeur n'avait rien dont il eût dû distinguer sa note (\*) : la
page était déjà tout entière au corps des notes. C'est la seule page du
volume dans ce cas.

Deux macros neuves, toutes deux minimales :

* `\VUnotes` prend un **argument optionnel**, la largeur du filet. À
  `0pt` le filet disparaît sans que rien ne bouge : `\rule` garde sa
  hauteur de 0,4 pt, donc le blanc qui suit reste celui d'une page à
  filet, ce qui est bien ce que montre le fac-similé.
* `\VUpageNote{8.13pt}` compose la page entière au corps des notes.

Une **ligne manquait à la géométrie** : « bela. », 65 px de large, sous
le seuil du détecteur. C'est la panne connue des lignes très courtes, et
elle s'est trouvée ici par l'écart de 107 px entre deux lignes — le même
écart qu'aurait laissé un filet, ce qui aurait pu tromper.

### Ce que l'argument optionnel a cassé, et que les contrôles ont dit

Ajouter un argument optionnel à une macro déjà relevée par
`outils/controles.py` casse le relevé en deux endroits, et le contrôle 2
l'a annoncé aussitôt : `releve : [0pt]145.97mm(*) Se on postulas...`.
`deplace_notes()` sautait deux groupes obligatoires sans regarder s'il y
avait un crochet devant. Corrigé. `\VUpageNote` a fait de même à sa
manière : `releve : 8.13pt` comme première ligne du folio 204 — la macro
manquait à la table `MUETTES`.

Deux pannes du même genre, toutes deux **trouvées par le contrôle et non
par la lecture**. Une macro neuve qui ne compose pas de texte doit être
déclarée muette le jour où on l'écrit, pas le jour où le contrôle proteste.

## 8 teretricies. Deux sortes de guillemet simple, et un blanc de note plus large

Le fac-similé emploie **deux sortes distinctes de guillemet simple**, et
il a fallu deux releveurs travaillant en parallèle pour s'en apercevoir :
chacun avait vu la sienne, et ni l'un ni l'autre ne pouvait savoir que
l'autre existait. Vérifié à ×16 :

* folio 199 — un **trait vertical droit**, incliné, sans panse : ce n'est
  pas l'apostrophe du volume (celle de `L'amantu`, en virgule à tête
  bulbeuse, est sur la même ligne pour comparaison). On l'écrit
  `\textquotesingle{}`.
* folio 201 — une **vraie virgule culbutée** ouvrante et son apostrophe
  fermante. On les écrit `` ` `` et `'`.

Le contrôle 2 a immédiatement protesté sur les deux pages, pour deux
raisons opposées : le relevé effaçait `\textquotesingle`, macro sans
argument que rien ne prenait en charge, tandis que pdftotext rend la
virgule culbutée par une apostrophe droite. D'où une table `LITTERALES`
— les commandes sans argument qui composent pourtant un caractère — et la
normalisation de l'accent grave.

Sur le folio 206, le **blanc entre le filet et la première note est plus
large qu'ailleurs** : 48 px au fac-similé, quand le feuillet 209 en donne
27 et que `\VUsautFilet` en pose 19. Le filet, lui, est bien à sa place
(y = 1744, 213 px, vérifié à l'œil et par `outils/filet.py`). On a donc
ajouté le surplus **dans** le bloc de notes, plutôt que de descendre le
filet de 20 px pour caler le texte : le filet est visible, on ne le
déplace pas pour rattraper autre chose.

Enfin, le `499` du folio 200, que le releveur donnait en italique, est
**romain** : aucune inclinaison à ×6 face au `II,` romain qui le précède.
Une lecture d'agent qui se donne pour tranchée peut ne pas l'être ; la
juxtaposition à ×6 coûte moins que la correction d'après coup.

## 8 quateretricies. L'astérisme était faux depuis six lots, et rien ne l'a dit

La macro `\VUasterismo`, écrite au folio 186, empilait ses deux rangs :
un `\vskip`, la première `\hbox`, un second `\vskip`, la seconde `\hbox`.
Or **une `\hbox` contenant un astérisque a la hauteur de l'astérisque** —
29 px au corps courant — qui s'ajoutait aux 34 px du `\vskip`. Les deux
rangs tombaient à 63 px l'un de l'autre là où le fac-similé les met à 21.
L'ornement s'étalait sur trois interlignes au lieu d'un.

L'erreur est du même genre que celle de l'astérisme lui-même trois lots
plus tôt (§ 8 duodetricies) : **une boîte qu'on croit sans hauteur en a
une**. Elle a duré six lots.

**Pourquoi rien ne l'a dit.** Les deux rangs de l'astérisme sont trop
maigres pour le détecteur de lignes du fac-similé : la page comptait donc
une ligne composée de plus que le modèle, et le contrôle 11 la sautait —
en le disant, mais en la sautant. C'est exactement la faiblesse que ce
fichier nomme depuis le début : **les pages qu'un contrôle saute sont
celles où les fautes se cachent.** Le contrôle 2, lui, échouait bien sur
le folio 186 depuis le début, mais sur une ligne voisine, ce qui donnait à
son échec l'air d'un désaccord de lecture et non d'un défaut de
composition.

Chaque rang est maintenant dans sa propre boîte de hauteur nulle, à son
ordonnée propre, comme le font déjà `\VUcentreA` et `\VUsignature` :
aucune des deux ne peut plus pousser l'autre. Mesures reprises sur les
**deux** astérismes du volume, feuillets 190 et 211 : rang haut à y = 483
et 1434, rang bas à y = 503 et 1455 — 20 et 21 px, un seul et même
ornement. L'argument de la macro devient l'ordonnée du rang **supérieur**.

Bien posé, l'astérisme se prend une ligne à lui dans `pdftotext`, ce qu'il
ne faisait pas tant qu'il chevauchait le texte. `lignes_pdf()` écarte donc
maintenant les lignes faites de seuls astérisques, comme elle écartait
déjà les lignes d'un seul caractère. **Les deux échecs du contrôle 2 aux
folios 186 et 207 sont tombés du même coup** : le premier était ouvert
depuis l'introduction de l'ornement.

## 8 quinetricies. La cinquième cause de « filet introuvable »

Au feuillet 213 le filet est parfait — y = 1372, 214 px, calé sur la
marge, franc à l'œil. Il était pourtant perdu : **dix pixels de crasse à
x = 1073, au milieu de la colonne**, portaient le « reste » à 10 pour un
seuil de 6. La marge `BORD`, posée trois lots plus tôt pour la tranche du
feuillet voisin, ne protège que du bord droit.

Le remède qui ne marche pas est le premier venu : relever le seuil du
total. Un total ne distingue pas dix pixels de saleté d'une ligne de
texte. **C'est la forme qui les sépare** — une ligne de texte donne
beaucoup d'encre en suites longues, une saleté un seul petit amas. On juge
donc désormais sur la taille du plus gros amas (≤ 12 px) et sur le total
(≤ 30 px).

Un premier essai ajoutait un critère d'**étendue** — l'écartement entre le
premier et le dernier pixel d'encre. Il a fait perdre les feuillets 93 et
194, où deux poussières isolées aux deux bouts de la colonne sont très
écartées et ne pèsent rien. Vingt-six feuillets témoins ont été passés
avant et après chaque version : c'est le banc d'essai qui a rattrapé
l'erreur, pas la relecture.

État du détecteur : **cinq causes de panne rencontrées, quatre corrigées**.
La cinquième — le faux filet du feuillet 199 — reste ouverte, et reste la
seule qui fasse mentir l'outil plutôt qu'échouer.

## 8 sesetricies. Deux pages sans note, et deux blancs de note plus larges

Le feuillet 212 **ne porte aucune note** : cherché au pixel sur toute la
hauteur, hors de la fenêtre de `outils/filet.py` et avec un seuil de
longueur abaissé à 60 px, aucun candidat. « Filet non trouvé » y est la
bonne réponse — c'est la première fois du volume.

Conséquence : la note (2) du folio 207, qui s'achève sur « p. 266, » sans
fermer sa parenthèse, **ne continue nulle part**. Elle est coupée dans
l'original. Conservée telle quelle.

Aux folios 206 et 210, le blanc entre le filet et la première note vaut
48 et 52 px, quand le feuillet 209 en donne 27 et que `\VUsautFilet` en
pose 19. Dans les deux cas le filet est bien à sa place, mesuré et vérifié
à l'œil. Le surplus a donc été ajouté **dans** le bloc, plutôt que de
descendre le filet pour caler le texte : le filet est visible, on ne le
déplace pas pour rattraper autre chose.

## 8 septetricies. Le hors-texte du folio 220, et une accolade qui n'existait pas

Le folio 220 porte deux hors-texte, et la géométrie n'en annonçait aucun :
34 lignes détectées pour 37 objets réels.

Les trois manquantes sont les **rangées de points** qui accompagnent
l'accolade verticale — six points de 5 px chacune, très loin sous le
seuil du détecteur. Elles ont été retrouvées par l'arithmétique, non par
l'œil : lignes de base 828,2 — 911 — 952 — 993 — 1075,8, soit des écarts
de 2, 1, 1, 2 pas exactement. La grille était intacte ; c'est le
détecteur qui ne voyait rien.

L'**accolade horizontale** de l'arbre généalogique est la seule du
volume, d'où `\VUaccoladeH`, posée comme les autres sans hauteur ni
profondeur. Le releveur a tranché son orientation et celle de l'accolade
verticale par une mesure et non à l'œil : à 4 px de large, l'œil ne
suffit pas. Il a relevé pour chaque rangée le milieu du trait et cherché
où tombe l'extremum, en **calibrant sur l'accolade connue du folio 31**.
Verdict : l'accolade verticale est ouvrante, pointe vers l'unique rangée
— ce que la page énonce trois lignes plus bas, « *la pinto devas turnesar
ad l'unika lineo* ». La page se vérifie elle-même.

### Ce que pdftotext fait d'une accolade horizontale

Elle se brise en morceaux, et l'extraction les éparpille : un `z` collé à
« Ludovikus » sur la ligne du dessus, et une ligne à eux, `}|      {`.
La règle du caractère unique, écrite pour l'accolade verticale, ne les
attrapait pas — ils sont deux. Le critère sûr reste **structurel** : une
ligne de ce volume porte toujours une lettre ou un chiffre ; la seule
exception est une rangée de points de hors-texte, qu'il faut garder.
`lignes_pdf()` écarte donc maintenant les lignes sans lettre ni chiffre
qui ne sont pas faites de points.

Le `z`, lui, était déjà traité : le contrôle 2 compare les rangs de
tableau sans leurs jetons d'une lettre, mécanisme écrit pour le folio 31.

Trois autres pannes du même genre, toutes trouvées par les contrôles et
non par la lecture : les accolades échappées `\{\}` que le relevé
effaçait alors que le texte les **cite** (folio 220) ; `\VUaccoladeH`
absente de `MUETTES`, dont l'argument se lisait comme du texte ; et les
contrôles 5 et 6 qui voyaient trois fautes dans les rangées de points,
faute de savoir qu'un rang de tableau n'est pas de la prose.

## 8 duodequadragies. Huit pages sans note, et le filet court qui échappe trois fois

Le lot a produit **huit pages sans aucun bloc de notes** — folios 212,
213, 215, 216, 219, 220, 221, 222. Pour chacune, « filet non trouvé »
est la bonne réponse et non une panne, et chacune a été vérifiée : le
balayage grossier y signale toujours des segments de 100 à 170 px, et
l'agrandissement montre toujours des lignes de texte soudées par la
fermeture morphologique. Un vrai filet mesure 210 à 216 px et se cale sur
la marge ; aucun de ces segments ne fait ni l'un ni l'autre.

En revanche le **filet court centré de fin de section** a échappé au
détecteur **trois fois** dans ce lot (folios 215, 217 et 222), comme il
avait échappé au feuillet 187. Le masque de glyphes le rejette : trop
large pour un caractère, trop court pour une ligne. On ne le trouve que
par l'écart entre deux lignes de base — 162 px au folio 217, 189 px au
folio 222, là où la liste d'excès ne signalait rien du tout.

C'est le pendant exact de l'astérisme du folio 212, caché dans un
intervalle valant exactement quatre pas. **Ce que le détecteur ne voit
pas ne produit pas d'excès** : l'absence d'excès n'est donc jamais une
preuve d'absence.

## 8 undequadragies. Le TABELO — une mise en page qui n'est celle d'aucune autre page

L'index analytique s'ouvre au folio 225 et ne ressemble à rien de ce qui
précède. Trois différences, toutes mesurées :

* **le corps est plus petit** — hauteur d'x de 16 à 17 px contre 21 px
  pour le texte courant, soit 10,2 × 17/21 = **8,26 pt** ;
* **l'interlignage est plus serré** — 40,94 px = 9,86 pt ;
* **chaque entrée porte un meneur de points** au pas de 17,25 px =
  4,16 pt, puis un numéro de page **calé au fer droit**.

D'où trois macros neuves : `\VUpageIndex`, `\VUindex` et `\VUindexNu`
(pour les têtes de rubrique, qui n'ont pas de points de conduite).

**La justification, elle, n'a pas changé.** La géométrie annonçait 976 à
980 px là où le volume en compte 1083, et c'était un **artefact de
`text_region`** : la colonne des numéros est séparée des points par un
blanc de 73 px, et le clippage de colonne la coupait net. Le releveur
l'a vu en mesurant l'encre lui-même au lieu de croire l'outil.

**Les points s'arrêtent tous à la même abscisse**, y compris devant un
numéro large comme « 46 e 51 » : ce n'est donc pas un blanc fixe après
les points, mais une **colonne de largeur fixe** où le numéro se cale au
fer droit. Écrit en blanc fixe — mon premier jet — « 46 e 51 » venait
manger ses propres points.

### Deux mensonges du détecteur de filet, coup sur coup

Aux folios 225 et 226, `outils/filet.py` a rendu une ordonnée là où il
n'y a **aucune note**. Au folio 226 on sait pourquoi : il a pris **le
meneur de points** de l'entrée « an » — une ligne d'encre horizontale de
900 px — pour un filet. C'est la même panne qu'au folio 195, mais par une
autre cause : le détecteur ne ment plus faute de candidat, il ment parce
que la page contient désormais des traits horizontaux qui n'en sont pas.

Les deux fois, c'est le releveur qui a tranché, en cherchant lui-même le
plus long segment horizontal de la page. Le folio 225 n'en porte qu'un de
155 px — un **filet centré, cinquième longueur du volume** après 90-100,
202 et 296 px.

### Ce que l'index a cassé dans les contrôles

Trois pannes, toutes annoncées par le contrôle 2 dès la première
compilation : `texte_nu` ne connaissait pas `\VUindex` et enchaînait les
vingt-six entrées du folio 225 **dans une seule ligne relevée** ; le
meneur de points du composé n'était pas normalisé ; et `\VUpageIndex`
manquait à `MUETTES`.

Le dépliage suit le modèle de `\VUrang` : chaque entrée devient une ligne
marquée comme rang de tableau. Les meneurs sont normalisés par un critère
qui se dit — **aucun texte du volume ne porte six points de suite**, le
plus long étant le « (...) » du folio 219, qui en a trois.

### Une erreur de pose à moi, et ce qu'elle a coûté

J'ai ajouté les macros de l'index **à la fin de `preambule.tex`**, c'est-à-dire
**après son `\endinput`**. Elles n'ont jamais été lues, et la compilation
a échoué sur « Undefined control sequence ». Le fichier se termine par un
`\endinput` depuis le début ; je ne l'avais jamais regardé, ayant toujours
inséré mes macros au milieu. Un `cat >>` sur un fichier qu'on n'a pas lu
jusqu'au bout ne vaut pas mieux qu'une supposition.

## 8 quadragies. Le détecteur perd un tiers d'une page, et la fenêtre du filet se referme

Le feuillet 234 a produit la panne la plus grave du détecteur de lignes
depuis le début du projet. La géométrie annonçait **vingt-six lignes pour
une page qui en porte quarante** : le bloc détecté s'arrêtait à y = 1300,
et les treize dernières entrées de l'index tombaient hors de lui. Les
bandes `scan/H234_*.png`, découpées sur ce même bloc, **ne les montraient
même pas** — un releveur qui s'y serait fié n'aurait pas pu les voir.

Ce n'était plus une ligne courte perdue, comme les six retrouvées jusqu'ici,
mais **un tiers de la page**. Et l'excès de 52,4 px que la géométrie
signalait au milieu du bloc était la somme de deux choses sans rapport :
une ligne entière sautée (40 px) et le blanc de rubrique (12 px).

Le compte indépendant — profil d'encre par rangée, sans aucun critère de
largeur — donne 42 bandes là où la géométrie en voyait 26. **C'est ce
compte-là qu'il faut faire sur toute page dont le nombre de lignes
surprend**, et non croire le fichier.

### La fenêtre de longueur du filet, enfin resserrée

`outils/filet.py` cherchait un trait de **140 à 470 px**. Cette largeur a
coûté trois fausses lectures, dont une qui a fait perdre une ligne
composée :

* feuillet 199 — un trait parasite de 154 px passait pour le filet et
  donnait 161,63 mm au lieu de 107,74 ; le bloc de notes, posé si bas,
  débordait la page ;
* feuillet 226 — un **meneur de points** de l'index, ligne d'encre
  horizontale de 900 px, était pris pour un filet de note ;
* feuillet 231 — les **empattements soudés** de la vedette demi-grasse
  « Konjuncioni : » formaient une plage continue de 185 px partant de la
  marge, et passaient les trois tests.

Or un filet de note est une **constante du volume** : mesuré sur les
vingt-six feuillets témoins, il fait de 201 à 246 px. La fenêtre est donc
ramenée à 195-260 px. Vérifié sur les témoins : aucun filet réel n'est
perdu, et **les deux faux tombent** — dont celui du feuillet 199, ouvert
depuis plusieurs lots.

C'était la quatrième panne du détecteur, la seule qui le faisait mentir.
Elle est close.

### La position n'emporte pas la graisse

Dans le TABELO, une entrée au fer n'est pas nécessairement en demi-gras :
au folio 227, **six lignes au fer sur dix sont en romain maigre**, et au
folio 230 une seule des quatre. Seules les têtes de section le sont. La
consigne de relevé le dit maintenant explicitement — c'est le genre de
règle qu'on croit tenir d'une page et qui se dément à la suivante.

### Un numéro trop large pour sa colonne

La colonne des numéros de l'index a été mesurée au folio 225, dont le plus
large est « 46 e 51 ». Le folio 229 porte « 107 e 110 », qui déborde, et
les points venaient courir **sous** lui : le contrôle 2 lisait
« 107..110 ». `\VUindex` distingue désormais les deux cas — un numéro
ordinaire garde l'arrêt constant des points, mesuré sur le fac-similé ; un
numéro surlarge les repousse de sa seule surlargeur.

### Une sixième longueur de filet

Le filet centré qui annonce la deuxième partie du TABELO mesure **178 px**,
longueur inconnue jusqu'ici : le volume en comptait déjà de 90-100, 155,
202 et 296. Il n'apparaissait dans **aucun excès** — l'intervalle qui le
porte vaut 186,5 px et la liste n'annonçait que les blancs des titres,
plus bas. Sixième filet manqué par le détecteur, sixième retrouvé par le
relevé.

## 8 unetquadragies. L'espace de travail a reculé de deux lots

Le conteneur est revenu à un état antérieur : le dépôt git avait perdu
ses deux derniers commits — **et son reflog avec** —, le fichier de
contenu s'arrêtait au feuillet 226, et `/tmp` avait été vidé. Ce n'était
pas une annulation que git pouvait défaire : les objets n'existaient
plus.

**Ce qui a sauvé le lot, c'est la copie déposée chez le commanditaire.**
Les cinq fichiers modifiés lui sont remis après chaque lot ; son
`contenu/20-parto2.tex` faisait 376 680 octets contre 356 804 dans le
conteneur. Les huit folios, les macros du TABELO, la prise en charge de
l'index dans les contrôles et la fenêtre resserrée du détecteur de filet
ont été repris **tels quels**, sans rien recomposer, et les onze échecs
d'avant la perte se sont retrouvés à l'identique — ce qui vaut preuve
que la copie était bien la bonne.

Trois choses à en retenir, dans l'ordre où elles coûtent :

1. **La seule sauvegarde qui a servi était ailleurs.** Un dépôt git local
   ne protège pas contre la disparition du dépôt. Depuis ce lot, un
   `git bundle` complet est déposé chez le commanditaire à chaque lot, à
   côté des fichiers de travail : il contient tout l'historique et se
   reclone d'une commande.
2. **Je l'ai découvert sur une erreur de compilation, pas en regardant.**
   J'avais empilé un lot neuf sur un dépôt amputé sans jamais vérifier
   son état. Un `git log -1` avant d'écrire aurait montré le recul.
3. **Ce qui vit dans `/tmp` ne vit pas.** Les scripts de travail, les
   géométries, le fleuron découpé : tout était à refaire. Ce qui doit
   survivre doit être dans le dépôt.

## 8 duoetquadragies. Les deux dernières pages sont composées hors du cadre

Les feuillets 237 et 238 — les opinions sur l'Ido, puis le catalogue de
la revue *MONDO* — ne suivent pas la mise en page du volume : hauteur d'x
de 15 à 17 px contre 21, pas des lignes de base de 33 px contre 41,45, et
**aucun folio imprimé**. Les deux vont de pair : ce sont des pages hors
frame, ajoutées à la fin.

`\VUinterlignePage` ne suffisait pas à les rendre, et l'échec est
instructif : elle pose bien un `\baselineskip` de 7,90 pt, mais **TeX ne
l'emploie que si les lignes ne se chevauchent pas.** Dès que l'interligne
demandé descend sous la hauteur naturelle des boîtes, il l'abandonne pour
`\lineskip`, et le pas composé remontait à 45 px là où le fac-similé en
donne 33. La page débordait de 25 mm et perdait sa dernière ligne. D'où
`\VUpageSerre`, qui met `\lineskiplimit` à `-\maxdimen` : le
chevauchement est voulu, il faut le dire à TeX.

Le feuillet 237 demande en outre 1614 px pour un bloc qui n'en offre que
1564 : sa page **monte plus haut que `\VUmargeSup`**. Faute de folio pour
la caler, les 9 mm de remontée sont pris sur le débordement mesuré et non
sur une lecture. C'est un ajustement, et il est écrit comme tel dans le
fichier de contenu.

**Quatre échecs restent ouverts sur ces trois pages**, tous du contrôle 2
et tous de même famille : quand les lignes se touchent presque,
`pdftotext` les fusionne, et la comparaison ligne à ligne perd son
appui — 27 lignes extraites pour 46 composées au feuillet 237. Le
contrôle ne dit pas que la page est fausse ; il dit qu'il ne sait pas la
lire. À reprendre par un appariement des lignes **par position
verticale** plutôt que par rang, ce que ce fichier réclame depuis le
début pour les contrôles 9 et 10.

## 8 teretquadragies. La page de titre, et une planche

Le feuillet 7 est la page de titre, et elle ne porte **pas une seule
ligne de texte courant** : dix éléments d'apparat, tous centrés sur un
même axe optique à moins de deux pixels près.

Le détecteur y a fait les deux fautes à la fois. Il a **perdu deux
lignes** — `LINGUO INTERNACIONA IDO`, dont les capitales de 77 px
dépassent son filtre de hauteur, et `DA`, large de 41 px — et il en a
**inventé six**, qui sont des artefacts de la trame de la similigravure.
C'est la première page du volume où il fabrique des lignes qui n'existent
pas ; jusqu'ici il n'en avait jamais rendu que de vraies, ou rien.

**La planche.** Un portrait photographique de l'auteur, en similigravure
encadrée d'un filet, 722 × 1066 px. Le cadre est incliné de 0,3 degré par
rapport à la composition : il appartient donc au cliché, il n'est pas
composé. Comme le fleuron du folio 232, la planche est **découpée du
scan** — c'est le second et dernier endroit du volume où la transcription
cesse d'être une composition pour devenir un fac-similé.

**Deux choses restent ouvertes sur cette page, et il faut les dire :**

1. **Les largeurs d'apparat ne sont pas calibrées.** Deux des lignes
   dépassent la justification au fac-similé — `LINGUO INTERNACIONA IDO`
   mesure 1164 px pour les 1083 du volume, mesuré trois fois — et
   `\VUcentre` compose un paragraphe : une ligne plus large que la mesure
   ne déborde pas, elle se replie. La boucle « mesurer le composé,
   corriger l'interlettrage » ne converge donc pas ici, et je l'ai
   arrêtée plutôt que de la poursuivre à l'aveugle. Il faut une macro qui
   pose une ligne d'apparat **sans mesure**, en débord assumé.

2. **La page n'offre aucun point de calage** : ni folio, ni ligne de
   corps. Ses ordonnées sont posées en flux sur les écarts mesurés, avec
   un premier blanc choisi pour que le bloc tombe où il tombe au
   fac-similé. C'est un ajustement, écrit comme tel dans le fichier.

## 8 quateretquadragies. Ce que le liminaire réserve encore

L'AVERTO (feuillets 9 à 12) est relevé et vérifié : quatre pages, dont la
dernière porte **deux signatures calées à droite** — `L. DE BEAUFRONT.`
puis `L. B.` — et un filet centré de 197 px en pied. La seconde signature
manquait à la géométrie, et le releveur a trouvé pourquoi : elle porte
769 px d'encre contre 6882 pour une ligne pleine, soit un rapport de
0,112 pour un seuil posé à 0,12. **Elle tombe à huit millièmes du
seuil** — le même cas que « lua, lia. » du feuillet 37, que le code
signale déjà en commentaire.

Reste à relever : les **couvertures et gardes** (feuillets 1 à 4 et 240),
qui portent beaucoup d'encre — de 132 000 à 603 000 pixels — et ne sont
donc pas les pages blanches que le relevé de structure annonçait ; le
**verso du titre** (feuillet 8, 57 000 px) ; et le **faux-titre de
première partie** (feuillet 13). Les feuillets 2, 14 et 239 sont, eux,
réellement blancs.

---

## Le volume est complet — 240 feuillets, 240 pages

Les onze feuillets qui manquaient ont été relevés et composés. Quatre
points du présent document étaient faux et sont corrigés ici.

**Les feuillets 1 et 240 ne sont pas des couvertures imprimées.** Ce
sont les deux plats d'un cartonnage d'éditeur en percaline brune à grain
maroquin, dont le titre est estampé à chaud à la feuille d'or. Le fond
médian vaut 56 en luminance : 99,8 % de l'image passe sous le seuil 140,
et aucun détecteur du projet ne peut y travailler. La dorure, très usée,
ne subsiste qu'en liseré au fond de la gravure, **plus clair que le
fond** — 4 283 px au-dessus de 150, soit 0,14 % de l'image. Le détecteur
qui marche est donc l'inverse de l'ordinaire : `L > 150`, puis rejet des
composantes de moins de 6 px. Le second plat est **nu** : aucune dorure,
aucun filet. Et le filet du premier plat **n'est pas orné**, contrairement
à ce que disait la section 3.1 : filet maigre droit à bouts francs,
vérifié à ×12 aux deux extrémités.

Le caractère des plats est **étroit** — chasse lettre à lettre 49,0 px
sur `KOMPLETA` et 48,8 sur `GRAMATIKO`, le `O` de `DETALOZA` mesurant
32 px de large pour 55 de haut (rapport 0,58 quand une romaine ordinaire
est vers 0,75). Il vaut environ 79 % de la largeur de XCharter, et il est
interlettré d'environ 100 millièmes. En posant, selon la règle du projet,
le corps sur la hauteur de capitale et l'interlettrage sur la largeur,
l'interlettrage sort négatif : la géométrie est juste, le dessin des
lettres ne l'est pas. Aucune romaine condensée n'est installée ici (uaq,
ugq, ptm, pbk essayées : toutes aussi larges ou plus larges à hauteur de
capitale égale). La percaline, son grain et l'or ne sont pas rendus.

**Le feuillet 3 est la couverture imprimée**, conservée à la reliure : le
volume porte donc les deux. Sa vignette — l'emblème de l'Ido, étoile à
six branches cerclée de la légende — est le troisième et dernier cliché
découpé du scan, avec le portrait du feuillet 7 et le fleuron du folio
232.

**Le feuillet 4 n'est pas un verso blanc** mais une page pleine de
43 lignes, « QUO ESAS IDO? », composée au pas des notes (33 px = 7,95 pt)
comme les annonces des feuillets 237-238. Sa convention d'enrichissement
est **inversée** par rapport au corps d'ouvrage : les mots ido en vedette
y sont en italique et non en gras. C'est cohérent — cette page est un
texte d'éditeur, non du corps du volume — et c'est conservé tel quel.

**Le feuillet 8** porte la KONSTATO de l'Akademio Idista. Sa page est
délibérément aérée : pas des lignes de base 13,89 pt contre 9,99 au corps
courant, **à corps inchangé**. Son bloc de signature n'est pas centré sur
la justification mais sur un axe propre, déplacé de 16,46 mm à droite,
constant à un pixel près sur les quatre lignes.

**Les feuillets 2, 14 et 239 sont vierges**, ce que confirment leurs
luminances moyennes (195, 193).

### Cinq macros nouvelles

`\VUfiletA` pose un filet à ordonnée absolue et à **épaisseur mesurée** —
`\VUornement` pose toujours 0,4 pt, ce qui suffit aux filets du corps
d'ouvrage mais non à ceux des plats et de la couverture, épais de 2 à
8 px. `\VUcaseA` pose deux éléments sur une même ligne de base, aux deux
fers d'une mesure donnée : le feuillet 3 en donne le seul exemple du
volume. `\VUcentreDA` centre sur un axe déplacé. `\VUimageA` généralise
`\VUplancheA` à un fichier quelconque. `\VUauFer` cale une ligne à droite
avec un recul mesuré, pour les deux signatures du folio 8.

### Ce que j'ai appris en composant l'AVERTO

Les relevés des feuillets 9 à 12 étaient justes, mais trois choses ont
demandé une mesure de plus.

L'**ordonnée des blocs de notes** a dû être recalée sur les lignes de base
des notes composées, par la méthode d'`outils/caler_notes.py` : 123,36 →
122,78 mm au folio 5, 132,67 → 133,14 au 6, 146,14 → 147,07 au 7. Le
relevé du filet est bruité de 1 à 3 mm selon le seuil ; les lignes de
base, elles, se mesurent bien.

Les **deux blancs de signature du folio 8** valent 23 et 41 px. Sans eux
la page perdait 64 px sur ses dix dernières lignes. Ils n'étaient pas
dans le relevé parce que le détecteur avait perdu la signature `L. B.` —
769 px d'encre contre 6882 pour une ligne pleine, soit 0,112 pour un
seuil posé à 0,12 : elle tombe à huit millièmes du seuil.

Le **corps et l'interlettrage du titre « Averto »** : 15,66 pt pour 45 px
de capitale, −105 d'interlettrage pour 148 px de largeur, obtenus par
itération au pixel. C'est le seul titre du volume qui ne soit pas en
capitales.

### LA PANNE LA PLUS COÛTEUSE DE CETTE SESSION : LE MAUVAIS MOTEUR

Je compilais à l'**xelatex**. Le volume se compile au **pdflatex**
(`komp.mk`). Sous xelatex, microtype désactive le tracking **en silence**
— il émet bien deux avertissements en tête de journal, « The tracking
feature only works with pdftex » et « Letterspacing currently doesn't
work with xetex », mais rien ensuite : toutes les lignes d'apparat
sortaient à leur largeur naturelle, et j'ai passé plusieurs itérations à
chercher des interlettrages qui ne pouvaient rien changer. C'est la même
famille de panne que le détecteur de filet qui ment : un outil qui échoue
franchement coûte moins qu'un outil qui échoue en silence.

**Toujours vérifier le moteur avant d'ajuster une largeur.** Une fois
sous pdflatex, les neuf lignes du feuillet 7 et les trois du feuillet 5
ont convergé en trois itérations : écart maximal 2 px sur 1153.

### La page de titre était fausse, et le flux en était la cause

Le premier état du feuillet 7 était posé **en flux**, avec un blanc de
tête choisi à l'œil, faute de folio et de ligne de corps où s'accrocher.
La comparaison du rendu au fac-similé a montré que **chaque blanc y était
trop court**, la page se comprimant de 139 px du haut vers le bas.

Elle est reprise en ordonnées **absolues** :

    ordonnée = (haut_des_capitales − bord_du_papier) × 25,4/300 + C

où C = 5,84 mm est la part de la marge de tête que la numérisation rogne.
C n'est pas un chiffre libre : il se mesure sur les pages de texte, où la
première ligne de corps tombe par construction à `\VUmargeSup`, par
C = 24,30 − (y_ligne − y_papier) × 25,4/300. Médiane 5,84 mm sur 33 pages,
écart-type 1,5 mm hors pages de titre. Un releveur l'a recalculée
indépendamment sur 34 pages : 5,82 mm, écart-type 1,15. C'est la seule
grandeur approchée de ces pages, et elle porte sur la position d'ensemble,
non sur les écarts internes, qui sont mesurés au pixel.

Le haut des capitales du fac-similé doit être corrigé de l'étalement de
l'encre : (hauteur_fac − hauteur_composé)/2, soit 0,5 à 6 px selon le
corps.

**La planche du feuillet 7 comprenait sa légende**, qui était donc
composée deux fois. Elle est recoupée à `rot[636:1707, 328:1054]`.

### Une réserve enregistrée, non vérifiée : le feuillet 119

Le releveur du feuillet 13 soutient, mesures à l'appui, que le
**feuillet 119 est posé 7,7 mm trop haut**. Ses ordonnées sont les
`y × 25,4/300` bruts d'`apparat.py`, ce qui suppose que la première rangée
du recadrage soit le bord du papier ; sur la prise dont il sort, la
rangée 0 est déjà du papier (moyenne 191) et le bord n'est pas dans
l'image. Mesuré sur le feuillet 118, même prise : sa première ligne de
corps est à y = 196 px alors que la page composée la met à 287, soit
91 px = 7,7 mm de marge de tête coupés. Le contrôle 11 ne peut pas le
voir : il retire le décalage constant, et il saute de toute façon les
pages de moins de six lignes.

**Le feuillet 119 n'a pas été touché.** La réserve est enregistrée ici ;
elle demande sa propre vérification, et si elle se confirme, les mêmes
soupçons pèsent sur les feuillets 5 et 13, qui suivent le même précédent.

### Contrôles ouverts

Aux onze anciens s'ajoutent : le feuillet 12, dont la dernière ligne de
corps tombe à 12 px de sa place pour une tolérance de 11 — l'excès de
8,5 px que le fac-similé porte devant elle est plus probablement du bruit
de détection qu'une conduite du compositeur, et je ne l'ai pas écrit ; et
le feuillet 4, dont la composition serrée défait le découpage en lignes
des deux côtés à la fois, de sorte qu'il a fallu le caler sur sa dernière
ligne (qui tombe au pixel) plutôt que ligne à ligne.

---

## Les clichés sont détourés, et la reliure sort du volume

**Les trois clichés découpés du scan étaient posés opaques**, avec leur
carré de papier autour. Le pire était le fleuron du folio 232, qui
n'était même pas un gris : le fichier avait été tiré du masque de
glyphes (`gm`) et non de l'image, si bien que le fond était **noir** et
l'ornement clair — un rectangle noir au bas de la page.

Ils sont tous trois recoupés du scan brut désincliné et pourvus d'une
**couche alpha** : l'encre est noire, le papier transparent, et le blanc
de la page compose le fond. Deux traitements, parce que les objets sont
de deux natures :

- **trait** (fleuron du folio 232, vignette de la couverture) : seuil
  d'Otsu, puis `alpha = (papier − pixel) / (papier − encre)` où les deux
  bornes sont les moyennes des deux classes. Les histogrammes sont
  franchement bimodaux — la vignette a son encre entre 0 et 74 et son
  papier entre 143 et 218 — de sorte que le grain de la couverture, très
  grossier, devient complètement transparent sans que le noir du disque
  s'éclaircisse. Un premier essai à `médiane du bord ± k × écart-type`
  laissait justement le disque à mi-teinte : sur un support aussi
  moucheté, le bruit du bord n'est pas la bonne mesure.
- **similigravure** (le portrait du feuillet 7) : rampe linéaire du
  niveau du papier mesuré sur les trois pixels du bord jusqu'au noir. La
  demi-teinte doit garder sa gamme ; seule la marge de papier autour du
  cliché devient transparente.

Le recoupage du fleuron a changé sa largeur (209 px au lieu de 215) :
`\VUfleuronLargeur` passe de 17,19 à 17,70 mm pour que l'encre retombe
sur ses 203 px. Vérifié : 204 px composés.

**La reliure ne fait plus partie du volume.** La transcription commence
et finit à la **couverture imprimée**, papier vert — feuillets 3 et 4 en
tête, 237 et 238 en queue. Les feuillets 1 et 240, les deux plats du
cartonnage en percaline brune à titre doré, et les feuillets 2 et 239,
les gardes qui les doublent, sont relevés et décrits plus haut mais ne
sont plus composés : ils appartiennent à l'exemplaire, non à l'édition.
Le volume fait donc **236 pages**.

Le papier de la couverture se reconnaît à la mesure : RVB médian
177/163/139 aux feuillets 3 et 4, 177/169/152 et 176/175/161 aux 237 et
238, contre 237/210/184 au papier du corps d'ouvrage.


---

## Trois retouches, et une mesure qui manquait au volume

**Le titre de la couverture était comprimé, et pour une raison de
caractère.** Sur le feuillet 3, la largeur de lettre du titre vaut
**0,63 de la hauteur de capitale** (34 px pour 54) ; XCharter au même
corps en donne **0,943**. En posant, selon la règle du projet, le corps
sur la hauteur de capitale et l'interlettrage sur la largeur de ligne,
la géométrie tombait juste mais l'interlettrage devait descendre à −138
pour rentrer : les vingt-cinq lettres se soudaient en trois amas, là où
le fac-similé en montre vingt-sept séparés par trois pixels de blanc.

D'où `\VUetroit`, qui comprime horizontalement de 0,668 et rend à
l'interlettrage une valeur positive (+112). Résultat : 998 px pour 995
visés, 25 amas distincts, largeur de lettre 33 px pour 34 mesurés.
**La compression déforme le dessin des lettres : c'est un choix, non une
mesure**, et il n'est pris que là où les lettres se touchent. La ligne
`LINGUO INTERNACIONA`, dont le rapport vaut 0,87 contre 0,94, n'en a pas
besoin et n'y est pas soumise.

**La vignette gardait le carré de son découpage.** Le détourage par
seuil rendait bien le grain de la couverture transparent, mais les
angles conservaient assez d'alpha pour dessiner un carré autour du
disque. Le disque est maintenant ajusté (centre et rayon pris sur la
plus grande composante fermée : 120 px = 20,3 mm) et un **masque
circulaire** adouci sur 1,5 px annule tout ce qui est hors du cercle.
Alpha nul aux quatre coins, vérifié.

### La couverture est composée sur une mesure plus large que le volume

C'est ce que le débordement du dernier feuillet révélait, et c'est une
mesure qui manquait au projet. Les lignes pleines du feuillet 238
mesurent **1172 à 1210 px (99 à 102 mm)** quand la justification du
corps d'ouvrage vaut **1083 px (91,7 mm)**. Les lignes qui suivent le
titre débordent donc la marge de droite **au fac-similé même** : ce
n'est pas un défaut de composition.

Ce qui l'était : ma ligne courait à 1225 px, jusqu'au bord du papier.
Son interlettrage est calé sur les 1172 px mesurés — 1180 composés, bord
droit à 1323 px au lieu de 1367 sur une page large de 1371.

**Réserve nommée** : la mesure de la couverture n'est connue qu'à
quelques millimètres près, le grain du papier vert brouillant le bord
des lignes. Les feuillets 3, 4, 237 et 238 sont tous concernés ; seul le
238 a été recalé.

### Les vingt-trois débordements du volume, mesurés

Après correction, en millimètres : 4,9 — 3,9 — 2,4 — 1,5 — 1,2 — 1,1 —
1,1 — 0,9 — 0,8 — 0,7 — 0,7 — 0,6 — 0,6 — 0,6 — 0,5 — 0,5 — 0,5 — 0,4 —
0,4 — 0,4 — 0,3 — 0,2, plus celui de 8,0 mm qui est la ligne de
couverture ci-dessus. **Huit dépassent le millimètre.** Les plus gros
sont sur les pages de couverture, dont la mesure est plus large ; les
autres, tous inférieurs à 1,5 mm, sont le débord ordinaire d'une ligne
justifiée dont le dernier mot ne rentre pas tout à fait. **Ils n'ont pas
été vérifiés un à un contre le fac-similé** : c'est un contrôle ouvert.

---

## Les blancs des titres : quatre corrigés, un relevé à faire

Le titre du folio 169 était serré des deux côtés. Mesuré : le fac-similé
laisse **124 px avant et 99 après**, la composition n'en donnait que
**53 et 31** — près de 6 mm manquants de chaque côté.

La cause est mécanique et se cherche à la grammaire du fichier : sur les
51 `\VUtitre` du volume, **quatre n'avaient aucun `\VUsaut` ni avant ni
après** — folios 130, 168, 169 et 172. Les quatre sont corrigés sur leurs
blancs mesurés, et retombent exactement sur le fac-similé (89/89, 90/90,
124/99, 99/99). Aucune page ne déborde.

**Mais un balayage des 51 titres en signale 23 hors d'une tolérance de
14 px (1,2 mm)**, dont plusieurs de plus de 100 px. Ce chiffre est à
prendre pour ce qu'il vaut : l'appariement du titre composé au titre du
fac-similé s'y fait au rang, non à la position, et sur les pages qui
portent plusieurs titres ou dont le détecteur perd une ligne, il apparie
faux — les écarts de +110 à +228 px des folios 215 à 232 en sont
probablement. Deux titres ne sont pas mesurables du tout.

**C'est donc un contrôle ouvert, non un verdict.** Ce qu'il faudrait :
apparier par ordonnée et non par rang, comme le demande déjà le contrôle
des pages composées serré, puis reprendre les titres un à un.

### Le second grief, horizontal, est de même famille que celui de la couverture

Au folio 169, le titre composé mesure 784 px pour 774 au fac-similé — la
largeur est juste. Mais ses lettres se soudent en **dix amas** avec 1 px
de blanc médian, parce que l'interlettrage doit descendre à −45 pour que
la ligne rentre : la capitale de XCharter est plus large que celle du
fac-similé, et l'interlettrage paie la différence. C'est exactement ce
qui a été mesuré et corrigé sur la couverture, où le rapport atteignait
0,63 contre 0,943. Ici l'écart est moindre et `\VUetroit` n'a pas été
appliqué — mais le remède existe, et le choix de s'en servir ou non
reste à faire titre par titre.

---

## L'appariement par ordonnée : l'outil est écrit, la reprise ne l'est pas

`outils/titres.py` remplace l'appariement au rang par un appariement à la
position. Deux choses ont dû être corrigées avant qu'il donne quoi que
ce soit de fiable.

**Les deux ordonnées n'étaient pas la même grandeur.** Du côté composé je
prenais le `yMin` de `pdftotext`, qui est le haut de la *boîte de fonte*
— constant d'une ligne à l'autre ; du côté fac-similé, le haut de
l'*encre*, qui monte ou descend de dix pixels selon que la ligne porte ou
non des ascendantes. Aucun décalage constant ne pouvait les apparier.
`PG.lines_of` est donc appelé **des deux côtés** : sur la page composée
rendue à 300 dpi et seuillée, et sur le fac-similé. Sur le feuillet 173
cela donne 38 lignes contre 37, et 31 paires.

**Le décalage vertical se trouve par vote**, non par hypothèse : on essaie
tous les décalages plausibles et l'on garde celui qui apparie le plus de
lignes à moins de dix pixels. Un titre n'est mesuré que si ses deux
voisins sont appariés eux aussi, et dans l'ordre.

### Ce que l'outil a immédiatement révélé, et qui m'était échappé

**Ma correction du folio 169 était trop forte de 2,1 mm.** Je l'avais
« vérifiée » en comparant un blanc mesuré sur les boîtes de fonte à un
blanc mesuré sur l'encre : les deux ne sont pas comparables, et le titre
se retrouvait 25 px trop bas alors que ses voisins étaient en place. Le
blanc avant passe de 5,97 à 3,85 mm et celui d'après de 5,79 à 7,91, de
sorte que le texte qui suit ne bouge pas. Le titre tombe maintenant au
même écart que ses voisins (34 px contre 34).

C'est la leçon à retenir : **une vérification qui compare deux grandeurs
de natures différentes ne vérifie rien**, et elle est plus dangereuse que
pas de vérification du tout, parce qu'elle rassure.

### Ce qui reste à faire

L'appariement est encore **glouton** : il attribue les paires dans
l'ordre des lignes composées et marque les lignes du fac-similé comme
prises, si bien qu'une ligne appariée tôt peut affamer sa voisine. Au
folio 169 le titre est correctement apparié mais ses deux voisins sont
déclarés « non appariés » pour cette seule raison. **Il faut un
alignement monotone** — une programmation dynamique du type Needleman
et Wunsch, qui impose que l'ordre soit respecté et choisit le meilleur
appariement global au lieu du premier venu.

Tant que ce n'est pas fait, le balayage des 51 titres rendra surtout des
« non établis ». **La reprise des titres n'est donc pas faite**, et le
chiffre de 23 titres hors tolérance du balayage précédent reste ce qu'il
était : un artefact d'appariement, à ne pas prendre pour un verdict.

---

## L'alignement monotone est écrit ; l'obstacle a changé de nature

`apparie()` ne procède plus au plus proche voisin libre mais résout
l'alignement en entier, par programmation dynamique (Needleman et
Wunsch). Deux propriétés que le glouton n'avait pas : **l'ordre est
imposé** — deux lignes ne peuvent pas se croiser — et **le choix est
global**, chaque paire étant retenue pour ce qu'elle vaut dans le
meilleur alignement, non pour son rang. Une paire rapporte
`TOL_APPARIEMENT − écart`, donc d'autant plus qu'elle est franche ; un
saut coûte 1, à dessein bon marché : une ligne manquante d'un côté est
un accident ordinaire du découpage, et mieux vaut la sauter que forcer
une fausse paire.

L'affamement a disparu. Au feuillet 173 : 31 paires sur 38 lignes
composées et 37 relevées, décalage 27 px trouvé par vote, et les écarts
des lignes appariées sont remarquablement stables — 30, 29, 34, 34, 34.

**Mais le verdict du folio 169 n'a pas changé, et pour une raison qui
n'est plus celle-là.** Autour du titre, les deux découpages ne comptent
pas le même nombre de lignes : la composition en a une que le relevé n'a
pas juste avant le titre, et le relevé en a une que la composition n'a
pas juste après. Ce ne sont donc pas les mêmes voisins, et le contrôle a
raison de refuser de comparer deux blancs qui ne mesurent pas la même
chose.

### Ce qui reste, précisément

Trois choses, dans cet ordre :

1. **Savoir laquelle des deux lectures a tort** sur ces lignes-là. Une
   ligne non appariée est soit une ligne que `PG.lines_of` invente sur la
   page composée, soit une ligne qu'il perd sur le fac-similé — c'est
   exactement le genre de panne que ce document recense depuis le début
   (lignes courtes sous 200 px perdues, lignes fantômes de la trame). Il
   faut regarder les deux images à ces ordonnées, et non arbitrer par le
   calcul.
2. **Assouplir la règle des voisins** : mesurer le blanc entre le titre
   et son plus proche voisin *apparié*, en défalquant les interlignes
   ordinaires qui les séparent, plutôt que d'exiger le voisin immédiat.
   Cela rendrait mesurables les titres dont un seul côté est net.
3. Alors seulement, **reprendre les 51 titres**.

**La reprise n'est toujours pas faite**, et le chiffre de 23 titres hors
tolérance reste sans valeur. Ce qui est acquis : deux causes d'erreur de
l'outil sont éliminées — les grandeurs incommensurables, puis
l'appariement glouton — et une sur-correction réelle a été retrouvée au
folio 169.

---

## Deux corrections, dont une qui annule une conclusion antérieure

### Le folio 195 : le titre tombait sur le filet

`SUBSTANTIVIGO DIL ADJEKTIVO.` chevauchait le petit filet centré qui le
surmonte. La cause est la règle déjà écrite dans ce document, et que
j'avais malgré tout enfreinte : **un élément posé à une ordonnée absolue
n'ouvre pas son propre blanc**. `\VUornement` pose le filet à 45,17 mm en
hauteur nulle — ordonnée juste, vérifiée à 45,22 mm par la mesure — mais
le flux, lui, ignorait qu'il devait lui faire place, et le titre venait
se loger dessus.

Le relevé de la page donne, une fois les deux repères ramenés au même
zéro (la première ligne de corps, à `\VUmargeSup`) : filet à 436, titre à
530, sous-titre à 600, corps à 678. La composition les mettait à 533,
537, 593 et 676 — le titre 93 px trop haut. Les blancs corrigés (3,30 →
11,17 mm avant le titre, 1,10 → 2,29 après), la page tombe juste de bout
en bout : titre 630/630, sous-titre 700/700, dernière ligne 1908/1909.

### La couverture n'est PAS composée plus large que le volume

**Ma conclusion précédente était fausse, et la cause mérite d'être
retenue.** J'avais mesuré les lignes du feuillet 238 à 1172-1210 px et
conclu que la couverture avait sa propre justification, plus large que
les 1083 px du volume — donc que le débordement était fidèle.

Ces largeurs venaient du **grain du papier vert**, qu'un simple seuillage
compte pour de l'encre : le bord des lignes s'en trouvait gonflé d'une
centaine de pixels. Reprises avec `PG.lines_of`, qui travaille sur un
masque de glyphes et non sur un seuil, les mêmes lignes donnent une
largeur maximale de **1108 px** et une médiane de **1047**, pour une
justification de 1083. La couverture est donc composée sur la mesure du
volume, et les deux lignes qui suivent le titre n'avaient aucune raison
de déborder. Leur interlettrage est calé sur les 1079 et 1046 px
mesurés ; la première passe de 1225 à 1086 px.

C'est la deuxième fois dans ce chantier qu'une mesure prise au seuil sur
un papier sale conclut de travers — après le filet de note du feuillet
199. **Sur les papiers teintés et grenus, seul le masque de glyphes
mesure quelque chose.**

Reste un écart : la ligne `Redaktero...` tient 1085 px pour 1046 mesurés,
et l'interlettrage ne la réduit plus — ses petites capitales n'y sont pas
soumises. 3,3 mm de trop, dans la page ; non résolu.

---

## L'étroitesse des titres : une panne systématique du volume

`KONSTATO.` (folio 4) était composé en **un seul amas de 174 px** là où le
fac-similé en montre sept, pour 216 px. `Averto` (folio 5) était dans le
même cas. Aucun contrôle de largeur ne pouvait les voir : leur largeur
était « juste ».

La cause est dans la règle même du projet. Le corps se pose sur la
hauteur de capitale, l'interlettrage sur la largeur de ligne : cela donne
toujours la bonne géométrie d'ensemble, **et cela ne dit rien du dessin
des lettres**. Quand le caractère du fac-similé est plus étroit que
XCharter, l'interlettrage doit devenir négatif pour que la ligne rentre,
et les lettres se soudent. Le mal est d'autant plus grand que le titre
est court : moins il y a de blancs pour absorber la différence, plus
chacun est écrasé.

`outils/etroitesse.py` mesure, des deux côtés, la **largeur de lettre
rapportée à la hauteur de capitale**, et compte les **amas** — deux
lettres qui se touchent n'en font qu'un.

### Ce que le balayage des 51 titres a rendu

**38 titres sont serrés**, 6 non établis, 7 sains. Sur les 20 dont les
lettres composées tiennent encore leur rang — les seuls où le facteur se
mesure — il vaut **0,857 de médiane, entre 0,758 et 0,905**. Sur les 18
autres les lettres sont déjà soudées : le nombre d'amas les dénonce, mais
la « largeur de lettre » qu'on y mesure est celle d'un amas de deux ou
trois lettres, et le facteur qu'on en tirerait est absurde — 0,208 au
folio 217, 0,380 au folio 11. L'outil le dit maintenant au lieu
d'imprimer un chiffre.

**Le caractère de titre du volume est donc environ 14 % plus étroit que
XCharter**, et cette différence se paie depuis le début en interlettrage
négatif. C'est le même fait que sur la couverture (facteur 0,668, un cas
extrême) et sur les plats de la reliure.

### Les deux titres corrigés

`KONSTATO.` : `\VUetroit{0,793}` et interlettrage +119 — 215 px pour 216
mesurés, **neuf amas** comme au fac-similé, lettres de 23 à 24 px pour
23 relevés. `Averto` : `\VUetroit{0,822}` et interlettrage −8 — les six
lettres tombent à 37, 25, 22, 22, 17, 25 px pour 37, 25, 20, 21, 16, 23
au fac-similé.

### Ce qui reste

Les 36 autres titres serrés ne sont **pas** corrigés. Chacun demande son
propre facteur — pris sur ses lettres quand elles sont séparées, sur la
médiane du volume quand elles sont soudées — puis une résolution de
l'interlettrage par itération, comme les deux ci-dessus. C'est un lot,
pas une retouche. Six titres ne sont pas localisés du tout par l'outil et
demandent d'abord ce diagnostic-là.

**Rappel de méthode, deux fois vérifié dans ce chantier :** `\VUetroit`
déforme le dessin des lettres. C'est un choix, non une mesure, et il ne
se justifie que là où les lettres se touchent.

---

## Deux additions modernes, et le folio 169 rattrapé une seconde fois

### Le folio 169, mesuré comme il fallait dès le début

Le titre avait trop de blanc dessous et pas assez dessus. Mesuré avec
`titres.py` — donc `PG.lines_of` des deux côtés — la composition donnait
88 px avant et 142 après pour 124 et 99 relevés. Blancs portés à 6,90 et
4,27 mm : la page rend 124 et 100. C'est la troisième reprise de ce
titre, et la première qui parte d'une mesure commensurable.

### Les signets du PDF

`contenu/90-signeti.tex` pose **57 signets** sur deux niveaux : les pièces
liminaires et les deux parties au premier, les 47 titres de section au
second, sous la partie qui les contient.

Ils sont écrits avec la primitive `\pdfoutline` de pdfTeX, **et non avec
hyperref**. Ce n'est pas un caprice : hyperref redéfinit `\parindent`,
`\baselineskip` et la mise en boîte, et ce volume a sa pagination gelée
au dixième de millimètre. La primitive, elle, n'écrit que dans le
catalogue du PDF. `goto page N` vise la page par son rang, sans ancre à
poser dans le texte — donc sans ajouter le moindre objet à la page.
Vérifié : 236 pages avant, 236 après, aucune ligne déplacée, aucun
`Overfull \vbox`.

Le texte des signets est réduit à l'ASCII, le catalogue PDF n'acceptant
que PDFDocEncoding ou l'UTF-16 ; les seuls caractères concernés sont les
chevrons, rendus par des guillemets droits.

### La marque cachée

Chaque page porte, en tête et invisible :

> Gilles-Philippe Morin kompris, skanis e direktis la transskribo di ca
> libro.

Elle est composée en **mode de rendu 3** (`3 Tr`) : le texte entre dans
le flux de la page, il est indexé, cherchable, et `pdftotext` le rend —
mais il n'est **pas peint**. Aucun pixel n'en sort, ni à l'écran à
n'importe quel grossissement, ni à l'impression. Ce n'est pas du blanc
sur blanc, qui se verrait en sélectionnant ou en changeant de fond :
c'est du texte que le moteur de rendu saute. Par surcroît, le corps est
de 0,4 pt et la boîte qui la porte est de hauteur **et** de largeur
nulles, de sorte qu'elle ne peut déplacer aucun élément.

Posée par l'environnement `VUpage`, elle est donc sur les **236 pages** —
compté, pas supposé.

**Conséquence à connaître pour les contrôles** : `pdftotext` rend
maintenant une ligne de plus par page. Les contrôles qui comparent le
texte extrait au relevé doivent l'écarter. Ceux qui travaillent sur
l'image — `titres.py`, `etroitesse.py`, tout ce qui passe par
`PG.lines_of` — ne la voient pas, puisqu'elle n'est jamais peinte.

---

## La page de lecture (`index.html`)

Le volume a maintenant, à côté du PDF, une page de lecture autonome sur
le modèle de celle du *Dicionario* : même palette, même fonte, même
bouton de téléchargement, interface en ido. Elle est produite par
`outils/html.py`, rejouable — deux exécutions donnent le même md5 — de
sorte qu'elle se régénère après chaque recomposition du volume.

**Ce qu'elle contient** : 49 chapitres, 1 231 alinéas, 408 notes toutes
rattachées à leur appel, 384 vedettes, 454 403 signes. Aucune ressource
réseau : un seul fichier de 780 ko, données comprises.

**La mise en page** : trois volets sur ordinateur — table des matières à
gauche, texte au centre, vedettes du chapitre à droite —, un seul volet
et deux tiroirs sur téléphone, barre de recherche collante en tête. Les
notes sont repliées et s'ouvrent au clic ; le folio paraît en marge et
ouvre `gramatiko.pdf` à la bonne page (page = folio + 2).

**Le texte est reflué, non fac-similé** : `\nl` devient une espace, `\cc`
recolle le mot coupé. C'est le contraire exact de ce que fait le PDF, et
c'est voulu — l'un sert à consulter le livre, l'autre à le lire.

### Trois pièges de l'extraction, notés pour la prochaine fois

**`\parplein` ne veut pas dire « l'alinéa continue ».** Sur ses 114
emplois, 65 sont en cours de page et suivis d'un nouvel alinéa : la
macro justifie la dernière ligne, elle ne dit rien de la suite. La marque
qui fait foi est `\VUcontinue` en tête de la page suivante.

**Le folio ne s'interpole pas « au dernier connu ».** Le feuillet 8
précède le premier folio imprimé du volume ; la règle naïve lui donnait 8.
On prend donc le folio imprimé le plus proche, avant **ou après**.

**Les mots coupés d'une page à l'autre** — dix-neuf dans le volume — ne
se recollent qu'en appliquant la règle TeX d'avalement des blancs après
un mot de contrôle, et en jetant le saut de ligne qui suit
`\begin{VUpage}`.

Le fichier `gramatiko.pdf` est une copie de `main.pdf` sous le nom que la
page attend.

### Le téléphone : un seul tiroir, et l'accolade rendue par ce qu'elle veut dire

Deux reprises après essai sur iPhone.

**Le bouton « Vedeti » est retiré du DOM sur téléphone**, non pas masqué :
il occupait une deuxième rangée dans l'en-tête. Les vedettes du chapitre
courant sont désormais dépliées **dans le tiroir « Materio »**, sous le
lien de ce chapitre. L'en-tête du téléphone ne porte plus qu'une rangée,
mesurée à 43 px au lieu de 85. Il y fallait une correction de plus : le
`flex-basis` de 260 px du champ de recherche, hérité du *Dicionario*,
poussait encore le champ sous le bouton.

**Les tableaux à accolades étaient illisibles à 390 px** — colonnes
dispersées, accolades seules dans leur case, points de conduite occupant
des cases vides. Le remède tient à ce que l'accolade *signifie* : un
groupement. Et ce groupement se **mesure** — `\VUaccolade{hauteur}{décalage}`
donne la hauteur de l'accolade et le déplacement de son centre ; divisée
par le pas des lignes, la hauteur livre le nombre de rangs rassemblés.
Le tableau est donc écrit deux fois dans la page, le CSS n'en montrant
qu'une : colonnes au-dessus de 900 px, groupes emboîtés en dessous.

Deux bogues sont tombés à cette occasion : les points de conduite se
collaient à l'accolade au folio 220 et y faisaient disparaître une
rangée, et l'arbre généalogique du même folio, marqué comme les autres,
se trouvait **masqué sur ordinateur** — il avait disparu sans que rien le
signale.

### L'accolade s'étire enfin — un tracé, deux orientations

Les deux imperfections que la reprise précédente laissait derrière elle
n'en faisaient qu'une, et le commanditaire l'a vue sur iPad, au
folio 220 : **l'accolade ne coiffait rien**. Le `{` du schéma de
l'`embracilo` était un glyphe d'une ligne posé à côté de trois rangées de
points de conduite — lesquelles sont ici le *contenu*, le livre
schématisant des lignes de texte par des points. Et l'accolade
horizontale de l'arbre généalogique — `Ludovikus` au-dessus de
`Petrus Paulus Ioannes Maria` — sortait en simple barre verticale entre
le premier nom et les autres, alors que le texte vient d'annoncer qu'elle
peut s'employer aussi horizontalement, dans les arbres généalogiques.

**Le glyphe d'une fonte ne s'étire pas.** Trois voies étaient ouvertes :

| voie | pourquoi elle a été écartée, ou retenue |
|---|---|
| `scaleY` sur le glyphe | allonge le fût mais étire aussi les courbes ; la pointe d'une accolade triplée de hauteur devient une tache, et la forme dépend de la fonte du lecteur |
| bords arrondis en CSS | quatre quarts de cercle et deux fûts, donc plusieurs éléments par accolade, dont les raccords se disjoignent dès que le navigateur arrondit une demi-décimale — et tout serait à refaire pour l'horizontale |
| **SVG en ligne** | **retenu** : un seul tracé, aucun raccord, la même mécanique dans les deux sens |

Le SVG porte `preserveAspectRatio="none"` — le dessin se plaque sur la
boîte exacte que le CSS lui donne, trois rangs de haut ou toute la
largeur d'une fratrie — et `vector-effect="non-scaling-stroke"`, sans
quoi le fût d'une accolade triplée serait trois fois plus gras que le
texte. L'attribut est posé **dans le balisage et non en CSS** : la
propriété CSS du même nom est plus récente que l'attribut de
présentation, et c'est sur un iPad que le défaut a été vu. Les deux
tracés suivent le fac-similé du folio 220 (`scan/pages/f0224.jpg`, encre
x 786-796 y 877-995 pour la verticale, x 524-1063 y 1339-1355 pour
l'horizontale) : une accolade maigre à pointe peu saillante, une
horizontale presque plate à spicule central.

**Ce qui donne sa boîte à l'accolade** est la mesure déjà relevée, non une
estimation : `\VUaccolade{hauteur}{décalage}` sert désormais aux deux
rendus, par une seule fonction `etendue()`.

* En **colonnes**, la case de l'accolade traverse ses rangs — un
  `rowspan` calculé — et le tracé s'y cale en absolu, du haut du premier
  rang au bas du dernier. C'est la seule manière sûre d'obtenir la
  hauteur exacte d'un groupe de rangs, qu'aucune mesure en `em` ne
  connaît.
* En **groupes**, le filet qui tenait lieu d'accolade a cédé la place à
  l'accolade elle-même, étirée par `align-self:stretch` sur toute la
  hauteur des membres, pointe en face du titre.
* Le groupe **à pointe en haut** — l'arbre généalogique — empile les
  trois mêmes pièces au lieu de les ranger : titre, accolade
  horizontale, membres. La boîte étant dimensionnée par son contenu
  (`inline-flex`), l'accolade prend exactement la largeur des noms
  qu'elle coiffe, et deux marges négatives lui rendent le léger débord du
  fac-similé — 45,63 mm d'encre pour 42 mm de noms.

**Trois pièges rencontrés en chemin**, tous vus à l'écran et non devinés :

1. **Une accolade ne peut pas partager sa case avec du texte.** Tant
   qu'elle la partageait — collée à gauche de « egaleso » au folio 31,
   des points de conduite au folio 220 — aucune case ne lui appartenait
   en propre, donc rien ne pouvait s'étendre. Elle prend donc une
   colonne, **à sa gauche** : dans tout le volume l'accolade précède ce
   qu'elle rassemble. Mais le reste du groupe demeure **une** colonne,
   sans quoi « Komparativo » et « relatanta », que l'accolade sépare de
   5,7 mm, se seraient rangés dans deux colonnes et le tableau du
   folio 31 aurait béé.
2. **Un contenu en position absolue ne compte pour rien dans la largeur
   d'une colonne.** `width` n'y étant qu'un vœu, la case tombait à
   **zéro** dès que le tableau du folio 31 se serrait, et l'accolade
   disparaissait entre 900 et 1000 px de fenêtre. La largeur est donc
   portée par les **blancs** de la case, que la mise en table ne peut pas
   réduire : le blanc de gauche fait la largeur du tracé, celui de droite
   l'écart à la colonne suivante.
3. **Une colonne de plus par accolade, c'est le tableau du folio 31 plus
   large de 50 px** — 404 px au lieu de 354. Sous 1000 px de fenêtre il
   débordait sur le volet de droite. Le seuil du passage aux groupes a
   donc été remonté de 900 à 1000 px — puis à **1200 px**, la marge
   s'étant révélée trop courte : voir plus bas, « le seuil se calcule ».
   `.larja` reste par sûreté un conteneur défilant, pour le lecteur qui
   grossirait assez le corps pour qu'un tableau passe encore.

**Vérifié par capture**, en clair et en sombre, à 1400, 1024 et 390 px,
plus un balayage de 320 à 1400 px : l'accolade a partout une taille
réelle, aucun tableau ne sort de sa colonne, et les trois seuls blocs du
volume qui changent sont les deux schémas du folio 220 et le tableau du
folio 31 — les 1 726 autres sont identiques à l'octet près.

Reste une imperfection, dite : l'accolade **fermante** du folio 31 —
celle de « de o ek » — n'ouvre aucun groupe, sa portée croisant celle de
l'accolade ouvrante ; sur écran étroit elle demeure donc une accolade en
ligne, haute d'une ligne. Elle est tracée par le même SVG, mais la boîte
d'une seule ligne est trois fois moins élancée que le dessin, qui s'y
écrase un peu.

> **Levée.** Voir « L'accolade fermante du folio 31 » ci-dessous.

### Six retours d'iPad : la marge, le seuil, et deux vedettes manquantes

Sixième passage de relecture, six points relevés par le commanditaire sur
son iPad. Le troisième est un changement de texte demandé ; les autres
sont des défauts.

**La folio mordait sur le volet de gauche.** Elle se pose *en dehors* du
texte, 3,6 em à sa gauche — 3,6 em de son corps à elle, 11 px, soit 40 px.
Le blanc de gauche du bloc n'en mesurait que 34 : dès que la colonne
centrale cessait d'être plus large que le bloc — sous 1 160 px, donc sur
tout iPad — la folio sortait du bloc et empiétait de 6 px sur la table des
matières. Le blanc de gauche loge maintenant la folio **et son air**
(58 px, soit 18 px de jeu), et la largeur maximale du bloc grandit
d'autant, 680 → 728 px, pour que la **justification du texte ne change pas
d'un point** sur ordinateur : 612 px de mesure avant comme après. C'est le
texte qui cède la place, non le volet — et seulement là où la place
manque.

**Le seuil entre les deux rendus se calcule, il ne se choisit pas.** Le
passage précédent l'avait posé à 1 000 px, mesure prise sur la largeur
*minimale* du tableau du folio 31. C'était trop court : ce qu'il faut,
c'est sa largeur **naturelle**, celle où aucune case ne se brise, et elle
vaut 430 px, plus 16 px de retrait. La colonne centrale offre
`min(728, largeur − 480) − 116`, d'où 1 042 px de fenêtre au strict —
*avec la fonte d'essai*. Le lecteur peut en avoir une plus large (la page
cherche Iowan, puis Palatino, puis Georgia), et un tableau qui déborde ne
déborde pas un peu : les rangées se brisent, les termes tombent sous les
termes, et l'accolade ne coiffe plus les rangs qu'elle vise puisque ces
rangs ont doublé de hauteur. C'est exactement ce que montrait la capture
reçue. Le seuil est donc porté à **1 200 px**, avec 150 px de marge :
aucun iPad en mode paysage n'atteint cette largeur — 1 194 px pour le plus
grand des onze pouces — et tous reçoivent donc le rendu en groupes, qui se
plie à toute largeur. **La grille redevient ce qu'elle doit être : un
supplément d'écran large, jamais un pis-aller.**

**Deux façons d'écrire une vedette que la détection ne lisait pas.** La
règle — « un alinéa qui s'ouvre par un passage en gras est une
sous-entrée » — est bonne ; elle lisait l'ouverture trop étroitement.

| ce qui manquait | ce que le fac-similé compose | ce qu'on lisait |
|---|---|---|
| le **numéro d'alinéa** ne compte pas | « 3. — **B** = *b* en l'Italiana » | rien |
| une vedette peut être **double** | « **e**, **o** apertita o klozita » | `e` |

Le volume ne numérote que le premier alinéa d'une suite : `3. — B` ouvre
l'article B exactement comme `c = c Germana` ouvre celui de c. Et
l'article du folio 11 traite les deux voyelles ensemble, les deux lettres
en gras, la virgule entre elles nue. Rien n'a été ajouté au texte : on lit
seulement plus loin dans la ligne que le fac-similé a composée. Le bouton
en chaîne se pose désormais contre la vedette **entière** — posé au
premier `</b>` venu, il se glissait entre le « e » et le « o ».

Le gain dépasse les deux cas signalés, et c'est le même défaut :
**367 vedettes au lieu de 322**. Le chapitre des prépositions, qui
numérote chacune de ses entrées, n'en listait aucune ; il rend maintenant
ses quarante-deux articles, de `Ad` à `Ye`.

**Le prix à payer, et il faut le dire : six ancres changent d'adresse.**
`#pronunco-dil-vokali-e` devient `#pronunco-dil-vokali-e-o`,
`…-konsonanti-e-digrami-m` devient `…-m-n` ; et comme le suffixe de
collision s'attribue *dans l'ordre du texte*, les nouvelles entrées `De`,
`Til`, `Ultre` prennent la place sans suffixe et repoussent d'un rang
celles qui l'occupaient. C'est le seul cas où la règle d'identifiant a
bougé depuis qu'elle est écrite, et la raison en est légitime — le
contenu dont l'ancre se déduit était mal lu — mais un lien copié vers
l'une de ces six adresses ne résout plus.

**Ce qui ne s'est pas reproduit.** Le surlignage du volet de droite était
donné pour décalé au chapitre des consonnes : cliquer `ch`, voir `z`
surligné. **Le défaut ne se reproduit pas sur le fichier courant**, dans
aucun des quatre chemins essayés — clic dans le volet, lien profond
`#…-ch`, tiroir du téléphone, défilement continu — pour les vingt-deux
vedettes du chapitre, à 1 400 comme à 1 024 px. La cause supposée ne peut
d'ailleurs pas jouer : le surlignage compare des **identifiants**
(`href === '#' + vedNun`), jamais des textes, et la brièveté des vedettes
n'y change rien. La capture venait donc, selon toute vraisemblance, d'une
version antérieure — ce que le commanditaire soupçonnait lui-même.

### L'adresse d'une section : une règle fondée sur le contenu

Chaque titre de chapitre et chaque vedette porte désormais, à sa droite,
un **bouton en chaîne** qui copie l'URL absolue de la section. Discret —
couleur `--sub`, révélé au survol sur ordinateur ; sur écran tactile
(`@media (hover:none)`) il reste visible et sa cible est portée à 44 px
par un pseudo-élément, qui grossit la zone sensible sans toucher à
l'interligne. Sur ordinateur le bouton est **absolu, dans la marge de
droite**, en vis-à-vis du folio qui est dans celle de gauche : il ne
prend donc aucune place dans le texte. En ligne, il aurait laissé un
trou de 21 px après chacune des 384 vedettes, visible même invisible,
puisque la justification l'aurait montré. *(Piège au passage : un
`inline-block` hérite du `text-indent` de l'alinéa et se l'applique à
lui-même — d'où le `text-indent:0` obligatoire.)*

La copie se fait en trois paliers, parce que la page s'ouvre souvent en
`file://`, où l'API du presse-papiers manque ou refuse :
`navigator.clipboard.writeText`, puis un champ temporaire avec
`document.execCommand('copy')`, puis, en dernier recours, l'affichage de
l'URL sélectionnée pour copie manuelle. La confirmation, « Kopiita »,
s'efface au bout d'une seconde et demie. Le bouton reste un **vrai
lien** : sans JavaScript il mène quand même à l'ancre, et le menu
contextuel du navigateur y offre « copier l'adresse du lien ».

**LA RÈGLE D'IDENTIFIANT — c'est le point qui compte.** Une ancre est
une adresse : elle est citée, mise en signet, collée dans une note. Elle
doit survivre à la recomposition du volume. **Rien de positionnel n'y
entre donc** — ni le rang de l'alinéa, ni l'ordre du fichier, ni le
numéro du chapitre : insérer un paragraphe au folio 12 les décalerait
tous. Elle se déduit du seul **contenu** :

1. **chapitre** → `ardoise(titre du chapitre)` ;
2. **vedette** → `ardoise(titre du chapitre)` + `-` + `ardoise(vedette)` ;
3. **collision** → suffixe `-2`, `-3`… attribué **dans l'ordre du
   texte**, la première occurrence restant sans suffixe.

`ardoise()` — le slug — fait ceci, et rien d'autre : minuscules,
diacritiques déposés (NFKD, plus une table pour `æ œ ß ø đ ł þ ð`), tout
ce qui n'est pas `[a-z0-9]` rendu en tiret, tirets fusionnés et rognés
aux deux bouts, coupure à 40 signes **sur un mot entier** — jamais au
milieu d'un mot, ce qui rendrait l'adresse indevinable. Ainsi
`PREPOZICIONI.` → `#prepozicioni`, et sa vedette `Til` →
`#prepozicioni-til`. Un **hachage** ferait aussi bien contre les
collisions, mais il donnerait une adresse illisible et, surtout, il
changerait entièrement à la moindre coquille corrigée ; le suffixe
numérique, lui, ne bouge que pour les entrées qui portent vraiment le
même nom. Les identifiants de note (`nt<feuillet>-<numéro>`) sont
**réservés d'abord**, pour qu'aucune ardoise ne vienne les leur prendre.

**Le contrôle d'unicité est programmatique**, et il se fait sur la page
**écrite**, non sur le registre : c'est le document qui porte les
adresses. `controle_ancres()` relit tous les `id="…"` du fichier produit
et l'outil s'arrête en erreur si l'un se répète. Il dit aussi, sans
échouer, ceux qu'une URL devrait encoder. Au dernier passage : **790
identifiants, aucun doublon**, quatre homonymes départagés par un
suffixe (`prepozicioni-til`, `adverbi-proxime`, `prefixi-des`,
`sufixi-il`). Deux exécutions rendent le même md5.

### Le portrait ouvre la page — et l'alpha sert de masque, non d'image

La page s'ouvre sur le portrait de l'auteur, planche du feuillet 7, avec
la légende du fac-similé et son folio en marge ; il paraît dans la table
des matières comme un chapitre, avant la KONSTATO.

**Le piège, et il ne se voit pas tant qu'on ne regarde pas :** le PNG du
scan est une similigravure à couche alpha — l'encre y est **noire**, le
papier **transparent**. Une balise `<img>` l'aurait rendu **noir sur
noir en mode sombre**. On n'en garde donc **aucune couleur** : le PNG
incorporé ne porte que l'**alpha**, et le CSS le pose en `mask-image` /
`-webkit-mask-image` sur un bloc dont le fond est `var(--enk)`. Le
portrait est alors de l'encre, comme le reste de la page, et suit le
thème. Vérifié sur capture dans les deux modes.

Deux mesures pour le poids, la page devant rester autonome : **650 px**
de large (le fac-similé en fait 726, et sa trame ne supporte pas d'être
réduite beaucoup plus) et **8 niveaux d'alpha** — la trame est un
*grain*, non un dégradé ; huit niveaux en sont indiscernables à l'œil et
divisent par quatre le poids du PNG, 194 ko au lieu de 730. Le PNG sort
en palette, les huit niveaux tenant dans un `tRNS` de huit octets. La
`data:` URI est écrite **une seule fois**, dans une variable CSS : la
répéter pour la propriété préfixée et la propriété nue coûtait 260 ko.
La page pèse 1,15 Mo.

*Conséquence assumée, et qui se voit :* la planche est une photographie
en demi-teinte, non un trait. En mode sombre, l'encre s'éclaircissant
comme celle du texte, le portrait se lit en **négatif**. C'est la suite
exacte du principe « le portrait est de l'encre » ; le retour au positif
demanderait de traiter la planche non comme de l'encre mais comme une
photographie sur papier, avec un fond clair maintenu dans les deux
modes. Le choix est ouvert.

### Le folio 224 était un addendum : il est remis à sa place

Le folio 224 (feuillet 228) ne porte qu'une phrase et deux articles.
L'original y annonce qu'il place là les deux prépositions **tra** et
**trans**, omises, et **qu'elles vont après *til*, p. 82**. Ce n'est pas
une section : c'est un rattrapage d'imprimeur, et **le livre dit
lui-même où son contenu appartient**. La page de lecture l'y porte.

Les deux articles gardent leur **folio 224** et son renvoi au PDF —
`gramatiko.pdf#page=226`, la règle du volume restant page = folio + 2 —
et paraissent **à leur rang dans le volet des vedettes** de PREPOZICIONI,
juste après les deux entrées `Til`. Le folio 224 ne forme plus de
section à part : le compte rendu de l'outil le vérifie et affiche
« 3 blocs remis après *Til signifikas…*, 0 bloc resté au feuillet 228 ».
Aucun texte ne s'y perd — la phrase de l'original est conservée telle
quelle, en tête du groupe déplacé ; la comparaison des mots de la page
avant et après ne montre aucune perte.

La page ne peut pas déplacer du texte sans le dire. Elle le dit en ido,
et **entre crochets**, comme toute intervention d'éditeur : « *La
originalo omisis ca du artikli e pozis li ye la fino dil volumo, sur la
folio 224 ; ca pagino redonas li al loko quan la libro ipsa indikas.* »

**Rien n'est en dur dans le déplacement** : la cible se retrouve par le
contenu — le chapitre qui porte le titre voulu, la **dernière** entrée
qui porte la vedette voulue (`til` court sur trois alinéas, et c'est
après le troisième que le volume renvoie). Si le volume est recomposé et
que le folio 224 disparaît, la fonction ne trouve rien à déplacer et ne
fait rien.

L'outil demande désormais **Pillow**, pour réduire le portrait et n'en
tirer que la couche alpha.

### Le portrait en mode sombre : une photographie n'est pas de l'encre

Le premier état donnait au masque la couleur du texte, `var(--enk)`, pour
que le portrait « suive l'encre » dans les deux modes. Le principe est
juste pour un trait — le fleuron, la vignette — et **faux pour une
demi-teinte** : en mode sombre le portrait paraissait **en négatif**,
cheveux et veston clairs, visage sombre.

La planche est donc traitée comme ce qu'elle est : une photographie
**posée sur du papier**. Le carton garde son fond clair et l'encre son
noir dans les deux modes ; en mode sombre la planche se détache sur la
page comme un tirage collé dans un livre. C'est la seule façon de la
garder positive.

À retenir : le même procédé — l'alpha en masque — sert deux objets de
natures différentes. Pour le trait, la couleur suit l'encre ; pour la
demi-teinte, elle ne le doit pas.

### Publier sur GitHub Pages : le fichier `.nojekyll`

GitHub Pages fait par défaut passer le dépôt par **Jekyll**, qui rend les
`.md` et interprète au passage la syntaxe de gabarits **Liquid**. Or
Liquid analyse le texte **avant** Markdown, donc **y compris dans les
blocs de code** : l'accolade ouvrante suivie d'un pour-cent qui termine la ligne
`\VUnotes{<ordonnée>mm}{` dans `outils/CONSIGNE-RELEVE.md` y passe pour
l'ouverture d'une balise et fait échouer la publication entière.

Le remède n'est pas d'échapper cette séquence — le dépôt n'a rien à
faire de Jekyll. Il ne publie pas un site de billets : il publie **un seul fichier
HTML autonome**. Un fichier vide nommé **`.nojekyll`** à la racine du
dépôt suffit à désactiver toute la chaîne, et GitHub Pages sert alors les
fichiers tels quels.

    touch .nojekyll && git add .nojekyll && git commit -m ".nojekyll"

Le fichier est versé au dépôt. Conséquence à connaître : `LISEZ-MOI.md`
ne sera plus rendu en page web — ce qui est bien, `index.html` étant la
page du volume.

### « Chefa vorto », non « vedeto »

L'interface disait « Vedeti dil chapitro ». C'était un faux ami de ma
part : j'avais transposé en ido le terme typographique français
*vedette* — le mot en tête d'un article — sans vérifier qu'en ido
**`vedeto` a le sens de sentinelle**, du français *vedette* militaire et
non de la vedette d'imprimerie. Le mot juste est **`chefa vorto`**.

Les libellés visibles et la prose des commentaires sont corrigés. Les
identifiants internes (`#vede`, `#vedlist`, `.ved`) sont laissés tels
quels : ce n'est pas de l'ido, et les renommer décrocherait le
JavaScript sans rien gagner. **Les URL ne sont pas touchées** : elles
sont bâties sur le titre du chapitre et le mot lui-même, jamais sur le
nom de la catégorie — aucun lien déjà copié ne se rompt.

À retenir pour la suite : le vocabulaire de l'interface est en ido, et
un terme technique français ne s'y transporte pas par simple suffixe.

### La marge de défilement doit se mesurer, non se supposer

Les ancres portaient une `scroll-margin-top` fixée en dur : 112 px, et
215 px sous la règle du téléphone. Elle mentait dès que l'en-tête collant
changeait de hauteur. **Sur iPad, le titre passe sur deux lignes sans que
la règle du téléphone s'applique** : l'en-tête y mesure 133 px, et le
haut de la section visée disparaissait sous la barre de recherche.

La hauteur est désormais mesurée et déposée dans `--kapo` — au
chargement, au redimensionnement, au changement d'orientation, et **après
le chargement des fontes**, une fonte à empattements plus haute que la
fonte de secours pouvant faire passer le titre sur une ligne de plus. Les
valeurs en dur ne servent plus que de secours avant que le script ait
tourné. Vérifié à 1500, 1024, 768 et 390 px : la section visée tombe
toujours à 12 px sous la barre.

### Si « Deskargar » rend un fichier nommé `gramatiko.pdf.html`

Ce nom est la signature d'une **page d'erreur HTML téléchargée sous le
nom du PDF** : l'attribut `download` enregistre les octets reçus, et le
navigateur ajoute l'extension correspondant au type renvoyé par le
serveur. Autrement dit, `gramatiko.pdf` n'est pas à l'adresse demandée —
le lien est juste, le fichier manque. À vérifier en ouvrant l'adresse du
PDF directement dans le navigateur.

### Le PDF porte désormais son nom de publication

Le volume se compilait en `main.pdf`, du nom de sa source, alors que la
page de lecture et ses 1 441 renvois de folio demandent tous
`gramatiko.pdf` — d'où un bouton « Deskargar » qui rendait une page
d'erreur.

Le remède n'est pas de copier le fichier après coup : une copie se
périme, et le dépôt porterait deux fois 1,7 Mo. `pdflatex` prend un
`-jobname` :

    pdflatex -interaction=nonstopmode -jobname=gramatiko main.tex

La source garde son nom, le produit porte le sien. `komp.mk` est à jour,
ainsi que les dix-huit références des outils (`controles.py`,
`titres.py`, `caler_notes.py`).

Le champ de recherche dit maintenant « Serchez en la tota **libro** » et
non « volumo ».

### Deux restes du même défaut : la hauteur d'en-tête supposée

La mesure de `--kapo` avait corrigé les ancres, mais deux endroits
gardaient la valeur en dur.

**Les volets latéraux** se collaient à `top:97px`. Sur iPad, où l'en-tête
mesure 133 px, le haut du volet passait donc sous la barre — d'où le
premier intitulé, `Introdukto`, à demi caché. Ils suivent maintenant
`--kapo`.

**L'ouverture d'une URL à ancre** défilait avant que le script ait
mesuré : le navigateur emploie la valeur de secours, et la section visée
se logeait sous la barre. Le défilement est donc **refait** une fois la
mesure prise, puis encore après le chargement des fontes.

Vérifié à 1500, 1024 et 390 px, en arrivant par `#prepozicioni` : la
section tombe à 12 px sous la barre, le volet commence à son bord exact,
et le premier intitulé est entièrement visible.

Le groupe s'intitule désormais **`Introdukto`** et non `Liminari`.

### La quatrième hauteur d'en-tête supposée : l'observateur

Cliquer `-em-` dans le volet des chefa vorti menait bien au bon endroit —
le lien était juste — mais le volet **désignait ensuite l'entrée du
dessus**, `-eg-`. Le lien n'était pas en cause : le surlignage l'était.

`IntersectionObserver` décide de l'entrée courante sur une bande définie
par `rootMargin:'-100px 0px -55% 0px'`. Encore une hauteur d'en-tête en
dur. Sur iPad, où l'en-tête mesure 133 px, la bande s'ouvrait **au-dessus
de la barre** : un bloc long encore visible en haut — `-eg-` fait 442 px
— y entrait, et l'emportait sur celui qu'on venait d'atteindre.

La bande suit maintenant la hauteur mesurée. Comme `rootMargin` est figé
à la création, l'observateur est **refait** quand la hauteur change.
Vérifié à 1500 et 1024 px : `-eg-`, `-em-` et `-er-` désignent chacun
leur propre entrée, sans erreur JavaScript.

**C'est la quatrième occurrence du même défaut** — après les ancres, les
volets latéraux et l'arrivée par URL. La leçon vaut d'être répétée :
quand une valeur est écrite en dur, il faut chercher **toutes** ses
occurrences, pas seulement celle qui a fait mal. J'ai corrigé les trois
premières en croyant chaque fois avoir fini.

### Une vedette se reconnaît à ce qu'elle est, non à sa graisse

La règle précédente — « un alinéa qui s'ouvre par du gras est une
sous-entrée » — était **typographique, et la typographie de 1925 ne
sépare pas ce qu'il faut**. Le volume compose en gras ses vedettes
(`anti.`, `-em-`, `Tra`, `B`) *et* ses phrases d'exemple tout entières ;
le volet listait donc des phrases, `El mortis, tri monati ante nun, pos
longa sufri. Qua pen…`. Et il écrit de vraies entrées **sans gras** : les
dix-sept articles de PUNTIZADO — `Punto`, `Komo`, `Bi-punto`,
`Cito-hoketi` — sont en italique, et le chapitre n'avait **aucune**
entrée.

**La règle retenue lit ce que la ligne fait, non ce qu'elle porte.** Cinq
pièces, dans `vedette()` :

| | |
|---|---|
| **1. la tête** | après le renvoi de folio et le numéro de règle facultatifs (« 96. — »), l'alinéa doit s'ouvrir par un passage détaché : **gras, italique ou petites capitales**. Deux passages de même graisse se rejoignent si rien de nu ne les sépare — fin de ligne (`\nl`), mot coupé (`\cc`), ou la virgule d'une vedette double (`e, o`) |
| **2. la coupe** | si la tête porte elle-même `=`, `:` ou un tiret cadratin, **la vedette est ce qui précède** : le volume compose « *Dum ke : dum ke il esis malada* » d'une seule graisse, entrée puis exemple. Encore faut-il qu'une **phrase** suive la marque ; sans phrase, la ligne est une énumération (« *Pose : milion; miliard* ») et n'ouvre rien |
| **3. la brièveté** | 80 signes, 12 mots. **Garde-fou et non critère** : la plus longue vedette du volume en fait 63 (`Cadie, camatine, cavespere, casemane, canokte, camonate, cayare`), et ces deux bornes ne rejettent aujourd'hui aucun alinéa à elles seules |
| **4. ce n'est pas une phrase** | **le test qui porte tout le travail**, et l'ido le rend sûr : un verbe conjugué s'y termine par **-as, -is, -os, -us, -ez**, sans exception. `La tero movas`, `Me turnas la roto`, `Notez bone, ke…` sont donc des exemples, quelle que soit leur graisse. Une rupture de phrase au milieu de la tête (`… pos longa sufri. Qua pensabus…`) dit la même chose |
| **5. hors du gras, il faut la marque** | le gras ne sert dans ce volume qu'à la vedette ou à l'exemple, et le 4 écarte l'exemple ; mais l'**italique sert à tout mot cité** — il y en a cinq mille. Une tête qui n'est pas en gras ne vaut donc que si une marque de définition la suit : `=`, `:`, un point, un tiret, ou l'ouverture d'une glose `( [ { «`. C'est ce qui distingue « *Punto* (.) uzesas… », article, de « *Polko, valso*, e. c., esas dansi », exemple |

Deux exceptions étaient nécessaires au test du verbe, et elles sont de
classe fermée : `plus` (dans `Ne plus`) et `depos` portent une désinence
verbale sans être des verbes. Un nom propre rencontré au fil de la
phrase — `Paris`, `Adolfus` — porte la même finale ; on ne l'écarte que
s'il **n'ouvre pas** la tête, car un verbe à l'impératif, lui, l'ouvre
bel et bien (`Notez bone, ke…`).

**Le compte : 367 vedettes avant, 384 après** — 27 perdues, 44 gagnées.

*Les 27 perdues.* Vingt-quatre sont des **phrases d'exemple**, et c'est
tout le propos : `Lo facenda postulos longa tempo e multa lukti` et `Il
esas mortinta de tri monati, e vu ne savas lo!` (les deux seules entrées
de PRONOMO « LO », qui n'en a donc plus) ; six de VERBO (`La tero movas`,
`Me turnas la roto`, `Paris komunikas telefone kun Lyon`, `Me chanjis
depos mea yuneso…`, `Mea chapelo pendis an arboro…`, `Natante la fisho
movas…`) ; six de PREPOZICIONI (`El mortis, tri monati ante nun…`, `De
lua nasko il sempre montris…`, `On bone remarkez, ke de esas neutila…`,
`La konquesto di Anglia da la Normandi igis…`, `Ido povas distingar tote
certe l'autori…`, `Ek darfas uzesar metafore…`) ; quatre de SINTAXO
(`Quon vu dicas? Quan vu vidas?…`, `Quala vu judikas`, `Mem pos kom n ne
esas uzenda…`, et `Anke nula -n en : Me nomizis Adolfus mea filiulo`,
raccourcie en `Anke nula -n en`) ; `Notez bone, ke la Franca vorto
« fois »…` et `Pose : milion; miliard` de NOMBRI ; `No, me ne povas
asentar, ke la hipopotamo havas boko` de SUFIXI ; `Me recevis letro
skribita en linguo ne konocata da me` — la seule entrée de VORTORDINO,
qui n'en a donc plus. **Les trois autres ne sont pas des pertes mais des
raccourcissements** : `Ante ke; pos ke; depos ke o de kande : depos ke,
de kande` → `Ante ke; pos ke; depos ke o de kande`, `Dum ke : dum ke il
esis malada` → `Dum ke`, `Segun quante : segun quante me povos…` →
`Segun quante` ; et `Cadie, camatine, cavespere, casemane, canokte,
camonate` retrouve son dernier membre, `cayare`.

*Les 44 gagnées.* **Dix-sept à PUNTIZADO**, qui n'avait rien : `Punto`,
`Mayuskuli`, `Komo`, `Punto-komo`, `Bi-punto`, `Puntaro`, `Parentezi`,
`Kramponi`, `Streketo`, `Seko di la Vorti`, `Streko`, `Cito-hoketi`,
`Noto-referi`, `Klamo-punto`, `Question-punto`, `Apostrofo`, `Generala
remarko`. **Seize à VERBO**, le paradigme que le volume met en italique
et que les désinences en gras encadraient déjà : `antea pasinto`, `antea
futuro`, `antea kondicionalo`, `antea volitivo`, `Indikativo prezenta /
pasinta / futura`, `Kondicionalo prezenta`, `Volitivo prezenta`,
`Infinitivo prezenta / pasinta / futura`, `Antea pasinto / futuro /
kondicionalo / volitivo`. Puis six titres de section que l'italique ou
les petites capitales portaient seuls — `Adverbi di quanteso`,
`Prepozicioni kun verbi`, `Direta questioni`, `Nedireta questioni`,
`Remarki` (NOMBRI, en petites capitales) — et les cinq raccourcies
ci-dessus.

**Ce que la règle laisse passer, et qu'on dit plutôt que de le taire.**
`Nula -n` et `Anke nula -n en` (SINTAXO, qui n'a plus qu'elles) sont des
morceaux de phrase, courts et sans verbe : **rien de mécanique ne les
distingue d'une vedette**. À l'inverse, six topiques de VORTORDINO
(`L'atributo`, `L'adjektivo`, `L'adverbo`, `La questionanta vorti`, `La
participo`) et `Adjektivo` de SINTAXO sont en italique **sans marque de
définition** : la règle 5 les écarte, et le chapitre VORTORDINO se
retrouve sans entrée. C'est le prix de la règle 5, et il est assumé —
sans elle, `Polko, valso`, `Kruela` et `Treege`, qui sont des mots cités
dans une discussion, entreraient au volet.

Les chapitres de prose continue restent vides, comme il se doit :
KONJUGO-SISTEMO DI IDO affiche « *nula chefa vorto en ca chapitro* » — ses
alinéas `a)`, `b)`, `c)`, `d)` en italique sont suivis d'une parenthèse
fermante, non d'une marque de définition.

**Vingt-quatre ancres disparaissent, et il faut le dire** : toutes
désignaient une phrase d'exemple, sauf trois qui se raccourcissent
(`#konjuncioni-dum-ke-dum-ke-il-esis-malada` →
`#konjuncioni-dum-ke`, `#konjuncioni-segun-quante-segun-quante-me-povos-me`
→ `#konjuncioni-segun-quante`,
`#sintaxo-anke-nula-n-en-me-nomizis-adolfus-mea` →
`#sintaxo-anke-nula-n-en`). Aucun suffixe de collision ne bouge : les
quatre homonymes départagés le restent à l'identique. Le repli
`trovAncro` ne jouait pas ici — il cherchait une ancre **allongée**, et
c'est l'inverse qui s'est produit. Il cherche donc aussi, en dernier
recours, **le plus long identifiant existant dont l'adresse demandée soit
le prolongement**, coupé sur un tiret : les trois raccourcies retrouvent
leur entrée, et les vingt et une autres retrouvent au moins l'article ou
le chapitre qui les portait — `#verbo-la-tero-movas` mène à VERBO,
`#prepozicioni-de-lua-nasko-il-sempre-montris-extrema` à l'article `De`.
Vérifié dans le navigateur sur les cinq cas, plus l'ancienne
`#pronunco-dil-vokali-e`, qui continue de trouver `…-e-o` par l'autre
repli.

**Vérifié par capture**, en clair et en sombre, à 1400 et 390 px :
PUNTIZADO porte ses dix-sept entrées, PREPOZICIONI n'en a plus une seule
qui soit une phrase, VERBO range son paradigme dans l'ordre du texte,
KONJUGO-SISTEMO reste vide, le tiroir « Materio » du téléphone déplie les
dix-sept entrées sous le lien du chapitre, et le surlignage du volet suit
le clic (`Streko`, `Cito-hoketi`, `Apostrofo`). La page pèse 1 206 ko,
porte 852 identifiants sans doublon, et deux exécutions rendent le même
md5.

---

## Quatrième perte, et la première où la sauvegarde venait du commanditaire

Le conteneur a perdu `outils/html.py`, `index.html`, `.nojekyll`,
`outils/etoile.py`, les macros de renvoi du préambule et le `-jobname` de
`komp.mk`. La transcription LaTeX, elle, a tenu.

Aucune copie n'était joignable : le pont vers le disque du commanditaire
était coupé depuis plusieurs lots, et les dépôts avaient donc échoué en
silence. **C'est le commanditaire qui a renvoyé l'archive**, depuis les
fichiers que la conversation lui avait livrés.

Ce qu'il a fallu reprendre à la main après la restauration, l'archive
étant antérieure de quelques minutes à deux correctifs :

- la correction du folio 82 (`Ultre` seul en gras) ;
- les trois macros de renvoi du Tabelo, absentes du préambule restauré ;
- `\VUindexEcart`, employé deux fois et défini nulle part — la même
  incohérence qu'à la troisième perte, et le même symptôme :
  « Undefined control sequence » sur un fichier qui *semblait* complet.

État vérifié : 236 pages, 256 renvois dans le Tabelo, aucune erreur de
compilation ; page de lecture régénérée à 1 179 ko, `Introdukto`,
« Chefa vorti », « en la tota libro » et la mesure de l'en-tête tous
présents.

**Reste perdu** : `outils/etoile.py`, le relevé des douze sommets de
l'étoile. Le résultat qu'il a produit — la vignette redressée — est dans
`ornamenti/`, mais l'outil qui permettrait de refaire la mesure est à
réécrire.

**La leçon, quatre fois payée** : une sauvegarde qui échoue en silence
n'est pas une sauvegarde. Le dépôt sur le disque du commanditaire doit
être *vérifié* à chaque lot, et son échec traité comme un incident, non
comme une gêne à mentionner en fin de réponse.

### L'astérisme se pose à son blanc, non là où il est déclaré

Au folio 207 l'astérisme paraissait entre `c)` et `d)`, alors que le
fac-similé le pose bien plus bas, au-dessus de « On dicis… ». La cause
est celle qui court dans tout ce volume : **un élément posé à une
ordonnée absolue est déclaré en tête de page**, et l'extracteur le
prenait là où il est écrit.

La règle du volume dit où le remettre : un élément de hauteur nulle
**n'ouvre pas son propre blanc**, il lui faut un `\VUsaut` correspondant
dans le flux. C'est donc à ce saut-là qu'il appartient. L'astérisme est
mis en attente et posé au premier `\VUsaut` d'au moins 5 mm de la même
page ; s'il n'en paraît aucun, un filet de sécurité le pose avant la
page suivante — mieux vaut mal placé que perdu.

**Un piège d'ordre de dispatch a coûté un essai** : la branche ajoutée
était placée après le tableau des macros muettes, qui avale `\VUsaut`.
Elle n'était donc jamais atteinte, et l'astérisme partait sur le filet de
sécurité, en tête de page. Déplacée avant ce tableau, elle fonctionne.

Les trois astérismes tombent maintenant devant « Nun ni videz… »
(folio 186), « On dicis… » (207) et « Pro quo ne… » (212).

### Les deux points restés ouverts

**Les anciennes adresses d'ancre résolvent de nouveau.** Six avaient
changé le jour où la détection des chefa vorti a été corrigée, et un lien
copié avant ce jour-là ne trouvait plus sa cible : la page s'ouvrait en
tête, sans rien dire. Plutôt que de figer une table des anciennes
adresses — qui vieillirait à son tour et serait à tenir à chaque
correction — la cible se cherche par **parenté** : l'ancre allongée d'un
membre (`…-e` → `…-e-o`), ou le même nom à un suffixe de rang près. Ce
qui n'a pas de parent laisse la page où elle est, comme avant. Vérifié
sur les trois adresses connues et sur une adresse inventée.

**Les notes recollées sans espace étaient deux.** Le générateur les
compte désormais et l'affiche à chaque exécution : « notes recollées avec
espace — 2 ». C'était la réponse manquante à la question posée avec
« sempreplu ». Le chiffre est petit, mais il n'était pas connu ; il l'est
maintenant à chaque régénération, et une remontée signalerait une
régression.

### `outils/etoile.py`, réécrit — et une réserve sur sa seconde voie

L'outil perdu est réécrit. Il relève les **douze sommets** de l'étoile —
six pointes, six creux —, affine chacun par interpolation parabolique sur
le profil radial du contour, puis en prend la moyenne circulaire à
l'harmonique 12, où les douze contribuent à parts égales. Le préambule du
fichier raconte les trois essais qui ont mené à cette méthode, dont les
deux ratés : la mesure sur les lettres du centre, qui ne mesurait que son
bruit, et la rotation appliquée dans le mauvais sens faute d'avoir
vérifié le résultat.

Il offre pour cela `--essai <angle>` : on pose la rotation, on remesure,
et si l'écart a grandi le signe est faux. C'est la leçon du deuxième
raté, transformée en commande.

**Réserve, et elle compte.** L'outil a deux voies d'entrée, et **une
seule est fiable** :

- sur le **scan** (`--scan`, `--essai`), il est cohérent : +1,101 degré
  au brut, −0,149 après rotation de −1,101 ;
- sur le **cliché détouré**, il a rendu +13,8 degrés sur une vignette que
  la voie du scan donne droite. Le masque circulaire rogne
  vraisemblablement la pointe des branches, ce qui déstabilise le choix
  des six extrêmes.

**Ne pas se fier à la lecture du cliché tant que ce point n'est pas
repris.** La voie du scan, elle, a servi à refaire le redressement.

La restauration avait d'ailleurs ramené la vignette **d'origine**, non
redressée : le travail de redressement avait été perdu avec le reste et a
dû être refait.

### Le redressement des clichés avait été perdu, lui aussi

La restauration avait ramené les clichés **d'origine**, non redressés, et
rien ne le signalait : une planche penchée d'un degré a l'air normale
tant qu'on ne la mesure pas. Il a fallu que le commanditaire s'en doute.

Refaits, tous deux par la voie du scan :

| cliché | inclinaison mesurée | après |
|---|---|---|
| portrait (feuillet 7) | −0,760° | +0,134 / −0,059 sur les deux bords |
| vignette (feuillet 3) | +1,101° | −0,149° |

Le fleuron du folio 232, lui, était droit et l'est resté (209 × 25 px,
inchangé).

**Contrôle rapide après toute restauration** : les tailles suffisent à
dire si le redressement est là. Portrait redressé 724 × 1066 px, non
redressé 726 × 1071 ; vignette redressée 256 × 251, d'origine 241 × 249.
Une taille est plus vite lue qu'un angle.

### `outils/temoins.py` — la liste de témoins, enfin écrite

Cinq pertes de conteneur ont montré que **`git log` ne prouve rien** : à
la dernière, l'historique était cohérent et les fichiers ne l'étaient
pas. Ce qui détecte la panne, c'est de chercher, pour chaque correctif,
une chaîne qui ne peut se trouver que s'il est en place.

L'outil vérifie **34 témoins** : trente chaînes caractéristiques, les
trois tailles de cliché — qui disent d'un coup d'œil si le redressement
est là — et le nombre de pages du PDF. Il sort en erreur si l'un manque.

    python3 outils/temoins.py

Il a immédiatement trouvé **six régressions** que rien d'autre ne
signalait, et que le volume compilait sans se plaindre : le titre du
folio 3 et `PUNTIZADO` revenus à leur composition trop large, les blancs
des folios 21 et 122, et — celle que le commanditaire avait vue — le
groupe `APENDICI` des signets, avec le renvoi du Tabelo à la mauvaise
page.

**À passer après chaque restauration, et avant chaque livraison.** Il
coûte une seconde. Quand un correctif s'ajoute, son témoin s'ajoute avec
lui : c'est la seule discipline qui ait résisté à ces cinq pertes.

## L'accolade fermante du folio 31

Signalée sur iPad : « la petite accolade qui devrait relier *minim* et
*maxim* à *de o ek* ne relie finalement que *maxim*, et le positionnement
de *de o ek* est un peu difficile à lire ». Les deux défauts tiennent au
même oubli, et le second existait aussi en colonnes.

### Ce que le relevé disait déjà

Le fac-similé porte quatre accolades au folio 31. Trois ouvrent à droite,
la quatrième ferme à gauche :

| accolade | abscisse | hauteur | décalage | rangs |
| --- | --- | --- | --- | --- |
| Komparativo | 37,68 mm | 27,2 pt | +1,23 pt | 0 – 2 |
| relatanta | 36,83 mm | 15,7 pt | −3,71 pt | 3 – 4 |
| Superlativo | 19,39 mm | 17,4 pt | −3,71 pt | 4 – 5 |
| **de o ek** | **77,30 mm** | **16,6 pt** | **−6,48 pt** | **3 – 4** |

16,6 pt valent 1,66 interligne, donc **deux rangs** — la mesure disait
depuis toujours que cette accolade couvre *maxim* **et** *minim*. Ce qui
manquait n'était pas la mesure : c'était sa lecture. `groupes()` ne
construisait de groupe que pour `\VUaccolade` et `\VUaccoladeH` ;
`\VUaccoladeD` ne tombait dans aucun cas et restait une accolade **en
ligne**, haute d'un rang, posée contre le seul terme de son propre rang.

### La règle, et pourquoi elle est symétrique

Une ouvrante nomme à **gauche** ce qu'elle rassemble à droite ; une
fermante fait l'inverse. C'est la même pièce retournée, et `fermantes()`
la lit comme telle : portée par `etendue()`, titre au plus proche voisin
**de droite**, membres à **gauche** du trait.

Restait à la placer dans l'arbre. Les rangs 3 – 4 sont exactement ceux du
groupe « relatanta » ; deux boîtes emboîtées auraient dit ce qu'une seule
dit mieux, et le fac-similé ne montre pas deux bandes gigognes mais **une**
bande de deux rangs, prise entre une ouvrante à gauche et une fermante à
droite. Quand une fermante couvre exactement un groupe, elle se pose donc
**au bout de celui-ci** plutôt que par-dessus. Le cas général — une
fermante qui couvre plusieurs groupes, ou aucun — garde son propre étage
(`.gr.gd`, membres puis accolade puis titre) ; il ne se présente nulle
part dans ce volume et n'est vérifié que par deux essais montés à la main.

### Le demi-interligne, en colonnes aussi

`\VUdecale{-4,82 pt}` abaisse « de o ek » d'un **demi-interligne** : le
fac-similé le pose à mi-hauteur entre deux rangs, en face de la pointe de
son accolade. La page de lecture ignorait ce nombre depuis toujours, et
le nom retombait sur le rang de « maxim » — un demi-interligne trop haut,
d'où le « difficile à lire ». En colonnes une case ne peut pas flotter :
elle prend donc les **deux rangs** qu'elle chevauche et s'y centre
(`rowspan`, `td.mez`), ce qui la remet en face de la pointe. La règle vaut
pour toute case ainsi décalée : « Superlativo », qui a le même défaut au
même endroit, est corrigé du même coup.

### Ce que la place a coûté

Un étage de plus, c'est quatre intervalles de plus, et le tableau du
folio 31 est le plus profond du volume. Trois réglages en découlent, tous
mesurés plutôt que devinés :

* **une case de tableau ne se brise pas** (`.gr-m{white-space:nowrap}`,
  et un bloc de membres qui ne descend pas sous `min-content`) — sans
  quoi « Supereso maxim » se coupait en deux quand « infreso minim »,
  d'un cheveu plus court, tenait, ce qui ne veut plus rien dire ;
* **les groupes emboîtés resserrent leurs intervalles** (7 px → 4 px) ;
* sous 420 px, corps et intervalles se resserrent encore, et ce qui
  dépasse malgré tout **défile** au lieu d'être coupé.

Balayage de 360 à 1 366 px : **plus rien ne dépasse à aucune largeur**,
alors que le « k » de « de o ek » sortait du volet de 4 px à 390 et à
950 px — la largeur même de l'iPad d'où venait le signalement.

### Un effet de bord, corrigé au passage

Ce qui, sur un rang, tombe à gauche d'un groupe sans lui appartenir — le
numéro « 28. » — se reconnaissait en le comparant à l'abscisse de
l'**accolade**. C'était juste tant que toutes ouvraient à droite : le
titre était alors la pièce la plus à gauche. Une fermante range ses
membres à gauche de son trait ; les mesurer contre lui les mettait
dehors, puis dedans — donc **deux fois**. `bord()` compare désormais à
l'abscisse la plus à gauche que le groupe occupe réellement. Le folio 31
en sort **identique à l'octet près** ; ce sont les deux essais montés à
la main qui montraient le doublon.

### Contrôle

Le seul bloc du volume qui change est le tableau du folio 31 : 22
fragments, dont deux cases de la version en colonnes. Cinq témoins
s'ajoutent (44 en tout).

## Les deux schémas du folio 220, centrés sur la justification

Demandé : que le « dots table » soit centré sur la page HTML. Il l'était
déjà dans le volume — mais pour une raison qui ne se transporte pas
telle quelle.

### Ce que le scan dit

Relevé sur `scan/r0224.png`, bloc de texte x 41 – 1123, justification
1082 px :

| bande | marge gauche | marge droite | écart |
| --- | --- | --- | --- |
| schéma à points | 449 px (41,5 %) | 458 px (42,3 %) | 9 px |
| « Ludovikus » | 449 px (41,5 %) | 450 px (41,6 %) | 1 px |
| accolade horizontale | 270 px (25,0 %) | 274 px (25,3 %) | 4 px |
| *(ligne de texte pleine)* | 0 px | 1 px | 1 px |

Les deux schémas sont donc centrés, à un pixel près pour l'arbre, à neuf
sur 1 082 pour les points. Le tableau du folio 31, lui, ne l'est pas :
ses marges sont nulles, il **remplit** la mesure. La différence est
mesurable, et c'est elle qui décide — non l'allure.

### Pourquoi le volume n'avait rien à corriger

Dans le volume les abscisses sont **absolues** : `\VUcase{38,10 mm}` pose
le premier point à 38,10 mm du bord du bloc, et comme la mesure fait
91,69 mm le centrage en découle. Rien à faire, donc, du côté du PDF.

Sur la page de lecture la colonne n'a **pas** la largeur du volume : elle
varie de 324 à 692 px selon l'appareil. Un retrait de 38,10 mm converti
en pourcentage y donnerait n'importe quoi, et le retrait fixe de 1 em des
deux rendus collait les schémas à gauche. **Ce qui se transporte d'une
mesure à l'autre, c'est le rapport — ici la symétrie**, non l'écart au
bord.

### La marque

`\VUtabloCentrita` précède les rangs. Elle ne compose rien — elle est
définie comme vide, et le volume sort **identique** (236 pages, 0 erreur).
Elle n'existe que pour dire à la page de lecture ce que la mesure du
fac-similé énonce. Elle se pose d'après le scan, jamais d'après l'œil :
marges gauche et droite égales, et **toutes deux notables** — sans cette
seconde condition, un bloc qui remplit la mesure (marges nulles, donc
égales) serait déclaré centré, et le folio 31 aurait basculé avec.

Le rendu suit les deux sorties, colonnes et groupes : à 390, 950 et
1 500 px, les deux schémas ont désormais **exactement** la même marge de
part et d'autre. Le seul changement dans le corps de la page est
l'ajout de deux `<div class="centrita">` ; les 1 726 autres blocs sont
identiques à l'octet près.

### Livraison

À partir d'ici l'archive est un **ZIP**, et `gramatiko.pdf` s'y trouve à
la racine. `outils/arkivo.py` la fabrique, pour que le format ne dépende
pas de ce dont je me souviens :

    python3 outils/arkivo.py        # verifie les temoins, puis ecrit le ZIP

## L'astérisque nue est une marque de note

Signalé : l'astérisque après « REGULI DI DERIVADO » devrait ouvrir la
note qui lui répond. Elle n'ouvrait rien — et la note, elle, avait
disparu dans une autre.

### Deux façons d'appeler une note, dont une seule était lue

Le volume marque ses notes de trois manières, et le relevé les
transcrit telles quelles :

| marque | feuillets | lue |
| --- | --- | --- |
| `(1)`, `(2)`, … | partout | oui |
| `(*)` | 166, 191, 208 | oui |
| `*` **nue** | 74, 122 | **non** |

`note()` ne reconnaissait qu'une marque entre parenthèses. Un alinéa
sans marque reconnue est, par construction, la **suite de la note
précédente** : c'est ce qui recolle les notes qui débordent d'une page
sur l'autre. L'alinéa `*Bibliografio.` tombait donc dans cette règle et
se soudait à la note (2) du feuillet 121, à la fin de laquelle on le
retrouvait. N'existant pas comme note, il n'avait pas d'identifiant, et
l'astérisque du titre n'avait rien à appeler.

Le feuillet 74 avait le même défaut, non signalé : sa note (2) faisait
1 399 signes au lieu de 463, ayant avalé la note à l'astérisque qui la
suit.

### Ce qu'il ne fallait pas casser

Chercher l'appel d'une note « astérisque » sous la forme `*` aurait
détruit les trois notes `(*)` des feuillets 166, 191 et 208, dont
l'appel porte ses parenthèses. **L'appel se cherche donc sous la forme
même que le fac-similé emploie**, retenue avec la note (`apel`) au
moment où on la lit — non reconstruite à partir de son numéro.

Le volume porte par ailleurs cinq astérisques qui **ne sont pas** des
appels, et qu'il fallait laisser en repos :

* feuillet 65 — `« on » * never`, l'astérisque du linguiste, qui marque
  une forme fautive ;
* feuillet 121 — `Ni nomizas * morfemo`, de même ;
* feuillet 134 — `*equi-.` et `*ko-.`, deux appels **auxquels ne répond
  aucune note** : coquille de l'original, déjà relevée et conservée ;
* feuillet 225 — `steleti (*) o kruci (†)`, où le texte *parle* des
  astérisques au lieu d'en porter une.

Aucune ne devient un lien : la recherche n'a lieu que pour une note
effectivement présente au pied de **cette** page, et aucune de ces
pages n'en porte à l'astérisque. Vérifié une à une.

### Contrôle

Les notes passent de 408 à 410, et le recollage abusif d'un alinéa
disparaît (2 → 1). Les cinq notes à l'astérisque ont chacune exactement
un appel, les trois `(*)` ayant gardé leurs parenthèses. Le corps de la
page change en quinze fragments, tous aux feuillets 74, 121 et 122.
Deux témoins s'ajoutent (49 en tout).

## L'appel posé avant la tête cachait la vedette (folio 130)

Demandé : que `*equi-` et `*ko-` soient des « chefa vorti » au chapitre
PREFIXI TEKNIKALA. Le chapitre n'en portait qu'une, `mono-`.

### Pourquoi deux des trois manquaient

`vedette()` lit la tête d'un alinéa après avoir sauté ce qui n'est pas
elle : le renvoi de folio, puis le numéro d'alinéa. Ce qui suit doit
être la tête détachée — gras, italique ou petites capitales. Au folio
130 les deux alinéas s'ouvrent ainsi :

    130 *<b>equi-.</b> — Ol signifikas egala…
    130 *<b>ko-.</b>   — Ol renkontresas en kosinuso…

L'astérisque tombe **entre** le renvoi de folio et le gras. La tête ne
s'y trouvait donc pas là où on la cherchait, et l'alinéa passait pour
du texte courant. `mono-`, qui n'en porte pas, était lu sans peine —
d'où une entrée au lieu de trois.

Cette astérisque est un appel de note **auquel ne répond aucune note** :
c'est la coquille de l'original, relevée de longue date au feuillet 134
et conservée. Elle reste donc visible dans le texte ; elle cesse
seulement d'empêcher la lecture de la tête.

### Que le volume nomme lui-même les trois

Ce n'est pas une appréciation : l'entrée du TABELO l'écrit,

    Prefixi teknikala (equi-, ko-, mono-) . . . 130

et les trois alinéas ont exactement la même facture — un préfixe en
gras, suivi du tiret de définition et de la glose. Les traiter
autrement revenait à laisser une marque typographique décider à la
place de la structure, ce que la règle des « chefa vorti » a
précisément pour objet d'éviter.

### Portée

`APEL_TETE` saute un appel — asterisque nue, ou appel déjà transformé en
lien — de part et d'autre du numéro d'alinéa. Les vedettes passent de
384 à 386 : **exactement les deux attendues**, dans l'ordre du TABELO,
aucun autre chapitre du volume ne bougeant. Le corps de la page change
en vingt fragments, tous dans ces deux alinéas. Un témoin s'ajoute
(50 en tout).

## L'accolade fermante rejetée contre le bord, et le balayage des vedettes

### 1. Aucun autre chapitre n'a le défaut du folio 130

Le défaut n'était pas « une vedette manquante » mais une classe précise :
**la tête détachée précédée d'un appel de note**. Balayage du volume —
pour chaque alinéa, ce qui sépare le renvoi de folio (et le numéro) de
la première tête en gras, italique ou petites capitales :

* **150 alinéas** ont quelque chose devant leur tête ; dans tous les cas
  sauf deux, ce quelque chose est **du texte** — « La », « L' », « On
  uzas », « Ni vidis »… Ce sont des phrases ordinaires contenant un mot
  en italique, non des vedettes. Élargir la règle pour les prendre
  fabriquerait des vedettes fausses par centaines : « La *demonstrativ
  adjektivi*… » n'est pas une entrée, c'est une phrase.
* **2 alinéas** ont devant leur tête un préfixe qui ne contient **aucune
  lettre** — un appel seul : `*equi-` et `*ko-`, au folio 130, déjà
  corrigés.

Le volume n'en porte pas d'autre. Le critère est reproductible : un
préfixe fait uniquement d'un appel (astérisque, croix, appel déjà mis en
lien, numéro entre parenthèses).

### 2. L'accolade fermante était rejetée contre le bord droit

`.gr-l` — le bloc des membres — portait `flex:1 1 auto`, donc il
**s'étirait** jusqu'au bord du volet. L'accolade fermante et « de o ek »,
placés après lui, s'en trouvaient poussés tout à droite : à 1 150 px,
« de o ek » se retrouvait à une demi-colonne de « maxim », alors que le
fac-similé les sépare de **3,3 mm sur 92** — un voisinage, non un
alignement à droite.

Pourquoi les vérifications précédentes ne l'avaient pas vu : le rendu en
groupes n'avait été regardé qu'à 390 et 950 px, deux largeurs où le volet
est **exactement** aussi large que le tableau. Sans jeu à distribuer,
l'étirement ne produit rien. Il fallait une largeur **intermédiaire**
pour que le défaut paraisse — et c'est désormais la leçon retenue pour
tout ce qui touche à ces deux rendus : mesurer aussi entre les bornes,
non seulement aux bornes.

Le groupe qui porte une fermante à son bout reçoit la classe `gf`, et son
bloc de membres ne s'étire plus. L'accolade suit le dernier membre à
1–3 px près, à **toutes** les largeurs de 360 à 1 200 px, et rien ne
déborde. Un seul fragment change dans le corps de la page : une classe.
Un témoin s'ajoute (51 en tout).

## La casse des « chefa vorti » : deux classes d'entrées, une casse pour chacune

Le volet de droite rangeait côte à côte les deux casses du même volume :
`B, c, d, f, g, h…` pour les consonnes, `Interne` suivi de `extere,
supre, infre, avane…` pour les adverbes de lieu. Sur 386 vedettes, **235
portaient une capitale**, 90 une minuscule, 61 commençaient par un tiret
ou une parenthèse (`-ul`, `-ez`, `O(d)… o(d)`).

### 1. Le mot cité : la capitale du fac-similé n'est pas la sienne

Elle est celle de l'**alinéa**. Le volume compose ses entrées au fil du
texte : celle qui ouvre un alinéa prend la capitale de phrase, celles qui
suivent dans le même alinéa gardent leur minuscule. Le mot, lui, n'a pas
changé. Trois preuves prises au relevé :

| ce qu'on lit au volet | ce que fait le fac-similé |
| --- | --- |
| `B`, puis `c`, `d`, `f`, `g`… | folio 12 : l'article de la première consonne est **numéroté** (« 3. — **B** = *b* en l'Italiana »), les vingt-et-un autres ne le sont pas |
| `Interne`, puis `extere`, `supre`, `infre`… | folios 62-63 : **une seule énumération**, une capitale pour onze minuscules — `Interne` ouvre son alinéa, les onze autres suivent le leur |
| `des-` **et** `Des-` | folios 124 et 125 : **le même morphème, deux fois, dans les deux casses**. Rien ne les distingue que la place dans l'alinéa |

Ces entrées passent donc à la casse du mot, **mot par mot** — `Seko di la
Vorti` n'aurait rien gagné à garder la capitale de son milieu —, **sauf
le nom propre** : `NOMI_PROPRA = {Europa, Afrika, Amerika, Azia, Usa}`.

La liste ne se juge pas mot à mot, elle se contrôle sur le volume
entier : des 235 vedettes capitalisées, **18 seulement ne sont jamais
attestées en minuscule ailleurs dans le texte** ; et sur ces 18, **16
sont des mots communs dont l'unique emploi du volume est la vedette
elle-même** — `Tarde`, `Posmorge`, `Ulube`, `Irgequale`, `Konsente`,
`Puntaro`, `Klamo-punto`… Restent `Europa, Afrika, Amerika, Azia` (folio
25) et `Usa` (folio 26). Le contrôle est rejouable : recomposer le volume
et recompter suffit à savoir si la liste doit s'allonger.

### 2. Le titre de rubrique : il porte la capitale, et il la garde

`Punto`, `Komo`, `Bi-punto` (PUNTIZADO), `Indikativo prezenta` et le
paradigme de VERBO, `Adverbi di quanteso`, `Prepozicioni kun verbi`,
`Direta questioni`, `Remarki` : ces entrées ne **citent** rien, elles
**nomment** ce dont l'article traite, en métalangue. Un titre porte la
capitale. **44 vedettes** sont de cette classe.

**Ce qui sépare les deux classes, c'est la graisse.** Le volume réserve
le gras aux formes de l'ido — c'est déjà ce que dit la règle 5 de
`vedette()`, à laquelle les entrées en italique doivent une marque de
définition pour être lues — et compose en **italique** ou en **petites
capitales** ce qu'il ne cite pas mais nomme. Les **38 entrées ainsi
composées sont toutes des titres, sans exception**. `vedette()` rend donc
un troisième rang, la graisse de la tête, et `casse_vedette()` s'y règle.

**Ce que la règle ne lit pas, et qu'on nomme plutôt que de le taire** :
**six titres que le fac-similé compose en gras**, à la place et sous la
forme exactes d'un mot cité — `Radiki. — Li esas verbala o nomala` ne se
distingue en rien de `anti. — Ta prefixo esis l'objekto di la decido`.
Aucune marque mécanique ne les sépare ; ils sont donc nommés un par un
dans `RUBRIKI_GRASA` : `La plaso dil komplemento di irga prepoziciono`,
`Radiki.`, `Dezinenci.`, `Konsequo.`, `Praktikal moyeno.`, `Konsequi.`

**Un titre reçoit sa capitale même là où le fac-similé ne la lui donne
pas.** Le folio 48 écrit `antea pasinto, antea futuro, antea
kondicionalo, antea volitivo` en bas de casse, et le folio 49 reprend les
quatre mêmes titres en capitale : c'est encore la place dans l'alinéa qui
décide. Le volet ne peut pas faire dépendre une entrée de cet accident,
ni afficher deux fois le même titre de deux façons — il lit `Antea
pasinto` aux deux folios.

### Ce qui ne bouge pas : les adresses et le texte

* **Les 856 ancres sont identiques, une à une.** `ardoise()` passait déjà
  tout en minuscules : `#pronunco-dil-konsonanti-e-digrami-b` était déjà
  ce qu'il est. Aucun lien déposé, aucun signet, aucun renvoi ne change —
  ce qui est la raison pour laquelle ce correctif pouvait être fait tard.
* **Le corps de la page est octet pour octet le même.** La lettre du
  fac-similé n'est jamais corrigée, capitale d'alinéa comprise. Ne
  changent que les **197 intitulés du volet** (et leurs infobulles) et
  les **197 libellés `aria-label`** du bouton en chaîne, qui nomment
  l'entrée à copier. Le diff de `index.html` ne contient rien d'autre,
  vérifié balise par balise.

Après correctif, **46 vedettes portent une capitale** : les 44 titres de
rubrique, et les deux entrées de noms propres.

Quatre témoins s'ajoutent — la règle, la graisse rendue par `vedette()`,
la liste des noms propres, celle des six titres composés en gras —,
**55 en tout**.

---

## Le bouton de retour

La page porte, dans le coin inférieur gauche, l'emblème azur en petit : un
lien vers `ido.help`, la porte des trois livres. Il tient en deux lignes,
et **son apparence n'est pas ici** :

```html
<link rel="stylesheet" href="/pordo.css">
<a class="ido-pordo" href="/">Ido</a>
```

`pordo.css` et `emblemo.svg` sont servis depuis la racine du site — le
dépôt `gphmorin.github.io` —, et les trois livres les partagent. C'est ce
qui garantit que le bouton est identique sur les trois, et que le retoucher
se fait à un seul endroit. Le mot « Ido » est dans le lien et non dans la
feuille : si celle-ci ne se charge pas, il reste un lien lisible en fin de
document au lieu d'un carré vide.

---

## Folios 82 and 98: two notes chained again, and a volume that no longer compiled

**Reported from the PDF: on folio 98 the first note is stretched across the
line and the second opens without an indent.** It is the fault this journal
names at folios 59–63, 74, 93, 101, 104 and 106: note (1) chained to note
(2) by a `\nl`, so the short last line of (1) was justified by force and
(2) became a continuation line. Searched for in the whole transcription — a
note opening `(n)` whose previous line is not blank — it is on two pages
and no others: folio 98, and folio 82, where it had not been reported.

**Settled on the survey, not on the strip.** The scan is not here; the
inventory `tools/inv_81_120.json` is. Its last bands give, for note (1) and
note (2), where the line starts and how far it reaches across the measure:

| | facsimile: (1) reaches | (2) indent | PDF now: (1) reaches | (2) indent | PDF before: (1) reaches | (2) indent |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| folio 98 (leaf 102) | 0.606 | +40 px | 0.609 | +32 px | 0.992 | +1 px |
| folio 82 (leaf 86)  | 0.868 | +36 px | 0.880 | +31 px | 0.997 | +0 px |

(Facsimile in pixels of the scan, PDF in pixels at 200 dpi: the indents
compare within a column, not across.)

Note (1) ends short and note (2) opens indented on both leaves: two
paragraphs. The blank line restores them and moves nothing else — `\VUnotes`
sets `\parskip` to 0, so no line of either page shifts.

**Why check 12 did not see them — very probably.** It was written for this
fault and found 101 and 104. But it skips, without a word, any page whose
count of bands differs from the count of composed lines, and both headers
record lines the detection missed: « A LAST LINE NOT DETECTED » at folio
82, « TWO lines not detected » at folio 98. Not verified: it wants the scan.
A check that passes over a page in silence should say so; that is left for
a session that has the scan to run it.

**The reading page had lost them too.** `html.py` takes a paragraph opening
`(n)` as a note, and « (1) … (2) … » was one paragraph: each note (2) was
glued into note (1), had no anchor, and its call pointed at nothing. 410
notes become 412, 857 anchors 859. In the Markdown, folio 98's note on
**op** moves from under § 118 to under § 121, where it is called.

**Rebuilding the PDF showed that it could not be rebuilt.** 23a3d74 moved
`ornamenti/` to `ornaments/` and renamed `portreto-3` and `vinieto-3`; the
four `\includegraphics` kept the old names. From then on `make` stopped on
the first plate, and `gramatiko.pdf` stayed the build of 16 August. The
paths are repointed, with two witnesses so the next rename is caught.
Compiled again on TeX Live 2023 (pdfTeX 1.40.25, the producer recorded in
the old file), **234 of the 236 pages are pixel-identical to the 16 August
build at 100 dpi**; the other two are folios 82 and 98, and they differ in
one band each, the line of note (1).

Check 1 rewrote `tools/hbox.txt`: the same 21 overfull boxes, the same
widths, line numbers moved by the edits since. Two entries it carried are
gone — 33.3 pt and 13.8 pt on the last page, « Ofical organo » and
« Redaktero ». That page is pixel-identical to the 16 August build, and an
overflow of 33 pt is 11 mm of line: the entries described some other
build, not the volume as committed.

The meta description of the page carried « 1230 alinei, 410 noti » by hand;
the first had been false since § 32. Both are now filled from the count
that already gives the subtitle. Its « 49 chapitri » is not: the subtitle
counts 50, the author's portrait opening a section, and 49 — the chapters
of text — is what the description means.

Not run here, for want of the scan: checks 8 to 12, so neither check 11's
seven pages nor check 10's folio 136 has been seen to hold. Check 2 reports
the same failures, line for line, on `main` and on this branch.

---

## Folios 12 and 100: two misreadings of the facsimile

**Reported against the facsimile, and both are the transcription's
misreadings, not the printer's typos.** The rule that the source does not
move protects the 1925 text; it does not protect a misreading of it, and
these two are corrected in `content/10-part1.tex`, where they were made.

**Folio 12, line 3 of the second paragraph: « ma a, e recevas », both
vowels in bold.** It was transcribed « ma **a** e recevas »: the comma lost
and **e** in roman. Read so, **e** is the conjunction, and the sentence —
the voice falls on the first vowel of the diphthong — names one vowel where
it means two, as four words earlier on the same line (« quik pos **a**,
**e** »). The scan is not here, and I did not see the weight. It is
settled on the report, which was made against the printed page itself:
the rule against deciding a weight on the strip is not engaged.

The line is justified and stays one line: its spaces close up, nothing
else on the page moves. Same overfull and underfull boxes as before, 62,
same widths.

**Folio 100: « ∛2 = radiko tria di du ».** It was transcribed
`\VUgras{3/2}`: the long stroke of the radical read as a slash, the index
as a figure beside it. The reading page and the Markdown therefore printed
a fraction, three halves, opposite « radiko tria di du ».

A root is new to the volume, and gets one macro, `\VUracine[index]{radicand}`,
beside the braces in the preamble: the sign comes from the math font, as
theirs does. Two decisions in it:

* **The figures are the text's.** In math mode a digit is Computer Modern
  whatever surrounds it, and the radicand fell out of the narrow bold of
  `\VUgras`. Both figures are set in text mode, in boxes; the index at
  TeX's own ratio for one, `\defaultscriptscriptratio`, 0.5.
* **The root is boxed to null height.** Measured on the composed box:
  9.29 pt above the baseline, 1.11 pt below. The line above goes 2.04 pt
  down, and 9.29 + 2.04 = 11.33 pt does not fit in a pitch of 9.99. Built
  without the box, the line and every line below it on folio 100 came down
  by **2.3 pt** (19 px at 600 dpi, measured by aligning the page against
  the boxed build). Boxed, 9 blank rows at 600 dpi, 1.1 pt, separate the
  sign's rule from the foot of the « e : » above it.

`tools/html.py` reads `\VUracine` as the sign that carries its index —
`∛` for 3, `√` and `∜` for 2 and 4, the index raised before `√` for any
other — so the page and the Markdown print « **∛2** », one character a
reader, a search or a model takes for a cube root.

**Not settled, for want of the scan.** The weight of « ∛2 » is kept as it
was transcribed, bold, though the « 2³ » before it on the line above is
roman: worth enlarging when the scan is at hand. And the sign's shape —
the rule over the radicand, its height — is TeX's, not the facsimile's.
**The weight is settled since: « ∛2 » is bold,** confirmed against the
facsimile by the commissioner after this entry was written. The shape of
the sign is still TeX's.

**What moved, and nothing else.** The PDF, against the build of `main`
(itself pixel-identical to the committed `gramatiko.pdf` on all 236 pages,
TeX Live 2023 from Ubuntu noble, pdfTeX 1.40.25): **234 of 236 pages
pixel-identical at 100 dpi**; pages 14 and 102 differ in one band each,
rows 164–178 and 238–252, the corrected line. Page: 859 anchors, 1231
paragraphs, 412 notes, unchanged. `gramatiko.md` 491,601 → 491,607 bytes:
five for « , **e** », one because « ∛ » is three bytes where « / » was
one. `temi/` and `afixi/` are byte-identical: neither line is in a topic
or an affix. The PDF's text, `pdftotext` with and without `-layout`,
differs from the old build in exactly the two lines. Witnesses 60 → 66:
the two lines, the null height, the ActualText, the sign on the page, and
check 2's reading.

**THE NULL HEIGHT BROKE THE PDF'S TEXT, AND IT TOOK TWO TRIES TO MEND.**
The sign maps to Unicode, « √ », and a sign with no height is filed by
pdftotext in the line ABOVE: « e » went to a line of its own, then
« √ : per plus, minus, … », then the index « 3 » alone, then « 2 =
radiko … ». Copying from the PDF gave that, and check 2 — once it runs
with the scan — would have failed on the line above the root.

* **First try: one ActualText of « ∛2 » around the whole root**
  (`accsupp`, method hex). pdftotext honours it, and gave
  « e∛2: per plus, … » and « = radiko tria di du (1). » A reader of the
  PDF places an ActualText where the first glyph of its span stands, and
  TeX draws the index first, then the sign — both high, the sign's own
  origin at its top. Abandoned.
* **Kept: the radicand drawn first, alone carrying « ∛2 ».** The root is
  composed with an empty radicand of the same size, which draws index,
  sign and rule under an empty ActualText; the « 2 » is laid over its
  place before it, on the baseline. pdftotext then gives « e : per plus,
  … » and « ∛2 = radiko tria di du (1). », and folio 100 is
  **pixel-identical at 600 dpi** to the root drawn in one piece.

`checks.py` reads `\VUracine` as the ActualText reads it, « ∛2 »;
read as an unknown command it gave « 2 », and check 2 would have set the
one against the other.

**Seen on the way, not corrected here: the Markdown flattens superscripts.**
`machine_readable.py` drops `<sup>` and keeps its text, which is harmless
for « 1<sup>ro</sup> » and wrong for the 14 numeric exponents: « 2³ » on
this very line of folio 100 reads « 23 », « bilion (1,000,000²) » reads
« 1,000,0002 », and « 1,000¹¹ » reads « 1,00011 ». It is the same kind of
fault as « 3/2 » — a number the reader of the `.md` cannot recover — and it
wants its own change. **Made since:** see « Exponents in the Markdown, and what the
Markdown leaves out » below.

**Checks.** 1 to 7 give the same output, line for line, on `main` and on
this branch: 237 failures each, all already there — check 2 stops at line 1
of most pages (why, found only on 28 November: see « Check 2 had checked nothing since 25 August »), check 4's one failure is the one documented as correct, and
8 to 12 raise for want of the scan. Check 2 therefore never reached either
line; they were compared directly, with its own `plain_text()`, `_norm()`
and `lines_pdf()`: both read on the PDF exactly as transcribed. 8 to 12
were not run: neither check 11's seven pages nor check 10's folio 136 has
been seen to hold. Check 1 rewrote `tools/hbox.txt`: the same 21 entries,
nine of them further down `content/10-part1.tex` — eight by five lines,
one by eight — by the comments added to the heads of folios 12 and 100.

The container had no TeX. Ubuntu noble's TeX Live 2023 builds the volume
pixel-identical to the committed PDF, but needs `texlive-latex-extra`
besides the base, recommended and font packages: `XCharter.sty` loads
`xstring`.

---

## Exponents in the Markdown, and what the Markdown leaves out

**AN EXPONENT IS NOT A DIGIT OF THE NUMBER.** `as_markdown()` stripped
every tag and kept its text, so `<sup>` lost its raising: « 1,000,000² »
came out « 1,000,0002 », « 1,000¹¹ » « 1,00011 », and « 2³ = du potenco
tria » « 23 = du potenco tria ». Each is another number, readable and
wrong, and nothing in the `.md` says so.

**MEASURED: 193 superscripts on the page, 14 of them numeric, and every one
of the 14 an exponent** — powers of 1,000 and of 1,000,000 at folios 94–95,
and 2³ at folio 100. They are now set in Unicode's superscript digits:
« 1,000,000² », « 1,000²⁰ », « 2³ », right whether the file is read raw or
rendered. `<sup>` kept as HTML was the other way; rendered it is right, but
raw it is markup in the middle of a number, which is what the `.md` exists
to spare its reader.

**The 179 letter superscripts stay flat, as they were.** « 1<sup>ro</sup> »,
« 2<sup>e</sup> », « 3<sup>a</sup> », « 1<sup>ma</sup> » are ordinal
abbreviations, and « 1ro » is how they are typed without the raising.
Unicode's superscript letters are phonetic modifiers, not text, and there
is none for q.

`gramatiko.md` 491,607 → 491,618 bytes: eleven, the width of the seven
exponents it carries (¹ ² ³ take two bytes in UTF-8, ⁰ ⁴ three). Only
`chapitri/nombri.md` changes besides; `temi/` and `afixi/` are
byte-identical, the page and the PDF are not touched. Witnesses 66 → 68:
the table of digits, and « **bilion** (1,000,000²) » in the published
file. Both fail on `main`.

**SEVEN OF THE FOURTEEN ARE NOT IN THE MARKDOWN AT ALL — AND NEITHER IS ANY
TABLE.** `BlockCollector` keeps three kinds of top-level block, `tit`, `p`
and `noto`; everything else on the page is dropped without a word. Counted
on the page as built:

| dropped | blocks | what |
| --- | ---: | --- |
| `rangi` (tables) | 8 | the comparatives (folio 31), **the personal pronouns, singular and plural (folio 32)**, **two tables of the passive conjugation (folio 50)**, the long and short scales of the millions (folio 94), the two diagrams and the address of folios 220–223 |
| `cen` (centred lines) | 13 | signatures, dates, the part titles of the half-titles, « FINO. », « Qua. » and « Pro quo ne havar en la tempi kompozita? » (folios 205, 212) |
| `fer`, `orn`, `fig` | 6 | two signatures set flush right, three asterisms, the portrait's caption |
| `parto` | 4 | the headings of the book's four divisions: the `.md` has chapters and no parts |

[Corrected 5 December 2026. `parto` is the page's own table of contents,
not the book: the half-titles themselves are among the `cen`. And the
count missed a kind: `sub2`, 13 subheadings, « (Apendico 1ma.) » under
each appendix's title, « Derivado per dezinenci ». See « The Markdown
carries what the book sets apart ».]

Each checked against the text of both files, markup stripped: « 1-ma
persono », « esabis amata », « Miliono », « La prezidanto », « Pro quo ne
havar », « Unesma parto » are on the page and nowhere in `gramatiko.md`.
(`avizo` and `kapo` are dropped too, rightly: they are the page's own
notices, not the book.) [Wrong for `avizo`: its text is Beaufront's,
folio 224, « *Hike ni pozas la du prepozicioni* **tra** e **trans**
*omisita* pos til p. 82. », and only the bracket that follows it is the
page's.]

The table of folio 94 is the one that holds the other seven exponents:
« Miliono … 1,000² … 1,000,000 », down to « Quadriliono … 1,000⁵ …
1,000,000⁴ ». And since `temi/` searches the chapters, the passive tables
of folio 50 cannot be in `temi/pasivo.md` either. Not corrected here: how a
table with braces and groups becomes Markdown is a decision of its own,
and it wants its own change. [Made: « The Markdown carries what the book
sets apart ». The passive tables are in `gramatiko.md` now, and still not
in `temi/pasivo.md`: they do not say « pasiv- », which is its term.
[In it since 6 December 2026, its terms the forms « amata », « amita »,
« finita » besides: « The passive's own forms ».]]

---

## The Spanish accents, set by decision

**THE TRANSCRIPTION HAS NO SPANISH ACCENT, AND THAT IS VERY PROBABLY THE
PRINT.** Asked about « *acuatico* Hispana » at folio 12: correct Spanish,
in 1925 as now, is *acuático*. What the page says could not be seen here —
the scan is not in the repository — but the transcription speaks for
itself. It carries no á, í, ó, ú or ñ anywhere, while it keeps every French
accent (é, è, ê, ç: some 250 lines) and the German ä and ü; the one other
Spanish word that wants an accent is unaccented too, « Hispana (*heroina*) »
at folio 158; and it has read « acuatico » since its first commit. An acute
á, í belongs neither to French nor to German, and the printer was in
Luxembourg: the type was most likely not in the case.

**The commissioner decided: set the correct accents.** That touches the
letter, which the first rule of this project forbids in the transcription,
and which `html.py` states it never corrects. So the correction gets a
mark of its own, in the place where it stands:

    \textit{\VUcorrige{acuatico}{acuático}} Hispana

The first argument is the letter of 1925 as transcribed, kept; the
preamble defines `\VUcorrige` to set the second. The page (`html.py`,
TRANSPARENT) and check 2 (`checks.py`, SKIP_THEN_TEXT) read the second, as
the PDF does. **Made to give `#1`, the macro restores the 1925 print**, and
`grep VUcorrige content/` lists every word the edition has corrected.
Writing the accent straight into the transcription was the other way; it
was set aside because it erases the 1925 reading, which is the record this
project exists to keep.

**Every Spanish word the book cites, read.** It cites Spanish under
« Hispana » and under « S. »; each was looked at. Nine words take an
accent:

| folio | as transcribed | set |
| --- | --- | --- |
| 12 | acuatico | acuático |
| 158 | heroina (« Hispana ») | heroína |
| 208 | habras, habias | habrás, habías |
| 209 | amais, habiais, temiais, partiais, partis | amáis, habíais, temíais, partíais, partís |

The Latin *heroina* on the line above the Spanish one is Latin and stays.
*ya*, *haber*, *macho*, *atigrado*, *-ero*, *burgomaestre*, *amabas*,
*amabais* and *temisteis* are correct Spanish as printed.

**Left as printed, and why.** *amaras* (folio 208) and *amarais* (209) are
correct Spanish without an accent — the subjunctive in -ra; only the
future would take one (*amarás*, *amaréis*), and nothing in the passage
says which tense is meant. *habais* and *amesteis* (209) are not Spanish
forms at all — *habéis*, *amasteis* — and that is a wrong vowel, not a
missing accent: outside what was decided. [Ruled corrected 6 December
2026, `\VUcorrige{amesteis}{amasteis}`, `\VUcorrige{habais}{habéis}`: see
« The second typo list ».]

**What moved.** The PDF, against `main`: 232 of 236 pages pixel-identical
at 100 dpi; pages 14, 160, 210 and 211 differ by 10 to 55 pixels each, in
the 3 or 4 rows above the x-height — the accents and nothing else. An
accented letter has the width of its base in XCharter, so no word moves and
the same 62 over- and underfull boxes come out, with the same widths. The
PDF's text differs from `main`'s in exactly the six lines. `gramatiko.md`
491,618 → 491,627 bytes, one per word; `afixi/` 133,039 → 133,040
(« heroína », under `-in-`); `temi/` byte-identical; the page's 859 anchors,
1231 paragraphs and 412 notes unchanged. Witnesses 68 → 73, the five new
ones seen to fail on `main`. Checks 1 to 7: output identical to `main`'s;
check 2 stops before these lines, so the nine were compared with its own
functions, and read the same on both sides but for the hyphen a `\cc` sets.
Checks 8 to 12 not run, for want of the scan.

---

## Folio 157: « igar de facar », and a check at x 10 that was wrong

**THE SURVEY NOTE RECORDED A TYPO OF THE ORIGINAL THAT IS NOT THERE.** The
head of leaf 161 said: « A TYPO OF THE ORIGINAL, kept: « Dicernez do bone
igar do facar. » — the second « do » where the sense calls for « de ».
Checked under magnification at x 10. » Reported against the facsimile:
the page reads « (Dicernez do bone **igar** de **facar.**) » — « de », as
the sense wants, in roman, and only « facar. » in bold. The transcription
had `\VUgras{do facar.}`: **the letter and the weight both misread, on a
line whose letter the survey says it checked at x 10.** The note is
corrected where it is written, keeping what it said.

This is the rule on weight with one more case to its name — a short
roman word between two bold ones reads bold at actual size — but it is
also a warning about this journal's own assertions: « checked » is a
claim, and here it was false. It was only ever written in the leaf's
comment; nothing else in the repository repeated it.

**What moved.** One short line, the last of its paragraph, so nothing is
justified and nothing else moves: 235 of 236 pages pixel-identical at
100 dpi to `main`'s PDF, page 159 differing in one band. Same 62 boxes,
same widths; `tools/hbox.txt` rewritten by check 1 with four entries of
`content/20-part2.tex` four lines further down, by the corrected note.
The PDF's text differs in that one line. « \*\*do facar.\*\* » and « de
\*\*facar.\*\* » have the same length, so `gramatiko.md`, `afixi/` and
`temi/` keep their sizes; `chapitri/sufixi.md` and `afixi/-ig-.md` carry
the new reading. Witnesses 73 → 74. Checks 1 to 7 identical to `main`'s;
the line compared with check 2's own functions reads « de facar.) » on
both sides. Checks 8 to 12 not run, for want of the scan.

## Folio 94: the fourth row of the table

**« 1,000⁵ » STOOD 0.77 MM LEFT OF ITS COLUMN, AND THE 1925 PAGE DOES NOT
PUT IT THERE.** Reported against the PDF: in the table of the long and
short scales, « 1,000⁵ » of the Quadriliono row does not line up with the
« 1,000² », « 1,000³ », « 1,000⁴ » above it. The transcription laid it at
`\VUcase{49.78mm}`, against 50.63, 50.55 and 50.55 for the three others:
0.77 mm, 9 px at the survey's 300 dpi, where the three above agree within
0.08 mm. Its second column, « 1,000,000⁴ » at 69.26 mm, agrees with the
rows above. A misprint of 1925 would be kept; a misreading is not.

**The scan is not here; a second digitisation was.** The commissioner's
Drive holds the book photographed as spreads, `Kompleta Gramatiko-050.png`
being folios 94–95, 1400 × 1049 px. Its scale, 5.93 px/mm, is the 111 px
between the two columns over the 18.71 mm the survey gives them. It is not
the copy the volume was surveyed on; but a letterpress forme sets the same
type in every copy, and what is measured below is the position of one
piece of a row against another piece of the same row.

**Measured by cross-correlating the ink**, not by the first dark column:
for each row, the column profile of « 1,000 » (the exponent left out) and
of « 1,000,000 », each against the Triliono row's, upsampled ×50. The
method shifted a profile by 3 px and returned 3.00 px. Shift to the right,
in px:

| row | « 1,000 » | « 1,000,000 » | first column against the second |
|---|---|---|---|
| Miliono | +0.66 | +0.58 | +0.08 |
| Biliono | +0.12 | +0.12 | 0.00 |
| Triliono | 0 | 0 | 0 |
| Quadriliono | −0.40 | −0.20 | **−0.20** (0.03 mm) |

The first two columns move together, row by row: that is the photograph's
skew, not the setting, and why only the last column is read. In it the
four rows agree within 0.3 px, 0.05 mm. The surveyed 49.78 would read
**−4.57 px** there, and nothing on the page is 4.57 px out.

**Set at 50.55 mm**: the Triliono row's surveyed abscissa, from which the
Quadriliono row's stands 0.03 mm, both with their second column at
69.26. The 0.03 mm is under one pixel of the spread (0.17 mm) and under
the survey's own scatter on rows 1–3 (0.08 mm); it is not carried into the
value. What made the survey read 49.78 is not known: a speck to the left
of the « 1 », joined to the cluster, would do it, but the 300 dpi scan is
needed to see it, and I did not.

**The only one.** Every `\VUcase` of the volume that is not a leader dot,
71 of 116, braces included, held against the median of the cells within
1.5 mm of it and 40 lines of it: on `main`, three stand more than 0.3 mm off. This one;
and « Supereso » / « infreso » of folio 31's second group, 39.79 and
39.71 mm against 41.15 — which are a column of their own, behind their own
brace at 36.83, not a cell out of the first group's.

**What moved, and nothing else.** The PDF, against the build of `main`
(itself pixel-identical to the committed `gramatiko.pdf` on all 236
pages, TeX Live 2023 from Ubuntu noble, pdfTeX 1.40.25): 235 of 236 pages
pixel-identical at 100 dpi; page 96 differs in one band, rows 407–421 and
columns 245–286, the cell. Same 62 boxes, same widths; `tools/hbox.txt`
rewritten by check 1 with two entries eight lines further down, by the
comment at the head of leaf 98. The PDF's text is identical without
`-layout`; with it, the row's spacing alone. `index.html`, `gramatiko.md`,
`chapitri/`, `temi/` and `afixi/` are byte-identical: the page groups a
table's cells into columns, and never showed the shift. Witnesses 74 → 75,
the new one absent on `main`. Checks 1 to 7 identical to `main`'s, 237
failures, all already there; checks 8 to 12 not run, for want of the scan.

## Typos and irregularities ruled on

**THE COMMISSIONER WENT THROUGH EVERY TYPO AND IRREGULARITY THE SURVEY HAD
RECORDED, ONE BY ONE, AND RULED ON EACH.** The rule had been that the 1925
typos stay. It holds still for what was not ruled on; what was ruled on is
now set through `\VUcorrige{as printed}{as set}`, the mechanism the Spanish
accents opened — the 1925 reading stays in the transcription as the first
argument, and making the macro give `#1` prints the volume as it was
printed. README and CLAUDE.md say so where they used to say the opposite.

**What the review found is worth more than the corrections.** Of the 91
« typos » the survey recorded, one in five is not a printer's typo at all —
18 are Ido or the book's own usage, and « special » was a misreading — and
checking them against the scans turned up misreadings of the
transcription itself. (The commit that brought this entry said « a third »
in its title, written before the count; it is one in five.)

### How each item was decided

Every leaf note naming a « TYPO OF THE ORIGINAL, kept », an
« IRREGULARITY » or a « PARTICULARITY » was put to the commissioner with
the line as printed and the choices, folio by folio. Where a claim could be
tested, it was tested before asking: counts over the whole transcription,
and the photographed spreads in the commissioner's Drive
(`Kompleta Gramatiko-NNN.png`, spread N holding folios 2N − 6 and
2N − 5, about 5.9 px/mm), enlarged. The 300 dpi scan is still not here.

| outcome | typos | irregularities | how it is set |
|---|---|---|---|
| ruled: correct | 61 | 23 | `\VUcorrige`, 94 in all (4 in part 1, 90 in part 2) |
| not an error after all | 18 | 10 | text kept; the note corrected, with the evidence |
| ruled: keep as printed | 11 | 30 | nothing; the note stands |
| misreading of the transcription | 8 | 9 | corrected in the transcription itself |

[Two of the 61 typos ruled corrected were misreadings: folio 156's
« scndar » and « Icannes », printed « sendar » and « Ioannes », the
commissioner seeing them whole on the book on 6 December 2026 (« The
second typo list »). Their `\VUcorrige` are gone; nothing set changed.]

Each touched note keeps what the survey said, its « kept » turned into
« as surveyed », and gains a paragraph « RULED 27 November 2026 by the
commissioner » saying what was set, kept, or found not to be an error.

### Not typos: Ido, or the book's own usage

* **Elided adjectives.** Ido drops the final -a of an adjective at will, and
  the book does so everywhere (« gramatikal formo », « kardinal nombri »,
  « verbal formo », « nombral adjektivi »): « ciencal », « matematikal »
  (folio 123), « religial » (152), « Ofical » — which Ido spells with one f,
  as the book does four times — and « Chekoslovakian » (leaf 238).
* **Ido grammar the survey took for slips.** « lon » (184) is the
  accusative of « lo », required because the object comes first: « lo-n
  montras l'Esperantisti ». « solvor » (165) and « esor » (leaf 237) are
  the future infinitive, in a passage that plays on tense. « evar »
  (190) is to be of an age: Couturat's « evas de ta prehistoriala tempi »
  is « dates from ». « dolcacha » (133) is an adjective, glossed as one,
  and used again at folio 144.
* **The book's own spelling, counted.** « direte » 19 times and
  « direkte » never — in Ido « direta » is direct, « direktar » to steer;
  « specala » 32 against 1; « rispektive » 7 against 1; « diciplino » 3
  against 1; « Espisti » three times; a doubled « e. c. » nine times;
  « a ni » 21 and « ad ni » 7; « ka » and « kad », which § 111 teaches as
  one word.
* **Marks the author means.** The asterisks of « *equi- », « *ko- » (130)
  mark entries as on folio 93's interjections, with no note; « 1) ) » and
  the braces « {} » (220) are what the author is showing; the italic of the
  German at 217 covers exactly the words the next sentence asks about.
* **The survey's own errors of fact.** At 174 the second « unclosed »
  quotation closes on folio 175. At 147 « iero » is not the only form
  without its initial hyphen — « ero » and « eiro » lack it too. The table
  of folio 230 follows page order, and « sen- » sits where the ne- article
  discusses it. « L. B. » in plain capitals and « Zamenhof » in roman are
  the book's norm, not exceptions.
* **A missing FINAL hyphen on a cited suffix is the rule, not the
  exception.** The commissioner asked whether the hyphen drops before
  punctuation. Counted over the whole transcription, article headings left
  out: before punctuation 67 without, 6 with; before a space 77 without,
  35 with. The headings alone carry both hyphens consistently.

### Six typos the survey missed

All confirmed on the spreads before being put to the commissioner, all set:
« crucagar » for krucagar (135, in bold, beside kruco, krucago); « to e. »
for the book's « t. e. » (139); « versifar = produktar versi » upright
where every definition is italic (154); and three quotations never closed
(143, 159, 161). The white before the stop of folio 191 is not among them:
the survey had it, as a particularity.

### Seventeen misreadings of the transcription

**« special » eight times, where the page prints « specal ».** Folios 28,
45, 53 twice, 148, 189 twice, 207: each checked on its spread, each the
elided adjective. The survey recorded two of them as typos of the printer.
The transcription's eye had normalised a word the book does not use.

**Weights read roman that the page prints bold** — confirmed by the
commissioner against the printed page, and where the spread could show it,
enlarged and compared WITHIN THE LINE against roman words: « mi- » (131);
« ago » (134), where the italic also stops before it; the examples of 142,
from « sponjatra fungo » to « Saporo dolcatra »; the example lists of 160
(the -ism- and -ist- lists, « -vendisto », « -ifisto », the shu- and flor-
forms, the -ero and -isto forms); the -iz- examples of 162, which the
survey had recorded as a DOUBT and set roman; « kontinue » (163). **This is
the warning of this review: in part 2 the survey's bold and roman are not
to be trusted without enlarging** — the rule on weight, nine first readings
out of nine wrong, has six more pages to its name. A dedicated pass on
weights against the spreads would likely find more.
*(It did, on 71 leaves of both parts: see « Weights checked against the
spreads », below.)*

**Three letters.** Folio 163 opens « Ne konfundez », not « No »; folio 143
reads « IV, 521 », a comma; and folio 180's « Amerika » carries its stress
mark after all — a bold roman capital A before the italic rest, for want of
a circumflexed capital.

### Two things the corrections asked of the composition

**Folio 68.** The space after « dicernebla. » made the note line 1.05 pt
too wide. `\VUserre{0.9}` on that line left 0.81 pt — inside a VUpage the
space is active and elastic, and the factor bites less than computed —
and `\VUserre{0.6}` takes it back entirely, as `\VUserre{0.62}` does at
folio 15. Same 62 boxes as before.

**« ŭ », built and then withdrawn.** Folio 191 was first ruled « ankaŭ »
for the printed « ankaù », in Zamenhof's Esperanto. XCharter has no u with
a breve; LaTeX composes it, and the PDF's text read « anka ŭ », the word
broken in two. One ActualText around `\u{u}`
did not mend it — TeX draws the breve first, and the PDF puts the text
where the first glyph stands, the trap folio 100's root sign fell into. So
the u is set first and alone carries « ŭ », the breve laid over it under an
empty text. Against the composed accent at 600 dpi: the u identical, the
breve 0.89 px (0.04 mm) to the right. `\accent`'s own formula gives the same
offset as centring here (0.2103 pt); laying the breve by it changed
nothing, and the residual — probably pdfTeX drawing an accent in a
letterspaced font — was not pursued below what the eye or the scan
resolves. **Then the commissioner reversed the ruling: « ankaù » stays as
printed, grave accent and all.** [Ruled a third time on 29 November 2026:
« ankau », the u plain. See « Ankau ».] The construction went with it — nothing
left in the volume needs a ŭ — and so did its two witnesses; it is recorded
here for whoever meets the same trap.

**The Markdown.** A bold capital glued to an italic word comes out
`**A***merika*`; the Markdown already carries that shape 19 times
(`**quo***eventis a vu?*`), and CommonMark reads it as meant.

### What moved

The PDF, against the build of `main` (itself pixel-identical to the
committed `gramatiko.pdf`): 236 pages, 170 pixel-identical at 100 dpi, 66
differing in bands at the corrected lines only — the tallest are the
multi-line weights of 142, 160 and 162; nothing moves vertically. Same 62
boxes, same widths; `tools/hbox.txt` rewritten by check 1, its entries
further down by the notes. The PDF's text differs in 75 lines (76 with
`-layout`): the corrections that change letters or punctuation; a change of
weight leaves the text alone. Page: 859 anchors, 1231 paragraphs, 412
notes, unchanged. `gramatiko.md` 491,627 → 491,882 bytes, `temi/` 171,550
→ 171,572, `afixi/` 133,040 → 133,238; 1692 blocks, unchanged. Leaves 237
and 238, the advertisements, are not on the page: their corrections are in
the PDF only. Witnesses 75 → 88, the thirteen new ones each absent on
`main`. Checks 1 to 7 identical to `main`'s, 237 failures, all already
there — one of them now quotes « Ne konfundez » as transcribed. Checks 8 to
12 not run, for want of the scan.

## Foreign words misformed in the print

**THE COMMISSIONER HAD HEARD THAT SOME FOREIGN WORDS ARE MISFORMED, SPANISH
AMONG THEM. THEY ARE — AND ALL OF THEM IN THE 1925 PRINT, NOT IN THE
TRANSCRIPTION.** The Spanish accents of folios 12, 158, 208 and 209 had
been set before (« The Spanish accents, set by decision »); this pass
looked at every word cited under a language mark — S., I., Por., D., E.,
F., Hispana, Italiana… — some 380 lines, and checked each suspect on the
photographed spreads before putting it to the commissioner.

| folio | language | as printed | set |
|---|---|---|---|
| 52 | French (a title) | Grammarie Complète | Grammaire Complète |
| 60 | Portuguese | ja | já |
| 64 | Spanish | tambien | también |
| 66 | Spanish | de bune gana | de buena gana |
| 66 | Italian | si (yes) | sì |
| 67 | Spanish | quiza | quizá |
| 71 | Spanish | alreador | alrededor |
| 82 | Spanish | por encima de sobre | por encima de, sobre |
| 88 | Spanish | per consiguiente | por consiguiente |
| 88 | Italian | diffati | difatti |
| 89 | Italian | pero | però |
| 90 | Spanish | come si | como si |
| 93 | Italian, under S. | orsu | orsù, left where the author put it [moved to I. on 3 December: « Orsù among the Italian »] |

All thirteen are set by `\VUcorrige`, the 1925 reading the first argument;
each leaf carries a RULED note.

**Not errors, kept.** The Italian graves of 1925 typography — « perchè »,
« benchè », « purchè », « nè... nè » — where modern Italian writes an
acute; the Spanish « ó, ú » and « y, é », accented by the rules of the
time; « Köbenhavn ». And three suspicions that the spreads cleared: the
stop of « S. *ó, ú.* » (89) is there; « *de boa vontade* » is good
Portuguese; « actos », « à 'tush » (185) is the author's own transcription
of the sound.

**What moved.** Against the previous commit of this branch: 11 pages
differ, each in one or two line-high bands at the corrected words —
« buena » and « alrededor » are a letter longer, the comma of folio 82 a
little more, and the lines took it in their spaces. Same 62 boxes.
`gramatiko.md` 491,882 → 491,891 bytes; `temi/` and `afixi/` unchanged in
size; anchors, paragraphs, notes, blocks unchanged. Witnesses 88 → 94.
Checks 1 to 7: the same 237 failures; checks 8 to 12 not run, for want of
the scan.

## Typos the survey did not record

**ASKED WHETHER THERE ARE OTHER TYPOS: YES, AND THE SURVEY HAD NOT SEEN
THEM.** Part 1 carried a recorded typo on three pages only, part 2 on
forty-one; the difference was the survey's, not the printer's. The
transcription was scanned for what a reader's eye slides over, and every
candidate checked on the photographed spreads before it was put to the
commissioner.

**How.** (1) Every word that occurs once and stands one letter — inserted,
dropped, changed or swapped — from a word that occurs three times or more:
1,073 pairs, nearly all Ido inflection (*lernanti* beside *lernanto*). Kept
only where the difference falls inside the stem, three letters or more
before the end: 96, of which five are misprints and the rest real words,
Latin, Italian, or a word broken across a page. (2) Doubled words: three,
all intended (« tote ne ne », the Esperanto « eble eble », « ne ne-utro »).
(3) Punctuation run together: one, « la sua, Ex, : ». (4) A closing « » »
or « ) » with nothing open before it in its flow — body or notes, followed
across pages: ten, of which five are quotations carried over from the page
before and five are faults.

| folio | as printed | set |
|---|---|---|
| 31 | a Progreso quotation closed, never opened | « before « 1. La formaco » |
| 35 | « lua amiki venis » unclosed; two « Tala esas la metodo... » » unopened | all three set |
| 52 | « « Letro duras... » unclosed | » before « (Progreso, IV, 594) »; the « ) » after « lektesar » kept, as the quoted source's |
| 55 | replusas; voltivo; decision 671 unclosed | repulsas; volitivo; » after « cirkularo 10 » |
| 75 | direta komplimenti | komplementi |
| 83 | « dicar : Pluse, la festino eventis... » » | « before « Pluse » |
| 88 | la sua, Ex, : | la sua. Ex. : |
| 120 | genetivo | genitivo |
| 146 | Ni rimarkigez | remarkigez |

All set by `\VUcorrige`, each leaf with a RULED note.

**One more misreading.** At folio 63 the transcription read « (o : « cirkum
la tablo ») : hike... la glasi o la tablo) », a bracket closing twice. The
commissioner, against the page: there is no bracket after « cirkum la
tablo »; the one opened at « (o : » closes after « la glasi o la tablo ».
The extra « ) » is removed from the transcription.

**And folio 173: a weight first kept, then found misread.** The survey
recorded « a list set in roman where the strictly parallel list of the
previous line is in bold » — « Same : internaciona, dukapa, trifolia (3),
longhara » against « tadia, cadia, omnadia, singladia » — and the
commissioner had ruled it kept. The commissioner now reports them bold,
and the spread, enlarged three times, shows them as heavy as the line
above and heavier than « Same », « (3) », « malgre » beside them. A
misreading: set bold in the transcription, the leaf's note corrected where
it is written. It is the seventh page in part 2 where the survey read
roman what the page prints bold.

**Two of my own misreadings, caught before they did harm.** At actual size
on the spread I read folio 120's « regulo cd expliko » as « od » — enlarged
ten times it is the survey's « c » open on the right, and that ruling
stands; and I read « cirkularo 10 » as « 40 » in a question, where the
transcription was right all along. The rule on enlarging is about weight;
it holds for letters as much.

**Not yet checked: 44 paragraphs where a quotation opens and does not close
within the paragraph**, the next paragraph of the same flow not reopening
with «, on leaf 15 and folios 35, 36, 49, 52, 57, 61, 64, 66, 67, 69, 81,
85, 89, 104, 126, 132, 138, 139, 141, 145, 153, 157, 159, 165, 171, 173,
174, 181, 182, 189, 196, 198, 199 (three), 200 (two), 202, 204, 213, 214,
217 and leaf 183. Some are long quotations whose later paragraphs the
printer did not reopen — not necessarily a fault — and some were already
ruled on and kept (189). Each wants its page; none is a typo until it has
been looked at.
*(Checked since, all 44, and 27 of them ruled corrected: see « Unclosed
quotations checked against the page », below.)*

**What moved.** Against `main`: 11 pages differ, each in one to three
line-high bands at the corrected marks and words; same 62 boxes.
`gramatiko.md` 491,891 → 491,934 bytes, `temi/` 171,572 → 171,591;
`afixi/` unchanged in size; anchors, paragraphs, notes, blocks unchanged.
Witnesses 94 → 100. Checks 1 to 7: the same 237 failures. Checks 8 to 12 not
run, for want of the scan.

## Unclosed quotations checked against the page

**OF THE 44 QUOTATIONS LEFT OPEN, 28 ARE FAULTS OF THE PRINT, AND THE
TRANSCRIPTION HAD MISREAD NONE.** Each of the 44 paragraphs listed at the
end of the previous entry was looked at on the photographed spread,
enlarged, and its quotation followed to wherever it closes, or to where
the page shows it never does.

**Nine run on.** A quotation of several paragraphs whose later paragraphs
the printer did not reopen, the French usage, closes further on: leaf 15
(at the end of the next paragraph), folios 35, 104 (in the notes of 105),
159, 173, 174 (on 175), 182 (at the foot of 183), 204, and 213 (on 214,
Kovacic's article). The scan that listed them looked one paragraph ahead
and no further; these close two, three paragraphs or a page later. At
folio 204 the quoted speaker is still « me » in the next paragraph, and
there is no « before « donez », enlarged five times; the quotation closes
at « ...di ca melono ». ».

**Seven are the book's way.** One » closing two nested quotations at once,
folios 49, 57, 145, 153–154 and 217 — « per : « per parolo, per letro ». ».
And twice a quotation reopened after an ellipsis without having been
closed, folios 201 and 202 — « ...ol aplikesas... « Logikale la
substituco... ». Nothing is missing in either; nothing done.

**Twenty-eight close nowhere.** One of them, folio 189, the commissioner
had already ruled kept. The other 27 were put to the commissioner one by
one, each with the place a » would go, and each was ruled corrected at
that place:

| folio | quotation | » set |
|---|---|---|
| 36 | decision 950, in a note | after « en ica kazo. », before « (Mondo, XI, 296.) » |
| 53 | « Grammaire Complète (...) fixigas... » | at the end of the note: the Kontinuigar paragraph is quoted |
| 61 | Jespersen, « Kontre la adopto di never... » | after « la expresenda ideo », before the reference |
| 65 | « Kelka samideani astonesas... » | after « per spontane », before « (Progreso, V, 96) » |
| 66 | the title « Dictionnaire Français-Ido | after the title, before the comma |
| 67 | « ne tote vera | after « vera », as « tote ne vera » before it |
| 69 | « tri monati ante nun | after « nun », before the comma |
| 81 | « okulo po okulo e dento po dento | after « dento », before the stop, in the bold run |
| 85 | decision 1094 | after « koncerne ulo », before the reference |
| 89 | « On demandas ofte de ni... » | after « di la cienco. », before the reference |
| 126 | ge-, « la ensemblo di la du sexui | before the call (3) |
| 132 | « Nia kunfrato ne prizas la regulo... » | after « (Komparez... e. c.) », before « Progreso, II, 304 » |
| 139 | two Progreso quotations in the notes | before « (Progreso, VI, 595) »; before « (Progreso, VI, 594) » |
| 141 | -ari-, « persono a qua ula ago... | after « destinata », before the call (2) |
| 157 | « La sufixo -il- perfekte konkordas... » | after « skribilo », before the reference |
| 165 | -um-, the note quoted | at the end of the paragraph, « Komprenende... » included |
| 171 | the Progreso quotation | after « tempo! », as at folio 170 |
| 179 (leaf 183) | « l'ortografio di l'internaciona vorti... » | after « gêologia. », the two lines of examples included |
| 181 | Jespersen's text | after « chanjis... », at the foot of the page |
| 196 | Progreso, I, 565 | after « la kozi », before the call (3) |
| 198 | note (1) | at the end of the note |
| 199 | Couturat; de Janko | before « (Progreso, II, 602) »; before the call (1) |
| 200 | Couturat's reply; « objekto | before the call (1); after « objekto », as « « objekti » » the line above |
| 215 | « Ne nur D. ed F. havas verbi... » | at the end, before VORTORDINO |

All set by `\VUcorrige{}{ »}`, each of the twenty-four leaves with a RULED
note; folios 199 and 200, which had no note, have one now.

**Where a quotation ends at a note call or a reference, the » goes before
it**: what is quoted is the text, and « (3) » or « (Progreso, VI, 595) » is
the author's. That is what the book does where it does close them —
folio 170, « Nula dio! » (Progr., VII, 497.) », and folio 196 itself,
« qualesi. » (1) ». And at folio 200 the final » before (3) closes both
« ento » and the outer « Konseque... », as at folio 49; it stays.

**What moved.** Against `main`: 24 pages differ, each in one line-high
band at the mark (two on folios 139, 199 and 200); the same 62 boxes, box
for box. `gramatiko.md` 491,934 → 492,069 bytes — 27 marks of five bytes
each, the narrow no-break space and the guillemet; `temi/` 171,591 →
171,611; `afixi/` 133,238 → 133,268; anchors, paragraphs, notes, blocks
unchanged. Witnesses 100 → 106. Checks 1 to 7: the same 237 failures, line
for line. Checks 8 to 12 not run, for want of the scan.

## Weights checked against the spreads

**THE TRANSCRIPTION MISREAD THE WEIGHT ON 71 LEAVES, OF BOTH PARTS; THE
PRINT ITSELF ERRS ON THREE.** Folios 12 to 232 were compared, weight by
weight, with the photographed spreads, by three surveys run side by side
(12–85, 86–159, 160–232). Every candidate was enlarged three to ten times
and set against words of undoubted weight on its own line, and measured:
the mean stroke width of each word, roman running about 1.5–1.9 and bold
2.0–2.6 at the scale of the spreads, the ratio within the line counting more
than the figure. Each was looked at again on its crop before it was put to
the commissioner, folio by folio; 77 questions in all.

**What the transcription had misread, by kind.**

* *Bold runs that took in roman words.* The « o » the book sets roman
  between bold alternatives (folios 91, 92, 98, 107, 108); the word that
  announces an example, « Altr exemplo : », « Exemple : », « Ex. : »,
  « Pose : » (87, 92, 94); the author's gloss or rule set inside the
  example around it (49, 58, 72, 74, 79, 81, 98, 99, 106, 108, 145, 148,
  157); « e. c. » closing a bold list (160); the letter names of folio 74's
  reading-order passage, five lines.
* *Roman read for bold.* Examples (22, 41, 53, 60, 125, 134, 144, 150, 203,
  215), among them FOUR THAT RUN OVER A PAGE and lost their weight on the
  new one (64, 69–70, 72, 77); the cited forms of a list (61's nine time
  adverbs, 62, 143, 167, 172); the endings and letters the appendices cite
  in running text (184, 196, 198, 199, 200, 202, 205, 206, 210, 211, 212)
  and the comparative's suffixes (31); single words — « opi- » (16), « lua »,
  « lia » (35), « que » between two French italics (108), « (decas) »
  (107), « suis » (215).
* *Italic read for upright.* « ia » (26); « L'adverbi di tempo » (59),
  where § 55 is italic; the « o » between italic alternatives (51, 66);
  « me ja esis skribinta o skribabis » (107), which is bold; the capital M
  of « Mea filii » (194), bold before an italic rest.
* *The table of contents*: « La » of « La hori » is roman (229). *(And
  folio 230's « Prefixi teknikala (equi-, ko-, mono-) », whose three
  prefixes are bold upright, not bold italic — ruled with « La hori » and
  left out of that commit; applied in the next: see « The affix headwords
  are bold ».)*

All corrected in the transcription, each leaf with its note.

**Three typos of the print, ruled.** Folio 55, « necesa esas »: an italic
« n » before a bold upright « ecesa esas » (11–12.6 against 9.4–9.9 for the
roman of the line), a wrong fount — transcribed as printed, SET bold. Folio
96, the page number « 353 » of « Progreso, II, 353 » printed bold —
transcribed bold, SET roman. Folio 195, « grandeso » roman where its twin
« povreso » is bold — transcribed roman, SET bold. Each by `\VUcorrige`.

**A ruling withdrawn.** On folio 198 the survey had recorded the cited
endings « now in bold, now in roman », settled at ×10, and on 27 November
the commissioner ruled « -a » and « -aj » set bold by `\VUcorrige`.
Enlarged on the spread, every ending on the page is bold — « -aj », « -a »,
five « -u », « (a) ». The page is not irregular; the two `\VUcorrige` are
withdrawn and the bold transcribed. The leaf's note says so where the
ruling is written.

**Kept**, by the commissioner, against a reading that was only probable or
odd: « nam » (92), « Ma » (113), « il vendas olda ferajo, fripi » (136),
« -ier » (141, as ruled on 27 November), « la » (20), « a » (48), « (-ita) »
(49), « -e » (50), « ica. » and « da » (71), the table's « de o ek » (31).

**Undecided even enlarged, and left as transcribed**: « Ex. » before bold
examples (29, 33); single letters « i », « j » (24), « i », « (ita) » (37),
« (-i) » (43); « Ma » (33); « la » (38); « volas lo » (40); « -u » (42);
« inter- » (54); « -e » (56, 57, 66); « dope » (63); « Sen » (68); « vice »,
« Do dicez : » (81); « de » (82); « -um » (165); « u » (182); « kam -s
(-es) » (184); « per -i », four times (186); « Italiana. » (203);
« arivinta de du hori » (216).

**Two survey remarks that do not say which words.** Folio 172: « a list
that looked bold on the strip is roman at high magnification »; folio 196:
« three false readings of weight avoided under magnification ». The one
list of folio 172 measures bold (6.1–6.9 against 5.0–5.3 for « on darfas
dicar »), and folio 196's « felico » and « fiero » are bold beside a roman
« la feliceso ». Both remarks are annotated where they are written.

**THE ADDRESSES.** `html.py` derives an anchor from the headword and the
headword from the weight, so correcting a weight can move an address. Four
headwords lost words to these corrections — « Ante ke; pos ke; depos ke o
de kande », « Kad ne o ka ne? », « Lore kande; quik kande; same kam... »,
« Anke nula -n en » — and their four published anchors would have gone.
`KEPT_ADDRESSES` keeps each on its paragraph, found by the opening of its
text, and stops the build if one finds no paragraph; « Lore kande... »
keeps its place in the list of headwords too. No published anchor is lost;
nine are added, the time adverbs of folio 61 now set bold. And « Exempli : »,
bold at folio 110, would have cut a headword « Exempli » off its paragraph:
the word that announces an example is refused as a headword.

**Not yet done: the affix headwords.** Several headwords of SUFIXI measure
no heavier than the roman « Ta sufixo » beside them (-an-, -e-, -ebl-,
-il-, -oid), where others are plainly bold; at folio 130 « *equi-. » and
« *ko-. » are roman beyond doubt, « mono-. » bold. The commissioner ruled
the two of folio 130 roman and ordered every headword surveyed. Until that
survey is in, they stay as transcribed: `afixi.py` and `html.py` find the
affixes, and their anchors, by that bold, and the tools must learn to find
them otherwise before the weight can move.
*(Settled the same night, and the other way: the commissioner, on the book,
rules every affix headword BOLD. The ruling on folio 130 is reversed and the
survey stopped. See « The affix headwords are bold », below.)*

**What moved.** Against the previous commit: 69 pages differ, those of the
corrected leaves (folios 96 and 195, set by `\VUcorrige` to what the page
already showed, are pixel-identical); the same 62 boxes, box for box.
`gramatiko.md` 492,069 → 492,453 bytes; `temi/` 171,611 → 171,649;
`afixi/` 133,268 → 133,416; anchors 859 → 868, none lost; paragraphs,
notes, blocks unchanged. Witnesses 106 → 121. Checks 1 to 7: the same 237
failures, line for line; 8 to 12 not run, for want of the scan.

## The affix headwords are bold

**ALL OF THEM, THE COMMISSIONER RULES, ON THE BOOK — the photographs
notwithstanding.** On the spreads « *equi-. » and « *ko-. » at folio 130
look roman beside the bold « equi- » and « kosinuso » of their own lines,
and several headwords of SUFIXI (-an-, -e-, -ebl-, -il-, -oid) measure no
heavier than the roman « Ta sufixo » beside them. The commissioner had
ruled the two of folio 130 roman and ordered every headword surveyed; on
the printed book, every affix headword is bold. The ruling is reversed, the
survey stopped before it reported, and the transcription, which had them
all bold, stands. Folio 130's note says so, so that no later survey of the
spreads flags them again.

The rule on weight therefore has a second edge. Enlarging corrects the ink
that makes a roman look bold at actual size; it does not correct a
photograph that makes a bold look roman — the light, the angle, the
paper's curve at the gutter. A weight the spread contradicts, on a word
whose role the book marks the same way everywhere, is put to the
commissioner before it is called a misreading.

**And one ruling of the weights pass left out of its commit.** Folio 230,
the table of contents: « Prefixi teknikala (equi-, ko-, mono-) » sets the
three prefixes bold upright like the rest of the entry, where the
transcription had them bold italic. Ruled together with « La hori » at
folio 229, which was applied; this one was not. Applied now, with its note.

**What moved.** One page, the table of contents' folio 230, in one line.
`gramatiko.md`, `temi/`, `afixi/`, the anchors: unchanged. Witnesses
121 → 122.

## Rulings looked at again, on the book

**ASKED WHICH OF THEIR RULINGS STOOD OUT, THE COMMISSIONER WENT BACK OVER
THEM WITH THE BOOK IN HAND.** Two kinds were put again: rulings that sat
oddly beside a similar one, and rulings that rested on what the photographs
showed — the kind that folio 130's headwords had just proved unsafe.

**Kept anomalies, now corrected like their kind.** Folio 189's quotation
« La klasifiko dil genro... », kept open on 27 November when the 27 others
were closed: closed after « mem en la Franca. », before the author's
« Semblis a ni ». *(The wrong place: the quoted source ends earlier, before
« adminime ». See « Folio 189's quotation, closed where its source ends »,
below.)* Folio 171's « bisenca.. », a double stop kept when every
other stray stop was corrected: one stop. Both by `\VUcorrige`.

**Kept, again.** Folio 93's « orsù », accented the Italian way under the
Spanish label « S. »: as ruled. [Ruled otherwise on 3 December 2026: moved
to the Italian. See « Orsù among the Italian ».] The four French words the print leaves roman
where it usually italicises a French gloss — « directeur d'école » (118),
« comestibles » (143), « le fait d'être mortel » (161), « pisciforme,
lentiforme » (170): kept roman, all four.

**Weights the book settles.**

* Folio 186: the four « -i » the transcription read roman — « pluralo per
  -i » three times, « -i havas » — are BOLD, like the fifth. The survey's
  « now bold, now roman, five times on the page » was the misreading folio
  198's turned out to be. Corrected in the transcription.
* Folio 75: « on uzas en o ek » — « en » and « ek » are BOLD. The weights
  pass had set them roman on the photograph the same day; reversed.
* Folio 144: « pedi » is BOLD, like « boko, » beside it. The survey had read
  it light and the commissioner ruled it a typo set bold by `\VUcorrige`;
  it is a misreading, the bold transcribed, the `\VUcorrige` withdrawn.
  The page does not change.
* Folio 141: « -ier » in note (1) is BOLD in 1925, not roman as surveyed. It
  stays set in italic as ruled; the `\VUcorrige` now carries the true 1925
  reading as its first argument. The page does not change.
* Folio 163: « kalkoza » is light italic in the book, as surveyed; its
  correction to bold stands.
* Of the eight bold → roman corrections of the weights pass most exposed
  to the photographs, seven are roman in the book — « gefrati, siorulo,
  siorino » (24), « la boni, la mali » (28), the elided adjectives with
  their italic a (29), « qua » (38), « maxim, minim » (58), « ankore » (60),
  « po quanta preco » (79) — and one, folio 75's, is not. The other
  twenty-odd corrections of that kind were not put to the book.

**What moved.** Four pages, folios 75, 171, 186 and 189, each in the one
line or the lines of the « -i »; the same 62 boxes. `gramatiko.md` 492,453
→ 492,481 bytes (+5 for « » », −1 for the stop, +16 for four bold « -i »,
+8 for « en », « ek »); `temi/`, `afixi/`, the anchors unchanged in size and
number. Witnesses 122 → 127. Checks 1 to 7: the same 237 failures; 8 to 12
not run, for want of the scan.

## Folio 189's quotation, closed where its source ends

**THE COMMISSIONER CHECKED THE SOURCE: THE QUOTATION ENDS BEFORE
« ADMINIME », NOT AT THE END OF THE PARAGRAPH.** « La klasifiko dil genro
maxim konocata da ni... e mem por multa animali on ne distingas maskulo e
femino » is quoted; « adminime per chanjo di formo. Exemple en la Franca...
mem en la Franca. » is the author carrying the argument on. The » set at
the end of the paragraph a few hours earlier is withdrawn and set after
« femino », before the comma, as the closing marks of folios 66 and 69 sit
against theirs. The ruling and the journal's account of it are corrected
where they are written.

Proposed at the end of the paragraph because the author's own voice is
heard plainly only with « Semblis a ni » after it; the source settles what
the page does not. A place proposed for a closing mark is a reading, and
where the quoted text can be had, the quoted text decides.

## Filozof- with an s

**THE BOOK WRITES « FILOZOF- » WITH A Z EVERYWHERE BUT ONCE.** The
commissioner had read « filosof » in places. Every occurrence of both
spellings in the transcription was looked at on the photographed spreads:
seventeen « filozof- » — folios 20, 33, 75 (three), 80, 129, 144 (four), 145,
181, 184, 195, 198 (two) — all printed with a z, as transcribed. Two with an
s:

* folio 180, « isl., hung., e finl. *fîlosofi(a)* », beside E.
  *philôsophy*, R. *filosôfiya*: a foreign form quoted for its stress. Right
  as it is.
* folio 181, Jespersen's list of stress classes, « klaso 3 (*irônio,
  akadêmio, simfônio, filosôfio, melôdio, teôrio*, e. c.) » — the book's one
  Ido « filosof- », where the same quotation prints « *filozôfo* » three lines
  on. A typo of the print, ruled corrected: « filozôfio », by `\VUcorrige`.

The transcription had not normalised the s away anywhere: what the print
has, it has.

**What moved.** One page, folio 181, one word; the same 62 boxes. Sizes
unchanged — a z for an s. Witnesses 127 → 128.

## Transskribo with one s

**THE BOOK WRITES « TRANSSKRIB- » SEVEN TIMES AND « TRANSKRIB- » TWICE, BOTH
ON FOLIO 24.** The commissioner had read « transkrib » in many places. Every
occurrence in the transcription was looked at on the photographed spreads,
and the transcription matches the print in all nine: « transskribar »
(folio 13), « trans-skribas », « la transskribo Latina », « transskribas »
(24), « transskribar » (25), « transskribesas » (26), « trans-skribos »
(70) — and on folio 24 itself, two lines below « la transskribo Latina »,
« la transkribo Latina », and in note (3) « la transkribo « Iesu » ». The
whole repository has no other « transkrib »; the project's own pages write
« transskribo » (at the head of every page of the PDF).

Ruled typos of the print, both: « transskribo », by `\VUcorrige`. Both lines
still fit their measure — the same 62 boxes.

**What moved.** One page, folio 24, two words. `gramatiko.md` 492,481 →
492,483 bytes; `temi/`, `afixi/`, anchors unchanged. Witnesses 128 → 129.
Checks 1 to 7: the same 237 failures; 8 to 12 not run, for want of the
scan.

## Iosef, not Iozef

**FOLIO 24 PRINTS « IOZEF »; THE COMMISSIONER READS « IOSEF ».** In the list
of biblical names the book gives in their Latin transcription, « with i,
not j » — « Ierusalem, Iudas, Iob, Beniamin, Isaias, Ioannes, Iozef,
Zakarias » — the spread, enlarged, shows « Iozef » with a z: the
transcription is faithful. The book's own example at folio 74 writes the
name « Iosef » (« Iosef iris al tribunalo »), and nowhere else « Iozef ».
Ruled a typo of the print: « Iosef », by `\VUcorrige`.

**What moved.** One page, folio 24, one letter; sizes unchanged — an s for
a z. One witness more.

## Tante male; prizentar

**TWO MORE TYPOS OF THE PRINT, READ BY THE COMMISSIONER, EACH CONFIRMED ON
THE SPREADS — THE TRANSCRIPTION FAITHFUL IN BOTH.**

* Folio 18: « la cifri di ca konto esas **tanta** male formacita » — the
  adjective before the adverb « male ». Set « tante ».
* The verb « prizentar » printed with an e: « ne **prezentas** la sama tipo »
  (folio 41), « nur se li **prezentus** dezinenci » (51), « La Franca
  **prezentas** lu » (127), « la Latina **prezentas** ta sono » (209). The
  book writes « prizent- » some twenty times. Set « prizent- », all four.
  Not touched: folio 205's « re-|prezentas », which is « reprezentar » broken
  across a line; and « prezento », « prezenta » (the tense), « prezente »,
  « prezenteso », which are other words.

All five by `\VUcorrige`, each leaf with its note.

**What moved.** Five pages, folios 18, 41, 51, 127 and 209, one word each;
sizes unchanged — a letter for a letter. Witnesses 130 → 134.

## Kontrastus; sigari

**ASKED AGAIN FOR OTHER TYPOS, TWO NEW SCANS, SHAPED BY WHAT THE
COMMISSIONER HAD JUST FOUND.** The earlier scan took only words met ONCE,
one letter from a common one; « prezentas » (four times), « transkribo »
(twice), « filosôfio » and « tanta male » all slipped through it.

1. **Stems one letter from a stem at least three times as common**,
   whatever their own count (endings stripped; edits within the last two
   letters, which are inflection, left aside): 206 pairs, nearly all
   distinct words — kaloro/valoro, vaporo/valoro, adepto/adopto, rezono/
   bezono — or foreign and deliberate forms: « nacyono », « lingwala » in a
   spelling discussion, Esperanto « fraulo », Portuguese « burgo-mestre »,
   « ricevar (recevar) ». « neyusta » is right: Ido has « yusta », fair,
   beside « justa », exact, and folio 127 lists both. Three are typos.
2. **An adjective in -a before an adverb in -e**, the shape of « tanta
   male »; and an adverb in -e before a noun. None left: « tre » is an
   adverb, and « plu multe enti maskula kam enti femina » (126) reads
   « more than », adverbially.

**The three, each confirmed on the spreads and ruled corrected:**

| folio | as printed | set |
|---|---|---|
| 44 | Cigari po 25 centimi single. | Sigari |
| 167 | etuyo por cigari; sigariero… sigaro | sigari |
| 200 | (personigita) konstrastus krude kun | kontrastus |

« sigar- » eight times elsewhere; « kontrast- » seventeen. All by
`\VUcorrige`, each leaf with its note.

**What moved.** Three pages, folios 44, 167 and 200, one word each; the
same 62 boxes. `gramatiko.md` 492,483 → 492,482 bytes, the stray s of
« konstrastus »; `temi/`, `afixi/`, anchors unchanged. Witnesses 134 → 137.

## Page-end lines that run to the margin

**33 LINES THAT END A PAGE FULL IN THE FACSIMILE WERE SET RAGGED.** The
commissioner saw it at folio 73: note (2) runs over to folio 74, its last
line on the page — « esas tote ne justa, nam E, dicas *by*, ne *through*. E
la tota frazo » — reaches the margin in the facsimile, and stopped 18 pt
short in the PDF. A paragraph continued on the next page ends its page on
a full line; the volume says so with `\parplein` (« ends a paragraph whose
last line runs to the margin »), and the next page opens the continuation
with `\VUcontinue`. A line ending in `\nl` or `\cc` is justified by its forced
break; a bare line before the end of the page, or of the notes block, is
set as the end of a paragraph.

**The scan.** Every page whose notes, or whose body, end on a bare line,
while the next page's notes or body open with `\VUcontinue`: 18 notes, and
16 bodies (a seventeenth, folio 94's, is a table row). Each was looked at on
the photographed spread. All 16 bodies and 17 of the notes run to the
margin; one note does not — folio 187's « ne semblas la maxim bona? », a
short line, right as it is. The 33 got `\parplein`: notes on folios 17, 43,
46, 52, 73, 78, 88, 89, 99, 104, 140, 145, 150, 153, 154, 167, 184; bodies
on 77, 82, 105, 107, 123, 124, 125, 140, 144, 145, 146, 150, 163, 173, 175,
207. The reverse was checked too: seven notes already ending with
`\parplein` whose next page does not open with `\VUcontinue` (folios 31, 32,
40, 123, 126, 203, 214) all run to the margin in the facsimile — on 31, 32
and 40 the continuation is there behind a comment line; on 123, 126 and 203
the next page's notes open on a new number.

In the PDF the short lines fell 1.4 to 18 pt short of the margin. Nine of
the 33 were already full by their natural width and do not change; 21 pages
change, each in the line or lines concerned.

**What moved.** 21 pages, one line each (two on folios 145 and 150, which
had both); the same 62 boxes; the text, the page, the Markdown, `temi/`,
`afixi/`, the anchors: unchanged — the reading page already joined these
paragraphs by their `\VUcontinue`. Witnesses 137 → 140. Checks 1 to 7: the
same 237 failures; 8 to 12 not run, for want of the scan — check 10, the
alignment of line openings and endings, is the one that would have said so.

## Two full stops

**THE COMMISSIONER EXPECTED A STOP IN TWO PLACES, AND THE PRINT HAS
NONE IN EITHER.** Both looked at on the photographed spreads:

| folio | as printed | set |
|---|---|---|
| 74, note (1) | … on dicas : *dum sua* **tota** *infanteso*, | *infanteso*. |
| 207 | Ido montras, ke me ne eroris pri ca punto | pri ca punto. |

Folio 74's note (1) does not run on: folio 75's notes open on a note (1)
of their own, so the comma ends the note. Folio 207's line ends its
section, an asterism after it. Neither is a misreading — the
transcription had each as printed — so both are typos of the original,
ruled corrected, set by `\VUcorrige{,}{.}` and `\VUcorrige{}{.}`, each
leaf with its note.

Folio 74's last note line runs to the margin in the facsimile and stops
4.7 pt short in the PDF. It is a note that ends there, not one continued
overleaf, so it is outside « Page-end lines that run to the margin »;
left as it is.

**What moved.** Two pages, one character each; the same 62 boxes.
`gramatiko.md` 492,482 → 492,483 bytes, and the two chapters concerned;
`temi/` and `afixi/` unchanged in size — `temi/index.md` changes in one
figure, the unnumbered blocks' 249,417 bytes become 249,418, the figure
CLAUDE.md had carried, one byte high, since « Kontrastus; sigari ».
Anchors, paragraphs, notes, blocks unchanged. Witnesses 140 → 142.

## Page-end lines that end their note

**TWELVE MORE LINES RUN TO THE MARGIN IN THE FACSIMILE, AND THE READING
PAGE HAD WELDED 29 NOTES ACROSS THE PAGE.** The commissioner asked for
folio 74's last note line to be set full — it reaches the margin in 1925
and stopped 3 pt short — and for the others like it. « Page-end lines
that run to the margin » had looked only at notes and paragraphs that
CONTINUE overleaf; this pass looks at every page whose body or notes END
on a bare line: 253 lines, folios 10 to 225 (the Tabelo, its rule and the
colophon left aside).

**How it was measured.** The photographed spreads, 1400 px a spread —
about 2 px a point. Matching PDF lines to the photograph automatically
held on 115 lines, checked by their length (photographed and composed
within 10 pt); 105 of them stop more than 15 pt short and are settled.
The other 148 were looked at, on crops of each page's foot. **Four calls
made on the strips were overturned once enlarged** — folio 35's « imitar
la Franca! » and 157's « (J. Kovacic, Progreso, V, 622). », which a guide
laid on the page's shading had made look full; 42's « a vu. » and 114's
« mizerozeskar. », which a sheet shown reduced had made look so. From
then on only crops enlarged three times counted, the right end of the
last line measured against the line above.

**The twelve**, each within 6 px of the line above at ×3: notes on folios
19, 26, 37, 63, 64, 66, 72, 74, 92, 103, 164; the body of 98 (« …ye
granda quanti (2). »). Folio 164's line stops 3 to 4 px inside — about
1.7 pt, within check 10's tolerance of 1 mm — and is set full: ragged, it
stood 15 pt short. All twelve got `\parplein`. Folios 19 and 26 were
already full by their natural width and do not change.

**Two of them continue overleaf, and the first pass had missed them.**
Folio 38's notes open with `\VUcontinue` behind a comment line, and that
scan read only the line after `\VUnotes`. Folio 65's had no
`\VUcontinue` at all: its block opens on « plu sekura pozar *ipsa* », the
end of folio 64's note, flush in the facsimile and indented 10.5 pt in the
PDF. A misreading of the layout, corrected in the transcription,
`\VUcontinue` with a comment as on folio 38. Every notes block that opens
on neither a call nor `\VUcontinue` was then listed: folio 118 opens on
its starred note, 206 and 210 on a white and a (1). No other.

**And the page welded them.** A note that runs over ends its page on
`…word%` and resumes after `\VUcontinue`. `html.py` removed the
`\VUcontinue` as layout; the space or newline it left was taken, by the
test meant to lay the space between the two words, for that space — and
then stripped. Every note continued so came out welded: « E la tota
frazotradukenda esas » (folio 73), « olpovas », « quaamas », « lor
meamariajo »… 29 in all, since the first build of the page; only folio
65's, which had no `\VUcontinue`, rejoined with its space — until it got
one, and read « sempreplu ». The test now decides on the stripped text;
the 29 joins were listed one by one, each between two whole words. A
word broken across the page ends on its hyphen and still welds.

**What moved.** Eleven PDF pages, one line each (on folio 65 the note's
first line, flush now); the same 62 boxes; checks 1 to 7 the same 237
failures, 8 to 12 not run, for want of the scan. `gramatiko.md` 492,483 →
492,517 bytes, `temi/` 171,649 → 171,661, `afixi/` 133,416 → 133,424 —
spaces, and where the two words were one italic run, the run's marks;
anchors, paragraphs, notes, blocks unchanged. The unnumbered blocks'
bytes in `temi/index.md`, 249,418 → 249,431, corrected in CLAUDE.md where
it gives them. Witnesses 142 → 146; folio 74's typo witness named its line
with the closing `%` and is repointed, not deleted.

## A real space between words

**THE PDF HAD NO SPACE CHARACTER BETWEEN ITS WORDS, AND APPLE BOOKS LOST
THEM ON EVERY LINE SET TIGHT.** The commissioner searched « nom » in Apple
Books and got back, from folio 16, « Ma,prokelanomidilasepdiisemanalaneesaskom
pozaji ». pdfTeX writes no space: between two words it moves the pen, a
kern in a TJ array or a new Tm where the font changes, and the reader
guesses the words from the gaps. That line's spaces are shrunk to 1.83 pt,
0.18 em. Measured over the volume: 427 lines have a gap between words
under 0.185 em, 5 % of the book.

**\pdfinterwordspaceon, tried and given up.** pdfTeX's own fake spaces, in
the pdfTeX of TeX Live 2023 (1.40.25), measured on test pages: a space is
written only where the gap reaches 0.185 em of the size set in the PDF
(1.47 pt in the 7.85 pt notes, 1.89 pt at 10.2 pt, 3.7 pt at 20 pt) —
neither \fontdimen2 nor \fontdimen6 moves that threshold, so the tight
lines, the ones that fail, get none; and none at all where a space meets a
change of font: « aa *bb* cc **dd** ee » came out « aabbccddee », the
book's « revuo *Progreso* » « revuoProgreso ». It also moved every glyph
by up to 0.01 pt, enough to change 227 pages' pixels at 100 dpi.

**`tools/word_spaces.py`**, run by `build.mk` after pdflatex, writes the
spaces into the finished PDF: at each gap between words, a space glyph of
pdfTeX's own space font (dummy-space, mapped to U+0020 as pdfTeX maps it --
embedded by hand from the .pfb, and Apple Books ignored it: see « Apple
Books reads the spaces », below, where the font became pdfTeX's own object),
sized so that its advance IS the gap — no repositioning, the next glyph
starts where the kern put it. A gap between words is a kern 0.12 em beyond
its run's LETTER LEVEL, inside a TJ array, or the jump to the next run of
the same line where the font changes. The letter level is zero in ordinary
text and the spacing between letters in a letterspaced run (the notes,
\lsstyle, 0.07-0.08 em; titles and apparatus set with \textls, up to 0.26).

**Four ways of reading the letter level were given up, each on the
volume's own runs** — they are recorded in the tool's docstring: the median
kern (one-letter words: « flori, e ne : li » lost its spaces, seventy-odd
runs with it); a cut at the largest jump (one kern of the font decided:
« P r o g r. »); the commonest kern in any run (folio 121's tight line had
its own gaps between words taken for letter spacing); the commonest kern in
letterspaced runs only (font kerning cuts ordinary words into single
glyphs: « triacent,eladuesma:deketri »). What holds: the LOWER QUARTILE of
the kerns between two single letters or digits, in a run that is
letterspaced (85 % single glyphs, four at least) or made of single letters
only; held under 0.3 em unless all letters. And a run is paired with the
previous run OF ITS OWN LINE, not of the stream: folio 31's table puts a
large brace, on another baseline, between « Komparativo » and « egaleso ».

**What was verified.** 77,961 spaces inside runs and 11,387 between runs.
All 236 pages rendered at 100 dpi against the build without them:
identical, every pixel — at 6 decimals the space's size moved one glyph of
folio 43 by 2.3e-6 pt and 27 pixels with it; at 8, no page moves. The
413,742 glyphs: the same characters, none moved by more than 1.9e-7 pt.
pdftotext's text, which guesses from the gaps: identical before and after,
so no space fell inside a word. Read by its space characters alone, the
volume's words were then compared with pdftotext's, page by page: the
differences left are pdftotext's own — titles tracked letter by letter,
« ( A p e n d i c o 5 m a . ) », « S I NTAXO », which the spaces read
right — and the Tabelo's leader dots. Every gap wider than 0.5 em with no
space in it was listed: four, each right as it is (a superscript call
between « 243 » and its comma; the pieces of a brace). The outline, the
256 links and the metadata are kept; the output is the same bytes from
the same input; the tool will not run twice on one file.

The file grows from 1.76 to 2.19 MB: 124 KB of it because pypdf, which
rewrites the file, writes no object streams; the rest is the spaces.
Checks 1 to 7: the same 237 failures; 8 to 12 not run, for want of the
scan. Nothing else moves — the page and the Markdown come from the
transcription, not from the PDF. Not tested in Apple Books itself: there
is no Apple device here -- and in Apple Books it did not work; see the next
entry. Witnesses 146 -> 148.

## Apple Books reads the spaces

**THE SPACES WERE THERE, AND APPLE BOOKS IGNORED THEM.** Merged, the
volume came back on the commissioner's iPad exactly as before: folio 16,
« Ma,prokelanomidilasepdiisemanalaneesaskompozaji ». Every reader at hand
here read the spaces; Apple's is not at hand.

**Three test files**, the same three pages (folios 15-17), the same gaps,
only the font of the space differing, each searched for « semanal » on the
iPad (28 November 2026):

| file | the space | Apple Books |
|---|---|---|
| A | dummy-space.pfb embedded here, by hand: the program as it stands, a descriptor of my own (FontBBox [0 0 0 0]) | ignored: « Ma,prokelanomidilasepdii… » |
| B | pdfTeX's own PdfTeX-Space font object, copied from a pdfTeX output | read: « Ma, pro ke la nomi di la sep dii semanala ne esas kompozaji » |
| C | a space of Helvetica, the standard font, not embedded | read, the same |

**B is kept**: embedded, like every other font of the volume, where
Helvetica would be the one font left out. Which difference between A and
B Apple's reader minds -- the bounding box, the program that pdfTeX
rewrites and subsets, the name -- was not sought: the object that works
is taken whole, from pdfTeX itself. `tools/word_spaces.py` has pdftex set
a one-line document with \pdfinterwordspaceon in a scratch directory and
copies its PdfTeX-Space font into the volume. Under plain pdftex,
`\input glyphtounicode` and `\pdfgentounicode=1` give it its ToUnicode;
so set, it is byte for byte the font of file B (program and ToUnicode
compared by digest).

**Verified again**: all 236 pages identical at 100 dpi to the build without
spaces; the 413,742 glyphs the same, none moved by more than 1.9e-7 pt;
pdftotext's text identical; the words read from the spaces alone as
before; every font embedded (pdffonts); the same bytes from the same
input. 2.19 MB. Witnesses 148 -> 149.

is no Apple device here. Witnesses 146 -> 148.

## What the PDF says of itself

**THE PDF HAD NO TITLE AND NO AUTHOR.** Apple Books lists a document by the
Title and Author of its information dictionary, and fell back on the file
name: « gramatiko ». The preamble now sets them, by pdfTeX's primitives
(hyperref is not loaded; the Tabelo's links are laid the same way), in the
book's own words as its title page sets them (folio 3) and the README
cites them:

| entry | value |
|---|---|
| Title | Kompleta Gramatiko Detaloza di la Linguo Internaciona Ido |
| Author | L. de Beaufront |
| Subject | Editerio Meier-Heucke, Esch-Alzette (Luxemburgia), 1925 |
| Keywords | Ido; gramatiko; linguo internaciona; Beaufront; 1925 |

and in the catalog `/Lang (io)`, ISO 639-1 for Ido, and
`/DisplayDocTitle`, so that a viewer shows the title rather than the file
name. `tools/word_spaces.py`, which rewrites the file after pdflatex, keeps
both. The pages do not move: all 236 identical to the previous build at
100 dpi, the text identical. Witnesses 149 -> 150.

## Apple Books titles a PDF by its file name

**THE TITLE IS IN THE PDF, AND APPLE BOOKS DOES NOT READ IT.** With the
metadata in, Apple Books showed the author, « L. de Beaufront », and still
the title « gramatiko ». Two test files, each named unlike the title, added
to Books on the commissioner's iPad (28 November 2026):

| file | metadata | title shown |
|---|---|---|
| test-D-info.pdf | main's PDF as it stands: /Title, /Author | « gramatiko » |
| test-E-xmp.pdf | the same, and an XMP packet: dc:title, dc:creator, dc:language | « test-E-xmp » |

E settles it: Books titles a PDF by its FILE NAME at import, ignoring the
title in the information dictionary and in XMP alike, while it reads the
/Author beside them. D was byte for byte the PDF already in the library,
and came up under the name that copy had been given: Books knew it for
the same book. The XMP packet is therefore not added: it would say again
what Books does not read.

The file stays gramatiko.pdf on the site -- the reading page's folio
references, 1441 of them, point at it. What changes is the name it is
SAVED under: the reading page's download link now carries
`download="Kompleta Gramatiko.pdf"`, and a reader who downloads the volume
and opens it in Books finds it as « Kompleta Gramatiko ». The full title of
the preamble's \pdfinfo was tried first; the commissioner chose the short
name, which a library does not cut. A copy already in a library keeps its
name; Books can rename it. Witnesses 150 -> 151.

## PDF/A-2u

**THE VOLUME IS PDF/A-2u, AND veraPDF SAYS SO.** The commissioner asked
whether it would be hard; it was six rules. Measured on the build before
with veraPDF 1.28.2, the reference validator (fetched from Maven Central;
`make -f build.mk validate` fetches and runs it), flavour 2u: 140 rules
passed, six failed.

| rule | what failed | mended |
|---|---|---|
| 6.2.4.3 | DeviceGray used (the text, 186,814 checks) without an output intent | `tools/pdfa.py`: an output intent, TeX Live's sRGB.icc (ICC 2.2) |
| 6.2.4.3 | DeviceRGB used (the three plates) without an output intent | the same |
| 6.3.2 | the Tabelo's 256 links without /F | preamble: `/F 4`, Print -- they draw nothing, nothing changes |
| 6.2.11.7.2 | seven glyphs of CMEX10 with no Unicode | preamble, `\pdfglyphtounicode`: the braces of folio 31's table « { » « } », the four tips of folio 220's horizontal brace U+23DE |
| 6.2.11.5 | the space glyph declared 334.2 wide, 333 in its program | `word_spaces.py` reads the width from the program and declares it |
| 6.6.2.1 | no XMP metadata | `tools/pdfa.py`, from the document information as it finally is |

`tools/pdfa.py` runs last. Its XMP packet copies the document information
-- the values of the preamble's \pdfinfo, written once there -- with the
dates PDF/A wants equal in both, the conformance (part 2, level U) and the
language. One property was tried and taken out: pdf:Trapped, which PDF/A-2
does not count among the predefined properties (rule 6.6.2.3.1, the one
failure left after the first try).

PDF/A-1 is out of reach: the three plates carry a soft mask, transparency,
which PDF/A-1 forbids and PDF/A-2 admits. [True while they did. The emblem
and the fleuron were redrawn as vectors, the portrait laid opaque, and the
volume is PDF/A-1a since 29 November 2026: see « PDF/A-1a ».] PDF/A-2a, the tagged level,
would mean a structure tree over every paragraph, heading and note; not
attempted.

**What moved.** veraPDF, 2u and 2b: PASS. All 236 pages identical to the
previous build at 100 dpi; the visible glyphs moved by at most 3.3e-7 pt;
the 89,348 spaces kept their extent (their declared size changed with the
width). The text read from the PDF changes in seven glyphs only: the
braces read « { », « } », « ⏞ » where pdftotext gave « ( », « n »,
« z }| { ». Two builds identical but for their dates and /ID. Checks 1 to
7: the same 237 failures. The space font's declared width changed: Apple
Books' search to be tried again. Witnesses 151 -> 154.

(Level A followed, the same day, once the volume was tagged: « PDF/A-2a »,
below. It passes 2u and 2b still.)

## PDF/A-2a

**THE VOLUME IS TAGGED, FROM THE TRANSCRIPTION, AND IS PDF/A-2a.** Asked
for level A after 2u. Level A is the accessible level: a structure tree
says what the content IS -- headings, paragraphs, notes, the portrait --
and what is decoration, so that a reader for the blind reads the book and
not its layout. veraPDF, run in 2a on the 2u build, failed three rules
only: the level declared, no StructTreeRoot, no MarkInfo. **A token tree
would have passed** -- the validator checks that a structure exists, not
that it is true -- and would have told a screen reader nothing. Not done.

**Where the structure comes from.** Not from the PDF's geometry: from the
transcription, read by `tools/html.py` exactly as for the reading page --
its blocks and its notes, each with its text page by page (html.py now
records a note's text on each page it covers; the reading page reads
nothing from that, and does not move). The rule that ties the PDF to it is
the volume's own: one line of the facsimile is one line of the PDF.
`tools/tags.py` groups the PDF's runs into lines (by baseline, superscripts
with their line) and finds each line in its page's fragments by its letters
and digits. **8,517 lines found whole; none run by run; none unfound** --
the build stops on a line that finds no place.

**Found on the way, each a first cut given up:**

- the stream is not the reading order: on folio 2 pdfTeX writes the
  signatures before the text, and a sequential matcher lost its place;
  lines are found anywhere unused on their page, the nearest first.
- lines merged across coordinate systems: some pages place text by Td under
  a cm, and a baseline read from Tm alone joined lines that are not one.
  Positions are now the text matrix times the CTM, and a line ends with its
  text object.
- folio 65's printer's signature mark, a lone « 3 » at the foot of the
  sheet, took the « 3 » of the note call « (3) » from its line. A lone one-
  or two-digit line that is the page's lowest is a signature mark: an
  artifact, matched to nothing.
- folio 100's cube root is drawn « 3 » « √ » under an /ActualText « ∛ »:
  the tags read the ActualText, and keep its span whole.
- one heading shared by the three title pages read their titles as one;
  each page has its own.
- a mark with no letter (« . », « » ») took the place of the next letter,
  and folio 2's « . » » opened the paragraph it closed: closing marks go
  back, opening marks forward.
- an element's lines in one marked sequence read with nothing between
  them, « rezultasde la selekto »: one sequence per line.

**The tree**: 55 H1 (the chapter titles; on the title pages, the title),
13 H2, 1,314 P, **412 Note** -- the reading page's count -- each read right
after the block that calls it, 1 TOC of 276 TOCI (the Tabelo, which html.py
does not read: from the PDF's lines -- since, the Tabelo in its own shape,
its links in it, and two lists: see « Tables, the Tabelo's links, the hyphens of division »), 1 Figure, the portrait, described by
its caption. 150 elements run over two pages as one: a paragraph or a note
continued overleaf. **Artifacts**: the folios, the signature marks, the
hidden credit line, every rule and path, the cover's vignette and the final
fleuron, the ornaments, and the lines that are only marks (the large braces
of tables, the asterisms).

**Not done, and said so**: tables are tagged as their lines in one P, not
as rows and cells; the Tabelo's links are not in the structure (no OBJR);
the Tabelo's column head « Pagini. » is tagged as an entry; and a word
broken at the end of a line reads « interna- tionale » with its hyphen --
which the untagged text layer did already: to mend it is to change the text
layer, which search reads, and is left to the commissioner. **All four done
since**, the commissioner having asked: see « Tables, the Tabelo's links, the hyphens of division ».

**What moved.** veraPDF 2a, 2u and 2b: PASS. All 236 pages identical to
main's at 100 dpi; every character -- the 89,348 spaces included -- in
place to the last decimal; pdftotext's text identical; of 191,773 drawn
operations, none outside a tag or an artifact. Two builds identical but
for their dates and /ID. 2.19 MB -> 2.87 MB: the tags. Checks 1 to 7: the
same 237 failures -- most of them check 2's, which, it was found afterwards,
had checked nothing since 25 August: see « Tables, the Tabelo's links, the hyphens of division ».
Witnesses 154 -> 157.

## What the 2.87 MB were

**THE COMMISSIONER ASKED WHETHER THE FILE NEEDED A CLEANUP. PARTLY.**
Measured by role, the PDF at each stage of the build:

| part | pdflatex | + spaces | + tags, PDF/A |
|---|---|---|---|
| the three plates | 719 KB | 719 KB | 719 KB |
| page content | 759 KB | 1,046 KB | 1,089 KB |
| fonts | 218 KB | 257 KB | 233 KB |
| structure tree | -- | -- | 571 KB |
| other objects | 22 KB | 112 KB | 186 KB |

The plates (the portrait's halftone mask, chiefly), the text and its fonts
are what the volume is. Three costs were not:

- **the structure tree, written long-hand**: every line a full
  marked-content reference, `<</Type /MCR /Pg ... /MCID ...>>`, 9,500 of
  them. An element now names its page once (/Pg) and its lines by bare
  MCIDs, a full reference only for a line overleaf; /Type /StructElem,
  optional, left out. 571 KB -> 272 KB; the file 2.87 -> **2.56 MB**; the
  tree read back element by element, identical; veraPDF 2a PASS.
- **object streams lost**: pdflatex packs its small objects into
  compressed object streams (978 objects); pypdf, which rewrites the file
  for the spaces, the tags and the metadata, writes none. The 3,244 loose
  objects are 340 KB as they stand and about 38 KB deflated (measured):
  some 300 KB to win, with qpdf (pikepdf). Not done: installing pikepdf, a
  new dependency, is the commissioner's to decide. **Done since**, the
  commissioner having said yes -- and 452 KB, not 300: see « Object streams ».
- **the spaces' sizes to eight decimals**, which compress badly. Tried: a
  space at the text's own size and a whole-number kern in pdfTeX's own
  units, exact by construction. It saves 57 KB (2,187,124 -> 2,130,515
  bytes, before the tags). Given up: not worth another trial of Apple
  Books' search, which a change to the spaces requires.

## Tables, the Tabelo's links, the hyphens of division

**THE THREE THINGS THE TAGS LEFT UNDONE ARE DONE, AND NOT ONE PIXEL
MOVED.** The commissioner, of the list at the end of « PDF/A-2a »: « Fix
all of that ». The tables read line by line, the Tabelo's links outside
the structure, a word broken at the end of a line read with its hyphen.

**The tables are rows and cells.** Four of the book's five tables -- folios
31, 32 and 94, and folio 220's family -- are each a Table: a TR per row of
the transcription (`\VUrang`), a TD per cell, in the columns and with the
spans the reading page draws. `table_html()` in `tools/html.py` gave its
grid up to a `table_grid()` that the tags call too; `index.html` is the
same to the byte. Folio 31's « de o ek » and « Superlativo », which the book
sets halfway between two rows, span two, as on the page. A first row whose
first column is empty, in a table of three rows or more whose other rows
all fill it, is a row of column heads: « Singularo / Pluralo » (folio 32),
« En E. F. I. S. / En D. » (folio 94). 17 TR, 57 TD, 6 TH. The braces are
artifacts; the fifth table, folio 220's diagram of dots, has no letter and
stays one.

Each glyph finds its cell by the cells' letters, in the transcription's
order, which is the order pdfTeX set them in -- not by abscissa, which
would have wanted the measure's left edge and every glyph's width. A mark
with no letter goes as in a paragraph: a closing one to the cell before
it, an opening one to the cell after. A run of glyphs crossing two cells
is cut in two; none had to be, pdfTeX ending its run between every two
cells.

**The Tabelo is a table of contents, and its links are in it.** `html.py`
read the Tabelo's entries and dropped them, the reading page building its
own; it now records them (`index_entries`, 275) and still sets none. Three
TOCs -- the two parts and the appendices -- of 260 TOCI; the entries the
book indents (`\VUindexRenfoncement`) a TOC within the entry above them,
« Verbo : », « Koordinala : », « Sufixi : »..., 11 in all. The nesting
follows the indent, the page's only mark of it, and not the weight: by the
bold, « Prefixi : » would have been the sibling of « Mediata derivado »
rather than under « Afixi ».

**All 256 link annotations are in the structure**: each a Link within its
entry, holding the line and, by an object reference, the annotation, which
names its Link back by a /StructParent (the parent tree's keys now run to
491); the eight pages that carry them read their annotations in the
structure's order (/Tabs /S). Four entries link nowhere, their number being
two -- « 46 e 51 », « 53 e 54 », « 107 e 110 » -- or none, « Verbo : »:
pdfTeX laid no link there, and the tags make none up. « Pagini. », the
head of the column of numbers, is a paragraph, no longer an entry. And the
two catalogues of the last page, MONDO-BIBLIOTEKO and RADIO-LEXIKI, whose
numbers are prices and link nowhere, are lists (L, LI, LBody): 8 items on
14 lines, an item set on two lines one item. A publisher's books are not
this book's contents; the first cut had made them so.

**A hyphen of division reads as a soft hyphen.** The PDF format prescribes
it: a hyphen that only breaks a word at the end of a line is U+00AD, here
by an /ActualText on the hyphen alone, and a reader may join « interna-
tionale » again. Which hyphens, the transcription says -- `\cc`, the
typesetter's hyphen, against `-\nl`, the word's own -- and `html.py`'s text
of the line keeps the second and not the first: the tags look at what
follows the line's last letter there. **917 soft hyphens, which is the
number of `\cc` line ends in the transcription.** 635 runs were cut before
their hyphen; in 282 the hyphen was already a run of its own. Ten hyphens
end a line and stay hyphens: the affixes cited, « des- » twice, « dis- »,
« Ne- », « mi- », « -ig- »; « New- » and « Che- » and folio 7's « Ido- »,
which the transcription reads `-\nl`; and folio 232's « Liljes- », a
Swedish name broken in two, which its entry writes with a plain hyphen:
the tags follow the transcription.

pdftotext: 917 lines changed, each by its last hyphen become U+00AD, and
nothing else. Whether Apple Books' search now finds a word across its
break is for the commissioner's device to say. (It does -- and no phrase
that crosses a line end, hyphenated or not: see « Apple Books' search does
not cross a line end », below.)

**FOUND ON THE WAY: CHECK 2 HAS CHECKED NOTHING SINCE 25 AUGUST.** It
compares the PDF with the transcription line by line, and would have been
the check to see the soft hyphens. When the toolchain passed into English
(1bd6801), its two variables -- the PDF's pages, and the lines of one --
became one name, `got`: page 1 was compared with its own lines, and every
page after it with the characters of page 1's, folio 2 with « G ». It has
failed on every page since, and its two hundred and thirty failures were
taken for its usual state, the « PDF/A-2a » entry above among others. Its
repair is a subject of its own, on its own branch: see « Check 2 had
checked nothing since 25 August », below. Run with that repair
and this branch together, check 2 finds nothing at any of the 917 lines:
`lines_pdf()` reads U+00AD as the hyphen the page draws, as it must.

**AND A QUESTION FOR THE COMMISSIONER.** Eight `\cc` break a word whose
hyphenated form the book prints elsewhere and whose welded form it never
prints: « mondo-linguo », « plural-marko » (twice), « Ido-pluralo » --
printed so on the very next line, folio 185 --, « Ido-federuro »,
« frazo-membro », « reformo-plano », « kun-junto »; a ninth, folio 13's
« Ido- pronunco », has neither form elsewhere. If those hyphens are the
words' own, the transcription reads `\cc` where `-\nl` is meant, and the
reading page and the Markdown weld the words -- « Idopluralo » -- as the
PDF's text now does. Recorded; nothing changed. **Ruled since**: all nine
the words' own. See « Nine hyphens that are the words' own ».

**What moved.** veraPDF 2a: PASS. All 236 pages identical at 100 dpi to the
build before. The text, as above. Two builds identical but for their dates
and /ID. 2,560,718 -> 2,617,518 bytes: the cells, the links, the spans.
The checks: their output as before this branch, word for word. Witnesses
157 -> 164.

## Object streams

**THE COMMISSIONER ALLOWED ONE DEPENDENCY, AND IT WON 452 KB: THE TAGGED
VOLUME IS NOW SMALLER THAN THE UNTAGGED ONE.** 2,617,518 -> 2,165,593
bytes, against `main`'s 2,188,562 without tags. The figure moves by a few
bytes from one build to the next (2,165,584 the build before): the dates,
which change, are now compressed among the objects.

`tools/compact.py`, the build's last step: pikepdf (10.18.3, that is qpdf
12.4.2) writes the 3,857 objects pypdf leaves loose into 37 compressed
object streams, as pdflatex had them before pypdf rewrote the file three
times. Loose, they were 447 KB, and the cross-reference table 77 KB;
packed, 68 KB with the cross-reference stream.

**The estimate was 300 KB** (« What the 2.87 MB were »): it was measured
on 3,244 loose objects, 340 KB, before the tables, the links and the
Tabelo's entries added theirs, and it left the cross-reference table out.

**Nothing else moves.** Every stream byte for byte -- the pages' content,
the fonts, the plates, and the XMP, which stays uncompressed: qpdf spares
a metadata stream of itself. All 236 pages identical at 100 dpi; pdftotext
identical; the structure tree read back identical, and the 256 links each
to its Link and back, after qpdf's renumbering; veraPDF 2a PASS; the
checks' output as before. Two builds: of 3,857 objects, two differ, the
document information and the XMP, by their dates; and the /ID, whose
first half is pdfTeX's, kept as the file's permanent identifier, the
second computed from the content.

**Two first cuts, given up.** `compress_streams=False`, to spare the XMP:
qpdf then left its own object streams uncompressed as well, and won 88 KB,
the cross-reference table and some white space. And pikepdf left to
« fix » the XMP on saving: it wrote the packet again, the same statements
in another order and its padding gone -- `fix_metadata_version=False`.

**And one check of mine that checked nothing.** Comparing the two builds
object by object, pikepdf's `unparse()` gave each loose object's
reference, « 101 0 R », and not its content: every one compared equal.
`unparse(resolved=True)`; then the two objects above differed, as they
must.

Witnesses 164 -> 166.

## Check 2 had checked nothing since 25 August

**CHECK 2 COMPARED NOTHING FOR THREE MONTHS, AND ITS FAILURES WERE TAKEN
FOR ITS STATE.** Found while tagging the PDF's hyphens of division as soft
hyphens (branch `claude/pdf-a`), a change to the PDF's text that check 2,
which compares it line by line with the transcription, ought to have
seen. When the toolchain passed into English (1bd6801, 25 August), its
two variables -- `got`, the PDF's pages, and `obtenu`, the lines of one --
both became `got`: page 1 was compared with its own lines, and every page
after it with the characters of page 1's -- folio 2 with « G ». Some 230
failures, one a page, which this journal recorded from then on as « the
same 237 failures », and once as « check 2 stops at line 1 of most pages ».
Nobody asked why it stopped there. A NAME TOKEN IS NOT ALWAYS A NAME, and a
rename that makes two names one is the same fault turned round.

**Repaired, it failed on 236 pages -- and on none for a fault of the
volume.** Three months of the volume, unseen by it:

- **the hidden mark** (`\VUmarque`), which pdftotext reads on every page,
  letter-spaced or not: taken out, its text read from the preamble.
- **nine macros its reader of the transcription did not know**, whose
  measurements read as text -- « 23.79mm12.70mm0.668KOMPLETA GRAMATIKO
  DETALOZA »: `\VUfiletA`, `\VUpageSerre`, `\VUimageA`, `\VUplancheA`,
  `\renewcommand` (they set nothing); `\VUetroit`, `\VUauFer` (a
  measurement, then the text); `\VUcentreDA` and `\VUcaseA` (lines of
  apparatus, the second with two texts, the cover's foot). And `\&`, which
  folio 232's catalogue lost.
- **the KONSTATO's date**, « 15 julio 1925. », which the transcription lays
  with `\VUsignature`, the macro of the gatherings' signatures, which check
  2 passes over: a signature that carries a letter is a line.
- **lines at an absolute ordinate**, written where the transcription puts
  them and set where their ordinate does -- leaf 4's « Opinioni pri Ido. »,
  the KONSTATO's four signatures, folio 176's « FINO. » under its note:
  looked for where the composed page has them, if it has them once and
  word for word; otherwise left where they are written, and reported there.
  All taken out before any is put back: moved one by one, each shifted the
  next (the first cut).
- **a sign pdftotext throws off its baseline**: folio 175's superscript
  « ro » of « S^ro », folio 230's « 122 », in a font whose box is taller,
  four lines above « Prefixi : ». A composed line of one token of three
  characters or fewer is put back into the next, where that gives the
  transcribed line -- on a line compared without its spaces only.
- **folio 232**: « Kofman. » and the leader dots after it are one run on
  the composed page; the stop before a row's last number is no longer
  verified, on either side. And « Th. Kaneff », whose small capitals come
  out « K aneff »: the rule that drops a row's one-letter tokens, written
  for the braces of the tables, dropped the « K ». The Tabelo has no
  brace; its entries keep their one-letter tokens.
- **folio 31, and a failure that could not be named**: a piece of a row
  rejoined shifts the composed lines after it, and each had been stripped
  of its spaces or not by the line that faced it before the shift. The
  body line after the table lost its spaces against a line that has them;
  the page failed, and the report, which compares what faces what now,
  found no line to show. The spaces are decided again after the
  rejoining.

**And it can fail.** Three errors planted in the transcription, the PDF
not rebuilt -- « kunvenas » for « kunvenis » (leaf 4), « -ier- 154 » for
153 (folio 231), « Opinioni pri Ida. » -- each reported, at its line, the
last where it is written; restored.

**What it says now**: « the 236 composed pages are line for line identical
to the transcription », on `main`'s PDF -- and on the PDF of `claude/pdf-a`,
whose 917 soft hyphens it reads, with that branch's one line, as the
hyphens the page draws. The checks: 237 failures -> 6, check 4's one,
documented as correct, and checks 8 to 12, which raise for want of the
scan. Witnesses 151 -> 155; 170 merged with those of the entries above,
which reached `main` first.

## Nine hyphens that are the words' own

**THE COMMISSIONER RULED THE NINE HYPHENS THE WORDS' OWN -- AND THE PAGE
HAD WELDED THREE MORE COMPOUNDS WRONG FROM THE FIRST.** Put to the
commissioner with the evidence of « Tables, the Tabelo's links, the
hyphens of division »: eight words the book prints hyphenated elsewhere and
never welded, and « Ido- pronunco » (folio 13), printed nowhere else, but
one of the book's « Ido- » compounds, thirteen of them hyphenated
(« Ido-vorti », « Ido-konjugo »...) and one welded, « Idokontoro ». Ruled:
all nine the words' own.

Not a typo of the print: the page draws the same hyphen either way. What
was wrong is the transcription's reading of it, `\cc`, the typesetter's
hyphen; corrected where it was made, a misreading, to `-\nl`: leaf 9
(« mondo-linguo »), folios 13 (« Ido-pronunco »), 37 (« frazo-membro »),
51 (« kun-junto »), 183 and 185 (« plural-marko »), 185 (« Ido-pluralo »),
198 (« reformo-plano »), leaf 238 (« Ido-federuro »).

**And then the page read « Ido- pluralo ».** `html.py` takes every `\nl`
for a space: right after a cited affix, « per des- o ne- », wrong inside a
compound. Three compounds already written `-\nl` had read so since the
first build: « dal Ido- Akademio » (folio 7), « New- York » and « Che- Fu »
(folio 27), the last two in the Markdown as « New-** **York ». The
transcription tells the two apart without a mark of its own: a cited affix
is an emphasis by itself, `\VUgras{des-}`, `\textit{dis-}`, and a
compound's hyphen is plain text, or one word of a longer emphasis,
`\VUgras{... München, New-}`. `compound_break()`: a `\nl` after such a
hyphen adds nothing. Tried on the book's 18 line-final hyphens before it
was written: 6 affixes keep their space, 12 compounds are one word.

**What moved.** `gramatiko.md` 492,517 -> 492,514 bytes: eight hyphens
(the ninth, « Ido-federuro », is on leaf 238, outside the reading page),
one space (« Ido-Akademio »), and ten bytes of « ** ** » (« New-York »,
« Che-Fu » one bold run each). `temi/` 171,661 -> 171,664; `temi/index.md`'s
unnumbered bytes 249,431 -> 249,435; `afixi/` unchanged; anchors,
paragraphs, notes and blocks unchanged. The PDF: all 236 pages identical at
100 dpi; its text changes on nine lines, each a soft hyphen become a
hyphen -- 917 -> 908 soft hyphens; veraPDF 2a PASS. The checks: their
output as on `main`, check 2 saying the 236 pages are the transcription.
Witnesses 170 -> 173. README's « 249 254 bytes » -- a figure written by hand
in a second place, and stale -- now « some 249 kB ».

## The title lines: a narrow face, open-spaced

**THE TITLE PAGE'S « LINGUO INTERNACIONA IDO » WAS SET WIDE AND SQUEEZED;
1925 SETS IT NARROW AND OPEN.** The commissioner, on 29 November 2026,
from the PDF: « In the original, LINGUO INTERNACIONA IDO has much more
space between the letters. » It was set at 24.10 pt, letter-spacing -79:
XCharter's wide capitals brought to the measured width (1164 px) by
squeezing them, so that the 21 letters ran together in five clusters, and
the capitals stood 68 px high where the survey of leaf 7 had measured 77.

**Measured, without the scan.** The commissioner's Drive holds the book
photographed as spreads; « Kompleta Gramatiko-004.png » is leaves 6 and 7,
« -003 » leaves 4 and 5. On leaf 7 its scale is 2.000 times this volume's
at 300 dpi, on seven lines and the plate (1.997 to 2.003). Two lines broke
the pattern: « LINGUO... », the right width but letters too short and
touching; and « KOMPLETA GRAMATIKO DETALOZA », 1.757 -- 74.3 mm where 1925
has 84.5, its 25 letters in 19 clusters. In 1925 every letter of both
stands apart: 21 and 25 segments of ink.

By the rule `\VUetroit` was written for (the preamble): the size from the
capitals; the narrowing from the letters' ink width, each of XCharter's
set alone and measured at 1200 dpi; the letter-spacing from the line's
width -- here, from the letters' centres, by least squares, which fixes
the pitch but not, alone, how it divides between letter and space: a
first fit left the narrowing free and ran to the bound of its search.
Then the residuals jumped at every word break, by 1.3 to 2.2 mm: the word
spaces are wider in 1925, and they are a third unknown, set by a new
macro, `\VUespaceMots{extra}{matter}`. On the four title lines:

| line | size | narrowing | spacing | word space + | rms |
|---|---|---|---|---|---|
| leaf 7, LINGUO | 24.10 -> 27.65 pt | -> 0.70 | -79 -> 36 | 3.11 mm | 0.23 mm |
| leaf 7, KOMPLETA | 18.68 pt | 0.702 -> 0.72 | 0 -> 46 | 2.45 mm | 0.27 mm |
| leaf 5, LINGUO | 16.12 pt | none (1.055) | 102 -> 103 | 1.37 mm | 0.20 mm |
| leaf 5, KOMPLETA | 10.63 pt | -> 0.84 | -5 -> 89 | 1.89 mm | 0.20 mm |

27.65 pt is the 77 px capitals at XCharter's 0.671, measured on an « I »
set at 100 pt. The half-title's LINGUO is a wide face, 1.055 of
XCharter's ink, and keeps its size and spacing; it was 3 mm short (86.2
mm against 89.15 surveyed and 89.5 photographed) for want of the wider
word spaces alone -- and its letter-spacing, 102, was never the 117 the
survey's table gives. KOMPLETA's 0.702 on leaf 7 came from nowhere the
transcription records; a first cut kept it as « within the photograph's
blur », and the next measured 0.72, letter by letter: a measurement is
not kept by judgement.

**What it gives.** Widths: 98.5 / 98.4 mm, 84.7 / 84.5, 88.9 / 89.5,
60.4 / 60.2 (ours / 1925). Leaf 7's LINGUO spans exactly the rows of 1925's
from the top of the plate, -334 to -254 px; its bottom was 10 px high.
The LINGUO lines have all their 21 letters apart. The KOMPLETA lines show
22 and 23 segments where 1925 has 25: XCharter's kerned « TA » and « AT »,
the A under the T's arm -- its design, not a squeeze. The design is not
1925's either -- a narrow, high-contrast face XCharter imitates by
narrowing: the residual 0.2 to 0.27 mm is that difference.

Nothing else moves: pages 3 and 5 alone at 100 dpi; the text the same
words with their spaces where they were (pdftotext's layout mode now reads
« GRAMATI KO » on the half-title from the wider gap, as it already read
its « L I NG UO »: the space characters are not there); the reading page
and the Markdown, which begin at leaf 8, unchanged; veraPDF 2a PASS; the
checks as on `main` [1 to 7; 8 to 12 raise without the scan], check 2 reading `\VUespaceMots` through
SKIP_THEN_TEXT and the page through TRANSPARENT. Witnesses 173 -> 176,
and one repointed: « title of folio 3 compressed » named `\VUetroit{0.702}`.
README's count had stayed at 170 through « Nine hyphens that are the words'
own », which made it 173: corrected with the rest.

## The chapter titles: a slab face, narrow and open-spaced

**THE CHAPTER TITLES HAD THE TITLE PAGE'S FAULT, ALL 47 OF THEM.** The
commissioner asked whether other titles needed checking. Of the volume's 115
display lines, 50 carried a negative letter-spacing, almost all chapter
titles: set at their measured width in this bold's full letters, they had
been squeezed, down to -106, and « ALFABETO. », « NOMBRI. », « KOMPOZADO. »
were one block of ink each. On the photographed spreads (Drive, the
commissioner's, read only) 1925's titles stand apart, in a slab-serifed bold
that is not the narrow semi-bold of the running text `\VUfonteGras` was
chosen for. Their capitals are ours (28-32 px against 28-30 at 300 dpi): a
first look at the juxtapositions had seen ours taller; measured, no.

**The narrowing, by the rule of `\VUetroit` -- and four measures that
disagree.** The face is one face: one factor, `\VUtitreEtroit`.
- the ink profile, fitted by correlation: 0.72-0.78. It matches the stems.
- the stems themselves (the two sides of twelve « O », which blur does not
  move): 0.80. On the title page they give 0.59 where the ink gave 0.70:
  1925's display strokes are heavier than ours, in the same proportion, and
  no narrowing matches both the stems and the ink.
- the white between letters, our line synthesised as the photograph sees
  it: given up -- this bold's hairlines fall below the threshold at the
  photograph's resolution and leave white inside its letters; it said our
  squeezed titles had more white than 1925's.
- the ink's extent, letter by letter, on the 15 titles whose 155 letters
  separate in 1925: 309.7 mm against our 340.5, 0.910 -- and less the
  photographs' blur, 0.04 mm an edge (the title page's capitals read 78 px
  there against the scan's 77), **0.871**. Kept: the ink's extent makes the
  white between the letters, and it is the rule. The first cut used 0.907
  uncorrected; at 1925's widths it left titles at -46, letters touching that
  1925 holds apart. (The title page's 0.70 was not blur-corrected either;
  its letters being twice as wide, it would be some 0.685: within the
  measure, and left.)

**The width is 1925's, not the survey's.** The first cut kept each title's
surveyed width, taking the photographs for curved; the juxtaposition then
showed « FORMULI DI POLITESO EN LETRI. » spread wide where 1925 is tight,
under a subtitle the same width in both. Measured on the body lines of
eight title pages, the photographs' scale is 2.00 +- 0.02; the survey's
title widths are right on a third of the titles and up to 6.5 mm too wide on
the rest (FORMULI -6.5, DEMONSTRATIV -4.4, KONJUGO -3.9...). Two read wider
on the photograph than surveyed -- a speck of dirt, the page's shadow: a
title's width is now its main run of ink, nothing beyond a 6 mm gap.

**And the word space.** The volume makes its spaces active, 0.32 of the
size (`\VUespaceMot`); the test page gave the font's own, 0.25 mm narrower:
the first application came out short by that at every space, and the
target is now built with the volume's. The extra word space
(`\VUespaceMots`) is fitted to 1925's word gaps, which it meets to 0.2 mm.

**What it gives.** 47 titles, each `\VUetroit{\VUtitreEtroit}{\textls[t]{...}}`
at 1925's width: letter-spacing median +36 (quartiles +16..+48), six
slightly negative (to -16); word spaces 0.1 to 1.9 mm wider. Glyphs
standing apart: 610 -> 763 of 802. Widths: 1925's, median 0.00 mm,
extremes -0.09 and +0.51. Folio 217's PUNTIZADO loses its own 0.857, whose
origin the transcription does not record. « Averto » and the back matter's
APENDICI, MONDO-BIBLIOTEKO, RADIO-LEXIKI are other faces, not squeezed:
untouched.

**The KONSTATO's signatures**: 1925's small capitals are 0.745 of XCharter's
(the ten clean ones of SCHNEEBERGER, blur-corrected), spaced 108 and 92 to
1925's 26.50 and 16.68 mm; they had been squeezed at -66 and -86. The
italic lines matched already.

**Not done**: the two long lines of leaf 238 (the publisher's page, -60 and
-52): lower-case running text cannot be cut into letters on the
photograph; left, and said.

**What moved.** 44 pages at 100 dpi -- the 43 that carry these titles and the
KONSTATO's -- and no other; the text the same words; the reading page and
the Markdown unchanged (the titles' text unchanged); veraPDF 2a PASS; the
checks as before, check 2 OK. Witnesses 176 -> 180, one repointed
(« PUNTIZADO widened »).

## The note letters: their width is 1925's, and they were not widened

THE NOTES' LETTERS ARE NOT TOO NARROW, AND I SAID THEY WERE. Asked whether
the body and the notes were well calibrated, I measured both on the
photographs and answered: the body right, the notes' letters some 14 %
narrower than 1925's (« ink extent 0.859 », and twice 1925's white between
the words: 23.71 mm a line against 11.01); I proposed horizontally
extended copies of XCharter for the notes, 15 to 20 % wider, and most of
the letter-spacing dropped. The commissioner said yes. Measured again
before a font was built, it is false, and nothing was changed.

**What was wrong.** The measure split each line's white at 3 photograph
pixels (0.51 mm): a wider run was a word space, a narrower one a gap
between letters. Our notes are letter-spaced, +78 thousandths of an em,
0.22 mm a gap: many of our letter gaps are wider than 3 px, and went to
the word space. The « ink extent » measured that, not the letters.

Measured since, on the note lines of 19 leaves (18 ... 211, the scan's
numbers; « folios » when first written), and on the body of 13 to 14
others as the control -- the body being, by the same
instruments, where it should be:

- **Word by word**, each word found on both sides (its edges by the gaps
  of its line): the span of 1453 roman words of the notes, 1925 against
  ours as built, median **1.000** (italic 1.032, bold 1.045; the body's
  roman 1.026). Letters and their spacing, together, are right.
- **Ink and white inside the words**, by a threshold on the photograph:
  the answer follows the threshold. 1925's ink per note letter is 1.186,
  1.082, 0.932 mm at 0.3, 0.4, 0.5, against ours 1.04; the notes against
  the body go from +9 % to -1 %. The photographs, 150 dpi, are saturated
  -- the 99th percentile of darkness is 0.96 on body and notes alike --
  and cannot part a 7.85 pt letter from its spacing by a threshold.
  Abandoned.
- **A regression** of each word's span on its letters and its gaps,
  `span = e·A + t·(n-1) + c`: c came out +0.57 mm in the notes and +0.58 in
  the body alike, which no change of font explains -- the model is wrong,
  not the notes. Abandoned.
- **Without a threshold: the two stems** of o, n and u, each located by its
  centroid in the column profile, which blur does not move. 1925 against
  ours: notes o 0.968, n 0.941, u 0.990 (468, 347, 218 letters); body o
  0.893, n 0.956, u 0.926 (443, 460, 254). Two faces of different design do
  not put their stems in the same place, so the figure that counts is the
  notes' against the body's: o +8 %, n -2 %, u +7 %. One letter against
  the other two, and none near 15 %.

So the notes keep their tracking, +78, and no extended font was made. (It
would have been done with copies of XCharter's metrics, every horizontal
dimension scaled, mapped onto the same outlines with `ExtendFont`: feasible,
and unneeded.) What the eye sees in 1925's notes -- denser, the letters
nearly touching -- is the ink: letterpress small type spreads, and the
photographs, saturated, cannot weigh a stroke (the darkness of a letter,
1925's against ours, is 0.998 in the notes and 0.881 in the body, but the
body's heavier strokes saturate more, which alone could make that
difference). The scan, at 300 dpi and in grey, could.

## Apple Books' search does not cross a line end

**THE SPACE WAS NOT MISSING: APPLE BOOKS READS A LINE END AS A LINE END,
AND ITS SEARCH DOES NOT CROSS ONE.** The commissioner searched folio 110's
« res- / pektez ed obediez » and Apple Books gave « respektezed obediez
sua gepatri », found only by typing « respektez »; the same at every soft
hyphen tried: folio 21's « repre- / zentar la ideo », 35's « pro- / menas
kun sua », 45's « ra- / diko e konstitucas ». The PDF has the space, a
space glyph in its place: pdftotext and pdfplumber read it. (These folios
were first written here as the scan's leaves, 114, 25, 39 and 49, four
higher: corrected to the printed numbers.)

Copied from Apple Books on the iPad, folio 21, across the soft hyphen and
an ordinary line end:

    ne suficus por reprezentar
    la ideo dil substantivo e ta dil pluralo, quale omna instante
    en l'Italiana

Apple Books reads the volume right, and does more than was asked: it takes
the soft hyphen away and carries « zentar » up to the line above, whole;
the next line begins at « la ». What it does not do is match a typed space
against a line end. « procedo por pluralo », across an ordinary line end of
the same page, no hyphen anywhere, is not found either. And its list of
results prints the line end as nothing, which reads as a lost space:
« reprezentarla ideo ».

**Tried before the copy settled it.** Each test was a copy of the volume
changed on folios 21, 35, 45 and 110 only, with not one pixel moved, each
searched on the iPad (29 November 2026):

| test | the break | Apple Books |
|---|---|---|
| 1 | soft hyphen, and a space glyph after it at the line's end | joined, « reprezentarla » |
| 2 | soft hyphen, the space after the resumed fragment written as two half spaces | joined, « reprezentarla » |
| 3 | the hyphen's ActualText the rest of the word, the fragment's empty | « reprezentar la ideo » not found |
| 4, folio 21 | soft hyphen, the fragment and its space one ActualText, « zentar » and a space | joined, « reprezentarla » |
| 4, folio 35 | soft hyphen, the space after the fragment read as U+00A0 | joined, « promenaskun » |
| 4, folio 45 | a plain hyphen, no ActualText, as before the soft hyphens | not found: the word is not joined |
| 4, folio 110 | the hyphen's ActualText empty | neither « respektez ed » nor « res pektez » |

So the soft hyphen does what it was put there for: without it (test 4,
folio 45) Apple Books does not join a word broken across two lines; with
it, the word is found whole. Nothing in the volume changes. A phrase that
crosses a line end cannot be found in Apple Books, hyphen or none, and no
form of the break tried here changes that: the line end is Apple's reading
of the page's geometry, and one line of the facsimile is one line of the
PDF.

## Amesar

**FOLIO 150'S NOTE ARGUES FOR « AMESAR » AND PRINTS « AMAR ».** Note (1)
of folio 150 (leaf 154) reads: « Nulu inklinesas komprenar : **amar** =
*esar amo*, ma komprenas lu kom *abreviuro* di **am(at)esar.** » The note
argues that the suffix -es- after a verbal root cannot mislead: nobody
takes **amesar** for « esar amo », everybody for « am(at)esar ». « amar »,
the plain infinitive, could be taken for neither. The commissioner ruled
(29 November 2026) that it reads « amesar ».

On the photographed spread (spread 78, its left page), the print has
« amar », bold, plainly: a typo of the original, not a misreading of the
transcription. Set by `\VUcorrige{amar}{amesar}` inside the bold run, the
1925 reading kept as the first argument; the ruling recorded in leaf 154's
note; one witness, 180 -> 181.

**What moved.** One line of one PDF page (page 152), at 100 dpi against
main's build, and no other; the line still within its measure, the same 62
boxes, `tools/hbox.txt` moving only in line numbers. `gramatiko.md`
492,514 -> 492,516 bytes, `temi/` 171,664 -> 171,666 (the note is quoted
under « pasivo »), `afixi/` 133,424 -> 133,426 (under -es-);
`temi/index.md`'s unnumbered bytes 249,435 -> 249,437; anchors, paragraphs,
notes and blocks unchanged. veraPDF 2a PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan],
check 2 OK.

## The pages set tight are letter-spaced

**THE TEXT UNDER « OPINIONI PRI IDO » GAPED, AND SO DID EVERY RUNNING LINE
OF THE PUBLISHER'S THREE PAGES.** The commissioner asked why leaf 4's
« Opinioni pri Ido » was so wide spaced. Leaves 4, 237 and 238 -- the
inside front cover, the end of the « Opinioni », the back cover -- are set
by `\VUpageSerre`, 8.26 pt on 7.90-7.95 pt, the notes' leading; their lines
are 1925's, one for one, on the volume's measure. Set without tracking,
their words came out narrower than 1925's, and TeX filled each line by
stretching its spaces: a median of 0.561, 0.533 and 0.531 em on the three
pages' justified lines, where the space at rest is 0.32 em (the body's
median: 0.319; the notes', letter-spaced at +78: 0.397). TeX said so itself
once: « Underfull \hbox (badness 1009) » on leaf 4's « Esas eroro
nepardonebla institucar, quale agis Esperanto, », the second quotation
under the title.

**Measured on the photographs**, word by word, each word's ink span at the
photograph's resolution, ours blurred and thresholded alike -- the method
that gives the notes, at +78, a ratio of 1.000 (median and summed, 1453
roman words): span 1925 / ours, roman words, at no tracking:

| | words | median | summed |
|---|---|---|---|
| leaf 4, the upper section | 216 | 1.074 | 1.061 |
| leaf 4, « Opinioni pri Ido » | 85 | 1.075 | 1.062 |
| leaf 237 | 141 | 1.070 | 1.038 |

At **+40** (`\VUtrackingSerre`): 1.000 median and 1.000 summed over the 453
words of both leaves; the word spaces 0.394, 0.363 and 0.377 em, between
the body's and the notes'. The « Opinioni » section was aligned on its own:
aligned with the whole page, its lines fell beyond the +-5 px the matching
of each line searches.

**Leaf 238 could not be measured on its photograph.** The back cover is
green paper, taken at an angle: its line pitch reads 18.72 px against the
volume's 16.40 (a scale of 1.142, where the book's pages give 2.00 +- 0.02
on their body lines and leaf 237 16.41 against 16.50), its width a scale of
some 1.125, and at either scale the paper's grain cut its words wrongly (50
words matched, ratios that move the wrong way when the tracking changes).
What the PDF itself measures: one line of the facsimile is one line of the
PDF, and its justified lines stretched their spaces like the other two at
no tracking (0.531 em) and come back with them at 40 (0.377). The same type,
set the same way; it takes the same value.

**How.** A microtype tracking context of its own, `serre`, at 40, opened
with `\lsstyle` by `\VUpageSerre`: the notes keep their 78. The lines that
set their own letter-spacing (`\VUcentre`, `\textls`) keep it; the titles
of leaf 4 come before the macro.

**Check 2 had to learn it.** pdftotext reads letter-spacing as a space
where the font changes: « S ro », « IX e », « Studien . », « Ido , »,
« tot ­ » -- nine on the three pages. The PDF has no space character at
any of them: pdfplumber reads « Sro », « (IXe) », « Studien. ». It is the
guess pdftotext already makes in the notes (« S ro Couturat », seventeen
times on `main`), and the notes are compared without their spaces for that
reason: the lines of a page set tight are now compared the same way, from
`\VUpageSerre` on.

**And leaf 237's note said the page was set at the running text's size.**
« The SIZE itself does not change: an x-height of 16-17 px, that of the
running text. The page is set tight, not in a smaller face. » 16-17 px is
the notes' x-height (1.329 mm, 15.7 px), not the body's (1.729 mm, 20.4
px), and `\VUpageSerre` sets 8.26 pt, not 10.2: corrected where it stands.

**What moved.** Three PDF pages at 100 dpi -- 2, 235, 236, the three leaves
-- and no other; the overfull boxes the same 21, the underfull one fewer;
`tools/hbox.txt` unchanged; pdfplumber's text of the three pages the same
characters (pdftotext: the nine guesses above). veraPDF 2a PASS; the
checks as on `main` [1 to 7; 8 to 12 raise without the scan], check 2 OK. The reading page and the Markdown
unchanged: they come from the transcription. Witnesses 181 -> 184.

**Not done, and seen on the way**: on leaf 4, 1925 leaves more white
between « Opinioni pri Ido. » and the first quotation than this volume
does -- some 6 mm against 3.4 between the title and the first line, read
on a crop, not measured on baselines; and 1925's title is a smaller,
letter-spaced grotesque, where ours is the bold serif. Neither is
touched here. (The white measured on the baselines and set
since: « The white under Opinioni pri Ido », below. The title's face
stays.)

## The white under Opinioni pri Ido

**THE « OPINIONI PRI IDO » SECTION SAT 3.7 mm TOO HIGH, AND ITS TITLE
0.8 mm.** The commissioner saw that the title of leaf 4's second section
lacked space underneath. Measured on the commissioner's photograph
(« Kompleta Gramatiko-003.png », its left page) on the BASELINES -- every
line the page shows, 42, each the row where its x-height band falls to
half, its scale the page's own line pitch, 16.396 px for 7.95 pt -- and
against the PDF's baselines:

| | ours - 1925 |
|---|---|
| the upper section, 29 lines | +0.14 bp (sd 0.27): right |
| « Opinioni pri Ido. » | -2.20 bp |
| the eleven lines below it | -10.48 bp (sd 0.09), every one |

The section's own pitch and paragraph whites were right: only the white
under the title was short, 8.57 bp from the title's baseline to the first
quotation's where 1925 has 16.85, and the title itself 2.20 bp high. The
title's ordinate goes 118.57 -> 119.35 mm, the white before the first
quotation (`\VUblanc`) 18.32 -> 28.84 pt. Neither value had a measurement
behind it: both came with the first upload. Measured again after: the
title +0.01 bp, the eleven lines within 0.16 bp.

**What moved.** One PDF page at 100 dpi (page 2, leaf 4), no other;
pdftotext's text the same lines (one blank line fewer between the title
and the first quotation); no box more or less; veraPDF 2a PASS; the checks
as on `main` [1 to 7; 8 to 12 raise without the scan]. The reading page and the Markdown start at leaf 8:
unchanged. Witnesses 184 -> 186 (181 -> 183 when written, before « The
pages set tight are letter-spaced » came in).

**Not touched**: the title's face. 1925 sets « Opinioni pri Ido. » in a
smaller, letter-spaced grotesque; ours is the bold serif. Its baseline
is now 1925's.

## The cover's emblem, redrawn

**THE COMMISSIONER ASKED FOR THE COVER'S EMBLEM CLEANED AND VECTORIZED.**
The emblem -- a white six-pointed star on a black disk, « IDO » in the
star, « LINGUO INTERNACIONA » / « DI LA DELEGITARO » round it, a ring
outside -- was the cut-out `ornaments/vignette-3.png`, 256 x 251 px for
22.38 mm, its black disk spotted with the grain of the green cover paper.
It is now `ornaments/vignette-3-trace.pdf`, drawn by `tools/emblem.py` from
that cut-out, and it is a REDRAWING: the preamble says so at
`\VUvignette`, and one `\renewcommand` lays the cut-out again.

**What is constructed.** The ring, the disk and the star are geometry,
measured on the cut-out, sub-pixel (the alpha's 0.5 crossing along each
ray):

| | |
|---|---|
| black disk | r 92.34 px, circle rms 0.33 px |
| ring | r 117.92-121.36 px, rms 0.60 and 0.52 |
| centres (disk, ring's two edges, star) | within 0.72 px of one another: one centre |
| star's twelve edges | straight lines, rms 0.12-0.31 px |

**The star is not a regular hexagram, and is not drawn as one.** Its
vertices, each the intersection of two fitted edges: the four side points
at +-27.2 degrees from the horizontal (not 30), r 88.64 px; the top and
bottom points at r 86.88; the inner corners at r 43.47 (horizontal) and
41.72 (diagonal) -- 0.48 of the points' radius, where two triangles would
give 0.577. The circles fit to 0.3-0.6 px, so the scan is not distorted:
this is the block. `tools/star.py` had found the same, « engraved by hand,
its points depart from their place by 1.1 to 2.9 degrees », and read it as
error around a regular star; measured edge by edge, the four side points
all lean the same way, by 2.2 to 3.9 degrees, and the star is symmetric
about its two axes to 1.4-2.4 px. It is drawn with that symmetry, each
vertex the mean of its mirror images. A regular hexagram on the same
centre and points would move the side points 4.3 px (0.4 mm) and the inner
corners 8.6 px.

**What is traced.** The lettering -- 1925's condensed grotesque, cut for
this block -- is not set in a font: the alpha enlarged four times
(bicubic), cut at half, traced by potrace (`potracer`). Its weight is
1925's: 2,880 px at half ink in the vector against 2,908 in the cut-out
(99 %); the cut-out's total alpha is 5 % more, its grey fringe and grain.

**What is grain.** A first cut dropped every black component under 12 px
and took two pieces of letters with the grain: the middle arm of
INTERNACIONA's first E, printed detached (9 px, 3.0 px from its stem) --
the E read as a C -- and the top of the N after it (4 px, 3.6 px away).
Now a component of 30 px is a letter, a smaller one of 4 px or more within
4 px of a letter a piece of it, and the rest grain: 34 specks of 1 to 6 px,
in the star's points and along the ring. The disk's own grain, and the
star's, go with the geometry.

**What moved.** The cover alone (PDF page 1, at 100 dpi), inside the
emblem's box; its centre within 0.06 mm of the cut-out's; the cover's text
the same. 2,157,787 bytes, 11 KB less. veraPDF 2a PASS; the checks as on
`main` [1 to 7; 8 to 12 raise without the scan]. The preamble's « the only place in the volume where the
transcription ... becomes a facsimile », written of the fleuron, was never
true -- the portrait and the emblem were cut from the scan too --
corrected where it stands. Witnesses 186 -> 189, one repointed (« vignette
asked for », now through `\VUvignette`).

**Then the lettering in a font.** The commissioner asked whether the
lettering could be set in a font. Measured letter by letter
(`letter_table` in `tools/emblem.py`): the legend is a REGULAR-WIDTH bold
grotesque -- an N 0.85 of its cap height wide, stems 0.19 (upper arc) to
0.22 (lower) of it -- on baselines at r 97.3 px (upper arc, the letters
standing on the inner circle) and 115.0 (lower, hanging from the outer),
cap heights 15.95 and 16.55 px; « IDO » is CONDENSED -- D 0.65, O 0.68,
stem 0.18, cap height 37 px.

| face | stem / cap | N | D | O |
|---|---|---|---|---|
| 1925, the legend | 0.19-0.22 | 0.85 | | |
| 1925, « IDO » | 0.18 | | 0.65 | 0.68 |
| Nimbus Sans Bold (Helvetica) | 0.206 | 0.81 | 0.83 | 0.96 |
| Nimbus Sans Narrow Bold | 0.171 | 0.67 | 0.70 | 0.79 |
| Roboto Bold | 0.205 | 0.81 | 0.77 | 0.85 |
| Roboto Condensed Bold | 0.203 | 0.70 | 0.65 | 0.72 |

Two first cuts, given up: six CONDENSED faces, each letter put where
1925's stands and stretched to 1925's width -- 1925's hand spacing came
with the positions (« DELE GIT ARO »), and the stretching, up to x1.6,
made the bold heavy; it was needed only because the legend's letters are
not condensed at all.

Set properly -- each face at its own width, each arc at 1925's cap height
and on its baseline, letter-spaced evenly from 1925's first letter's start
to its last letter's end, « IDO » centred on 1925's -- Helvetica and Roboto
were shown beside the cut-out and the trace. **The commissioner chose
Roboto**: Roboto Bold for the legend (+0.92 px between letters on the
upper arc, +3.40 on the lower, which 1925 spaces wider), Roboto Condensed
Bold for « IDO » (69.2 px against 1925's 67). `\VUvignette` lays
`ornaments/vignette-3-roboto.pdf`, 5,927 bytes: outlines only, no font
embedded (`pdffonts` lists none). The trace stays, one `\renewcommand`
away, and the cut-out with it. Roboto is under the Apache License 2.0.

## The fleuron, traced

**THE FLEURON THAT CLOSES THE TEXT CARRIED MORE GRAIN THAN INK.** Folio
232's printer's flower -- a waving stem, leaves, berries, a trefoil -- was
the cut-out `ornaments/fleuron-232.png`, 209 x 25 px for 17.70 mm: 956 px
of ink at half or more, 1,074 px of alpha under half, the paper's grey fog
round it. Asked which other images would gain by the emblem's treatment,
I answered the fleuron and not the portrait, which is a halftone that a
tracing would turn to blots; the commissioner asked for the fleuron
traced. It is now `ornaments/fleuron-232-trace.pdf`, by `tools/fleuron.py`,
laid through `\VUfleuronImage` -- the cut-out one `\renewcommand` away.

**Traced at half, as the emblem's lettering.** The alpha enlarged four
times (bicubic), cut at 0.5, traced by potrace. The cut keeps 1925's ink:
958.5 px of area against the cut-out's 972.5 px of alpha summed, grain
excluded (0.986); a cut at 0.35 would make it 1.129, at 0.25 1.239 -- the
whole flower thickened to join a stem. The grain goes by the cut alone:
nowhere more than 3 px from the ink does its alpha pass 0.13.

**The stem keeps its breaks.** At the left the 1925 stem thins under half
at x = 19, 22 and 30-31 (0.35-0.49) and fades at x = 23-25 (0.11-0.27):
worn type. Cut at half it comes back in the print's pieces. I first
called two of them -- 4 and 8 px -- stray specks of grain, to the
commissioner; they are the stem, and are kept.

**What moved.** One PDF page (234, folio 232) at 100 dpi, inside the
fleuron's box; its text the same; 4,790 bytes of outlines. veraPDF 2a
PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan]. Witnesses 191 -> 194.
## The portrait, descreened and restored

**THE PLATE'S SCREEN WAS AS FINE AS THE SCAN, AND THE FACE CAME OUT AS A
CHEQUER.** The portrait of leaf 7 was the cut-out
`ornaments/portrait-3.png`, 724 x 1066 px at 300 dpi. Its halftone screen,
measured by FFT, is a 45-degree screen of 2.94 px -- some 100 lines to the
inch -- and the scan resolved it dot by dot. Tracing it would have turned
it to blots; the commissioner asked for it descreened, and supplied
another print of the same photograph: an « In Memoriam Louis de Beaufront
» page, photographed (`ornaments/portrait-memoriam.jpg`, 1632 x 2532 px).
There the photograph is reproduced larger and cropped closer, the face
about twice the size under a screen of 3.58 px of that photograph -- 1.77
px of the plate's.

**The memorial cannot replace the plate: it lacks the plate's
background, shoulders and frame. It is used where it is better.**
`tools/portrait.py` writes `ornaments/portrait-3-restored.png`:

| | |
|---|---|
| registration | scale 0.495, no rotation (correlation 0.950 of both prints smoothed at 3 px), then a homography by ECC (0.944) |
| the memorial covers | 44 % of the plate: the head and chest |
| tones | 1925's: its local mean (8 px) wherever the memorial is used |
| detail | the memorial's, scaled by 1.003, the ratio of the two prints' contrast in the band 3-12 px, against the plate descreened only |
| agreement with 1925, smoothed at 3 px | mean -0.04, rms 3.3 grey levels |
| outside the memorial | the plate descreened (sigma 1.42), its moire notched, its dust taken out, smoothed but for its edges, its frame's edge cleaned, its grain matched to the memorial's |
| output | 1086 x 1599 px, 1.5 times the plate, the cut-out's box |

(The table as it stands after the seam below; first written, it gave 48 %,
1.007, a correlation of 0.948 and 0.941, and the plate outside the
memorial descreened at sigma 2.0.)

Given up on the way: SIFT feature matching between the two screens (28
inliers of 56, the memorial's whole page laid inside the plate); a crop
of the memorial with its white margin, which the local means took in and
drew as a pale frame; a 10 px seam, where the change of grain showed at
the memorial's corners -- now 40 px, all of it in background and jacket.
The plate outside the memorial was first descreened at sigma 1.42, the
screen's own cut, and kept a mottle of 4.7 grey levels where the composite
carries 1.3-2.3; 2.0 brought it to 2.2 -- and that was not enough: see
the seam, below.

`\VUportraitImage` lays the restoration, the cut-out one `\renewcommand`
away. The reading page lays it too: 32 levels of alpha there, not 8 -- the
halftone's grain bore eight, a continuous tone would come out in steps of
36 grey levels -- and its PNG is 106 kB against the halftone's 192
(116 kB as first restored).

**What moved.** One PDF page (5, leaf 7) at 100 dpi, inside the plate's
box; its text the same; the PDF 100,759 bytes heavier than `main`'s,
`index.html` 116,332 bytes lighter. veraPDF 2a PASS; the checks as on
`main` [1 to 7; 8 to 12 raise without the scan]. Witnesses 191 -> 197 (194 -> 200 once merged after the fleuron).

**The seam, seen by the commissioner.** « On the bottom (particularly
the bottom left) of the more detailed image, the transition makes it
quite obvious it is a composite. » It did, and by five things at once,
four of them measured on the plate:

| | the plate, as first restored | the memorial | the plate now |
|---|---|---|---|
| mottle, 2-12 px (std), jacket / background | 4.9 / 5.1 | 1.4-2.5 / 3.75 | 2.10 / 2.10 |
| fine grain, under 2 px of the output, jacket / background | 0.38 / 0.46 | 1.17 / 1.74 | matched, tone by tone |
| moire's grid, 33-48 px, strongest peak in the background | 35,504 | | 13,744 |
| light specks of dust, 14 grey levels off the 5 px median | 1,333 (and 201 dark) | | 0 |

And a fifth, the memorial's own: a light vertical scratch down
its photograph, 79 px from its left edge, +3.3 grey levels, +5 at the
bottom, which the fade laid straight into the bottom left. The plate's
mottle -- its screen beating against the scan's grid -- is taken out by a
bilateral filter (colour 9, space 5 px, three passes), which keeps the
shoulders and the frame line (104 % of their gradient) and the tones
(-0.27 grey level on average); the grid by three notches in the
spectrum; the dust by a median; the scratch by trimming the memorial 114
px on the left rather than 14, background and shoulder the plate has
anyway. Then the plate, smoother than the memorial, is given the
memorial's fine grain where it shows: noise of the memorial's spectrum,
its amplitude measured tone by tone on flat ground, no content drawn, the
seed fixed so the output is the same at every run.

Given up: the notch over the whole plate, which rang where the
photograph meets the white margin and drew a band along all four sides
(it is now faded in from 50 px inside the edge, full from 100); the
detail gain measured against the plate once smoothed, which turned the
memorial's detail down to 0.877 -- it is measured against the plate
descreened only, 1.003. The `make` rule now names the ornaments, which it
did not: the volume called itself up to date with the first restoration
laid in it.

**The frame's edge, seen once the seam was gone.** At the bottom left,
enlarged, white bites stood along the frame where the first restoration
had blurred them: the halftone reached the plate's edge unevenly, and
paper shows inside the white gap -- 14 to 48 % of the rows lighter by 8
grey levels at 4 to 10 px in, none from 12 -- and the rule has breaks,
one just above the bottom left corner. The bilateral filter keeps them as
edges, crisp. The dust filter never saw them: they join the gap, they are
not specks. A bite is short along the edge, where the gap and the tones
beside it are long: a grey opening 61 px along each side keeps the long,
and nothing within 11 px of the gap (faded out at 16) may stand lighter
than it by more than 4 grey levels; the rule and the gap are their own
median along the side. The band changes by more than 4 on 10.1, 5.6, 2.1
and 8.5 % of its pixels (left, right, top, bottom). The corners, where two
sides cross, are built from the two sides' profiles: the frame is nested
rectangles -- margin, rule, gap, photograph -- and a pixel's layer is the
outermost either side gives it.

Given up on the way: the median along the side as the reference (it takes
in the bites where they run on, along the bottom); a 25 px opening (the
bottom's fringe survived it); the corners left alone (1925's bite and
broken rule at the bottom left became a square knot where both sides
stopped), then mitred (diagonal joins: the two sides' profiles differ by a
pixel). And the gap first taken as the lightest column from 5 px in: the
frame is not square in the cut-out's box -- its gap lies 11 to 7 px from
the left edge, 8 to 13 from the right, top to bottom -- and at the bottom
right the margin, 6 px deep, was taken for it. The gap is now the light
line after the rule, fitted straight.

The PNG goes 1,345,387 -> 1,306,439 bytes.

## PDF/A-1a

29 November 2026. The commissioner: « What makes it impossible for this PDF
to be PDF/A 1-a instead of PDF/A 2-u? », then « Do we really gain from
PDF/A-2u? I see no valid reason not to switch to PDF/A-1a ». The volume was
PDF/A-2a by then, not 2u.

**Nothing made it impossible any more.** veraPDF 1.28.2, flavour 1a, on the
volume as it was: 131 rules of 135 passed, four failed, each once.

| rule | what | why |
|---|---|---|
| 6.4-2 | an image with a soft mask | the restored portrait, black ink with its coverage in the alpha |
| 6.4-3 | a transparency group on page 5 | pdfTeX's, for that soft mask |
| 6.1.4-3 | a cross-reference stream | `tools/compact.py`'s object streams, a PDF 1.5 feature |
| 6.7.11-2 | `pdfaid:part` 2 | the label |

« PDF/A-1 is out of reach: the three plates carry a soft mask » stood in
`tools/pdfa.py`, the preamble and this journal; it was true until the
emblem and the fleuron were redrawn as vectors that afternoon. The
tagging passed as it is.

**What PDF/A-2 gave this volume was its object streams**, 452 KB: what PDF
1.4 cannot compress is the structure tree, the annotations and the page
dictionaries, 375 KB of objects already written tersely, and their
cross-reference table. And three entries newer than PDF 1.4 are in the
file, which PDF 1.4 tells a reader to ignore and veraPDF accepts:
/ActualText in a marked-content property list (PDF 1.5) -- the 908 soft
hyphens and folio 100's « ∛2 » --, /Tabs on the pages with links, /Scope
on a table's header cells. A reader of PDF 1.4 alone would read a soft
hyphen as the hyphen it draws, as every reader did before the tags.

**Done.**
- the portrait grey on white, opaque (`tools/portrait.py`): the PNG
  1,306,439 -> 675,836 bytes, the image in the PDF 802,383 -> 674,795;
- `tools/html.py` takes the portrait's ink from the image laid on white
  and inverted, the alpha of a cut-out and the grey of the restoration
  alike -- read as before, an alpha of 255 throughout, the restoration
  would have been a block of ink;
- `\pdfminorversion=4`, `\pdfobjcompresslevel=0` in the preamble: pdfTeX
  writes PDF 1.4, and packs nothing;
- `PART = '1'` in `tools/pdfa.py`, which `tools/compact.py` follows (object
  streams only from part 2 on) and `tools/verapdf.sh` too (it validates
  the flavour declared, level A);
- the three cut-outs a `\renewcommand` away, the emblem's, the fleuron's,
  the portrait's, are PNGs with an alpha: laid again, they would take the
  volume out of PDF/A-1. Said in the preamble.

**What moved.** veraPDF 1a: PASS. The header `%PDF-1.4`. The volume
2,245,366 -> 2,566,314 bytes, 320,948 heavier: the loose objects, less
the portrait's 127,588. At 100 dpi 235 pages identical to `main`'s; page
5, the portrait, differs on 84,895 px by 1 or 2 grey levels of 255 --
opaque grey drawn where ink and its mask were. The text of all 236 pages
identical (pdftotext). Everything in the volume is now DeviceGray, the
output intent kept: PDF/A-1 admits DeviceGray under one. The reading
page's portrait differs in 3 px of 622,050, one step of its 32 levels.
The checks as on `main` [1 to 7; 8 to 12 raise without the scan]. Witnesses 200 -> 206.

## Be, ce, de, fe

**FOLIO 15 NAMES THE LETTER B « BÉ », AND NO OTHER WITH AN ACCENT.** The
end of PRONUNCO DIL KONSONANTI E DIGRAMI (leaf 19): « La nomi di la literi
esas, por la vokali, lia sono ipsa : **a, e, i, o, u**, e por la
konsonanti, lia *sono* sequata da e (*é* F.) : **bé, ce, de, fe, ge, he,
ke... que... we, xe, ye, ze.** » The bracket gives the French « é » as the
sound of the e; the names are written with a plain e, all but the first.
The commissioner ruled (29 November 2026): « be, ce, de, fe ».

On the photographed spread (spread 10, its right page), enlarged five
times, the print has the accent over the e of « bé », and over no other
name: a typo of the original, not a misreading of the transcription. Set by `\VUcorrige{bé}{be}` inside the bold run,
the 1925 reading kept as the first argument; the ruling recorded in leaf
19's note; one witness, 206 -> 207.

**What moved.** 8 pixels of one PDF page (page 17), at 100 dpi against
`main`'s build: the accent. The line is its paragraph's last, set
ragged, and nothing else on it moves. `gramatiko.md` 492,516 -> 492,515
bytes (« é » is two bytes in UTF-8); `chapitri/` the one chapter;
`temi/` and `afixi/` unchanged, neither quoting the passage; anchors,
paragraphs, notes and blocks unchanged.

## A full stop for folio 16's note (4)

**FOLIO 16'S LAST NOTE ENDS ON A COMMA, AND ENDS THERE.** Note (4) of
folio 16 (leaf 20), on the call « Kande **au**, **eu** formacanta
diftongo (4) renkontresas kom silabo prelasta », reads in full « Videz
p. 12, ye la 2-ma alineo, ». The commissioner ruled (29 November 2026) that it
reads « alineo. ».

On the photographed spread (spread 11, its left page), enlarged five
times, the print has the comma; and the note does not run on: folio 17's
notes open on a note (1) of their own. The transcription had it as
printed, so it is a typo of the original, as folio 74's note (1) was (« Two
full stops »): set by `\VUcorrige{,}{.}`, the ruling recorded in leaf
20's note; one witness, 207 -> 208.

**What moved.** 8 pixels of one PDF page (page 18), at 100 dpi against
`main`'s build: the comma become a stop, at the end of a short line.
`gramatiko.md` the same 492,515 bytes, a stop for a comma; the one chapter
in `chapitri/` (ACENTO TONIKA); `temi/` and `afixi/` unchanged; anchors,
paragraphs, notes and blocks unchanged. `tools/hbox.txt`: the same nine
boxes, each five lines further down, after the five lines of leaf 20's
note. veraPDF 1a PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan].

## The Finno-Ugric group in quotation marks

**FOLIO 188 NAMES A GROUP OF LANGUAGES IN BRACKETS, AS IF IT WERE A GLOSS.**
GENRO E MASKULISMO (Apendico 3-ma, leaf 192), reporting Meillet: « La genro
ne existas en la grupo (Finno-ugriana), en la Turka. » The bracket reads as
an aside; what it holds is the group's name. The commissioner ruled (29
November 2026): « la grupo « Finno-ugriana » ».

On the photographed spread (spread 97, its left page), enlarged three
times, the print has the brackets: the transcription had them as printed.
Set by two `\VUcorrige`, `\VUcorrige{(}{« }` and `\VUcorrige{)}{ »}`, the
spaces inside the guillemets the book's own; the ruling recorded in leaf
192's note; one witness, 208 -> 209.

**What moved.** One line of one PDF page (page 190), at 100 dpi against
`main`'s build: 2,042 px, the line re-spaced to take the two wider marks
-- TeX reported no box for it. `gramatiko.md` 492,515 -> 492,523 bytes,
each guillemet two bytes and its narrow no-break space three where each
bracket was one; `chapitri/` the one chapter. `temi/index.md`'s
unnumbered blocks 249,437 -> 249,439: **that figure counts characters,
not bytes**. `temi.py` sums `len()` of the blocks' text, as Python counts
a string, and the page calls them « okteti », CLAUDE.md « bytes »; which
is also why « bé » -> « be » moved it not at all. Recorded; the label left
as it is until the commissioner says. [Relabelled « signi » on 5 December 2026,
the commissioner agreeing: see « Signi », at the end.] `temi/`'s topic files and `afixi/`
unchanged; anchors, paragraphs, notes and blocks unchanged.
`tools/hbox.txt`: the same boxes after leaf 192, five lines further down.
veraPDF 1a PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan].

## Vira, virina

**FOLIO 191'S NOTE (3) SETS ONE PAIR AGAINST ANOTHER, AND PRINTS ONLY THE
SECOND WITH ITS COMMA.** Couturat, quoted in note (3) of folio 191 (leaf
195), mocks Zamenhof's « speciale viraj »: « (Remarkez la ridinda uzo di
*vira* / *virina* vice *maskula, femina* : ica uzo duras ankore nun :
*bovo-viro!*) ». « maskula, femina » has its comma; « vira virina », across
the line end, has none. The commissioner ruled (29 November 2026):
« vira, virina ».

On the photographed spread (spread 98, its right page), enlarged five
times, the line ends at the margin on « vira », no comma after it: the
transcription had it as printed, so it is a typo of the original. Set by
`\VUcorrige{}{,}` inside the italic, as « maskula, » has its comma; the
ruling recorded in leaf 195's note; one witness, 209 -> 210.

**What moved.** One line of one PDF page (page 193), at 100 dpi against
`main`'s build, 1,855 px: the line, full to the margin, re-spaced to take
the comma -- TeX reported no box for it. `gramatiko.md` 492,523 -> 492,524
bytes (« *vira,* *virina* »); `chapitri/` the one chapter;
`temi/index.md`'s unnumbered blocks 249,439 -> 249,440 characters;
`temi/`'s topic files and `afixi/` unchanged; anchors, paragraphs, notes
and blocks unchanged. `tools/hbox.txt`: the same boxes after leaf 195, six
lines further down. veraPDF 1a PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan].
## Ankau

**ZAMENHOF'S « ANKAÙ » ON FOLIO 191, RULED A THIRD TIME: « ANKAU ».** Note
(3) of folio 191 (leaf 195) quotes Zamenhof's *Pri reformoj en Esperanto*:
« Pripensinte tiun chi proponon, mi trovis ke *ghi estas ne sole tre
logika sed ankaù tre oportuna.* » The quotation is in Zamenhof's
substitute spelling for presses without his accented letters -- « ch »,
« gh » for ĉ, ĝ -- which writes ŭ as a plain u; the printer of 1925 set
« ankaù », a grave accent that belongs to neither spelling. Ruled
« ankaŭ » on 27 November, then kept as printed (« « ŭ », built and then
withdrawn »); the commissioner ruled (29 November 2026): « ankau ».

On the photographed spread (spread 98, its right page), enlarged three
times, the print has the grave accent. Set by `\VUcorrige{ankaù}{ankau}`
inside the italic run; the h-digraphs stay as printed, the ruling of 27
November on them unchanged. Leaf 195's note gains the third ruling, its
first two kept as written; one witness, 209 -> 210 (210 -> 211 once merged
after « Vira, virina »).

**What moved.** 6 pixels of one PDF page (page 193), at 100 dpi against
`main`'s build: the accent, on a line that does not re-space. `gramatiko.md`
492,523 -> 492,522 bytes (492,524 -> 492,523 once merged after « Vira,
virina »), « ù » two bytes and « u » one; `chapitri/` the
one chapter; `temi/index.md` unchanged, its unnumbered blocks counted in
characters; `temi/`'s topic files and `afixi/` unchanged; anchors,
paragraphs, notes and blocks unchanged. `tools/hbox.txt`: the same boxes
after leaf 195, five lines further down. veraPDF 1a PASS; the checks as on
`main` [1 to 7; 8 to 12 raise without the scan].

## Puêri, opiniôno

**FOLIO 16 OPENS ON A LIST OF ACCENTED WORDS, EVERY ONE WITH ITS COMMA BUT
ONE.** The examples of the tonic accent, continued from folio 15 (leaf
20): « **skribôr; fenêstro, bovîno, malâda, trôno, mêa, puêri opi-** /
**niôno**, e. c. » The commissioner ruled (29 November 2026): « puêri,
opiniôno ».

On the photographed spread (spread 11, its left page), enlarged eight
times, a crease of the photographed page runs from above the line down
through the place, right after the « i » of « puêri ». Under it the line
is thin, and there is no comma's head -- after « mêa, », a few millimetres
before, the comma's head is as large as the dot of an i, and plain. So
read: no comma in the print, a typo of the original, not a misreading of
the transcription. The crease makes it a reading, not a certainty: to be
confirmed on the 300 dpi scan when it is at hand, which would make it a
misreading if a comma shows. [It shows, and not on the scan: on the
commissioner's close photograph of the page, 5 December 2026. A
misreading; see « The comma after puêri is printed ».] Set by `\VUcorrige{}{,}` inside the bold
run; the ruling, and the crease, recorded in leaf 20's note; one witness,
211 -> 212.

**What moved.** One line of one PDF page (page 18), at 100 dpi against
`main`'s build, 1,921 px: the line, full to the margin and broken on
« opi- », re-spaced to take the comma -- TeX reported no box for it.
`gramatiko.md` 492,523 -> 492,524 bytes; `chapitri/` the one chapter
(ACENTO TONIKA); `temi/` 171,666 -> 171,667 bytes, the list being quoted
under « infinitivo »; `temi/index.md` and `afixi/` unchanged; anchors,
paragraphs, notes and blocks unchanged. `tools/hbox.txt`: the same nine
boxes, eight lines further down. veraPDF 1a PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan].

## Da J. Guignon, da L. de Beaufront e L. Couturat

**TWO FRENCH WORDS IN THE IDO LIST OF THE BACK COVER.** The publisher's
list on leaf 238 names every author with « da » and joins two with « e »
-- « da L. H. Dyer », « da prof. Paolo Lusana », « da K. Feder e Fr.
Schneeberger » -- but for two notices: « *Lexique-Manuel Ido-Français*, par
J. Guignon » and « *Dictionnaire Français-Ido*, 600 pag., da L. de
Beaufront et / L. Couturat ». The commissioner ruled (1 December 2026):
« da J. Guignon », « da L. de Beaufront e L. Couturat ».

On the photographed back cover, enlarged three times, the print has
« par » and « et »: the transcription had them as printed. Set by
`\VUcorrige{par}{da}` and `\VUcorrige{et}{e}`, as « et » was set « e » at
folio 129 (« *Decidi*, 647 e 648 »); the ruling recorded in leaf 238's note;
two witnesses, 212 -> 214.

**What moved.** Two lines of one PDF page (page 236), at 100 dpi against
`main`'s build, 3,352 px: each line, justified on the letter-spaced page,
re-spaced to its shorter word -- TeX reported no box for either. Leaf 238
is outside the reading page and the Markdown: `index.html`, `gramatiko.md`,
`chapitri/`, `temi/` and `afixi/` do not move, nor does `tools/hbox.txt`.
veraPDF 1a PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan].

## Sro Camille

**FOLIO 8 PRINTS « SRO » IN LOWERCASE, AND THE TRANSCRIPTION SET IT IN
SMALL CAPITALS.** The end of the AVERTO (leaf 12) thanks « Sro Camille
Chandelliez ». The transcription had `\textsc{Sro Camille Chandelliez}`,
which sets « SRO » in small capitals with the name; leaf 12's note said
why: « « Sro » is in SMALL CAPITALS on this page, not superior as
everywhere else in the volume ». The commissioner (1 December 2026): « Sro
CAMILLE instead of SRO CAMILLE ».

On the commissioner's photographed spread (Drive, « Kompleta
Gramatiko-007.png », the left page), enlarged ten times: a capital S,
then a lowercase r with its ear and an o of the x-height of « hike »'s e,
on the baseline -- neither superior, as the book sets « S^ro » 48 times
elsewhere, nor small capitals; only « Camille Chandelliez » is. The note
was wrong, and the transcription with it: a MISREADING, corrected in the
transcription, `hike Sro \textsc{Camille Chandelliez}`, and the note
corrected where it is written. One witness, 214 -> 215.

**What moved.** One line of one PDF page (page 10), at 100 dpi against
`main`'s build, 2,131 px: « Sro » in lowercase, the line re-spaced; its
text unchanged, the small capitals having read « Sro » already. TeX
reported no box. `index.html`: the small-capital span starts at
« Camille »; `gramatiko.md`, which carries no small capitals, and
`chapitri/`, `temi/`, `afixi/`, `tools/hbox.txt` unchanged; anchors,
paragraphs, notes and blocks unchanged. veraPDF 1a PASS; the checks as on
`main` [1 to 7; 8 to 12 raise without the scan].

## Kunfuze

**FOLIO 12 SAYS « KONFUZE » WHERE ITS SOURCE SAYS « KUNFUZE ».** The end of
PRONUNCO DIL VOKALI (leaf 16): « Du sama vokali sucedanta (*ii, ee, oo*)
devas ne ligesar konfuze, ma pronuncesar separite : **alopatiisto, antee,
heroo.** To esas explicite fixigita dal decidi akademiala 815 e 816
(*Progreso*, V, 723). » Two like vowels are not to be run together
(« kunfuze », fused) but pronounced apart; « konfuze », confusedly, is
another word. The commissioner checked the source the paragraph cites and
ruled (1 December 2026): « ligesar kunfuze ».

On the photographed spread (spread 9, its left page), enlarged five
times, the print has « konfuze »: the transcription had it as printed, a
typo of the original. Set by `\VUcorrige{konfuze}{kunfuze}`; the ruling
recorded in leaf 16's note; one witness, 215 -> 216.

**What moved.** One line of one PDF page (page 14), at 100 dpi against
`main`'s build, 1,422 px: the line re-spaced to its new letter -- TeX
reported no box. `gramatiko.md` the same 492,524 bytes, a u for an o;
`chapitri/` the one chapter (PRONUNCO DIL VOKALI); `temi/` and `afixi/`
unchanged; anchors, paragraphs, notes and blocks unchanged.
`tools/hbox.txt`: the same nine boxes, six lines further down. veraPDF 1a
PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan].

## The e after "sequata da" is bold

**FOLIO 15 NAMES THE CONSONANTS BY THEIR SOUND FOLLOWED BY E, AND THE E IS
BOLD.** The end of PRONUNCO DIL KONSONANTI E DIGRAMI (leaf 19): « La nomi
di la literi esas, por la vokali, lia sono ipsa : **a, e, i, o, u**, e por
la konsonanti, lia *sono* sequata da e (*é* F.) : **be, ce, de, fe...** »
The transcription read the e after « da » roman; the commissioner (1
December 2026): it should be bold.

Not decided on the strip. On the photographed spread (spread 10, its
right page), every glyph of the line cut out and its ink measured within
the line:

| e | ink, px | ink sum |
|---|---:|---:|
| bold, « **a, e,** » | 39 | 27.6 |
| after « da » | 40 | 28.1 |
| roman, « e por » | 35 | 23.9 |
| roman, « sequata » | 30 | 20.0 |

and enlarged twelve times, side by side, it has the bold e's stroke. The
print has it bold, the letter the sentence names, as the vowels are bold
on the same line: a MISREADING of weight, corrected in the transcription,
`sequata da \VUgras{e}`; recorded in leaf 19's note; one witness, 216 ->
217. The « F. » in the same bracket looks heavy too on the photograph;
not measured -- no other capital F of the page could be singled out to
measure it against -- and not changed. [Settled 5 December 2026 by the
commissioner: « The F. is Roman », as transcribed. Recorded in leaf 19's
note; nothing else moves.]

**What moved.** One line of one PDF page (page 17), at 100 dpi against
`main`'s build, 1,411 px: the bold e, the line re-spaced -- TeX reported no
box. `gramatiko.md` 492,524 -> 492,528 bytes, « **e** »; `chapitri/` the
one chapter; `temi/`, `temi/index.md` and `afixi/` unchanged; anchors,
paragraphs, notes and blocks unchanged. `tools/hbox.txt`: the same nine
boxes, eight lines further down. veraPDF 1a PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan].

## L'infinitivo en -ar

**FOLIO 16'S NOTE (1) SETS « EN » ROMAN AND « -AR » BOLD, WITH NO SPACE
BETWEEN.** The note's second paragraph (leaf 20): « En la Hispana,
Italiana, Portugalana lingui, l'infinitivo en-ar recevas la acento. Ido
imitas ta lingui e, pro analogeso, extensas ta acentizo a sua cetera
infinitivi : **-ir, -or**. » The transcription had « **en-ar** » bold
whole. The commissioner (2 December 2026): « infinitivo en -ar », « -ar »
bold and « en » roman.

On the photographed spread (spread 11, its left page), each glyph of the
note's lines cut out and its ink measured -- coarse, the note's letters
some 5 px high on the photograph:

| glyph | ink, px | ink sum |
|---|---:|---:|
| a of « en-ar » | 35 | 24.4 |
| roman a, « a sua » | 23-24 | 14.2-15.7 |
| e of « en-ar » | 23 | 14.5 |
| bold r of « -or » | 27 | 18.0 |

The a is a bold's, the e a roman's; enlarged ten times, « en » has the
stroke of the roman « entizo » and « ar » that of the bold « -ir, -or ».
A MISREADING OF WEIGHT, corrected in the transcription: « en » roman,
« -ar » bold. The space is another matter: 1 to 2 px between n, hyphen
and a, against 13 for the word space before « en » -- the print has
none, and the commissioner's « en -ar » corrects it: a TYPO OF THE
ORIGINAL, set by `\VUcorrige{}{ }`. Both recorded in leaf 20's note; one
witness, 217 -> 218.

**What moved.** One line of one PDF page (page 18), at 100 dpi against
`main`'s build, 1,782 px: « en » roman, the space, « -ar » bold, the line
re-spaced -- TeX reported no box. `gramatiko.md` 492,528 -> 492,529 bytes,
« en **-ar** »; `chapitri/` the one chapter; `temi/` 171,667 -> 171,668,
the note quoted under « infinitivo »; `temi/index.md` and `afixi/`
unchanged; anchors, paragraphs, notes and blocks unchanged.
`tools/hbox.txt`: the same boxes, ten lines further down. veraPDF 1a
PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan].
## Tênua; îlua, êlua, sêxue

**FOLIO 16'S TWO LISTS OF THE ACCENT RULE: THE I-LIST GIVES ONE WORD OF
EACH ENDING, THE U-LIST -UO TWICE.** Leaf 20, after the Academy's decision
quoted: « « Ma en plursilaba radiki, **i** e **u** nemediate avan vokalo ne
darfas recevar l'acento » : **Kâspia, râdie, fîlii, mistêrio; tênua; îlua,
êlua, sêxuo, stâtui, lînguo** (1). » The i-list runs -ia, -ie, -ii, -io; the
u-list prints -uo twice. The commissioner ruled (3 December 2026): « tênua;
îlua, êlua, sêxue », the u-list answering the i-list, -ua, -ue, -ui, -uo.

The ruling first read « tênua, îlua, êlua, sêxue », the semicolon after
« tênua » made a comma, and was so set; the commissioner withdrew that half
the same day -- « it is indeed tênua; » -- and the semicolon stays, as
printed.

On the photographed spread (spread 11, its left page), enlarged five
times, the print has « sêxuo »: the transcription had it as printed, a typo
of the original. Set by `\VUcorrige{sêxuo}{sêxue}` in the bold run;
recorded in leaf 20's note, the withdrawn comma with it; one witness,
217 -> 218 (218 -> 219 once merged after « L'infinitivo en -ar »).

**What moved.** One word of one PDF page (page 18), at 100 dpi against
`main`'s build, 784 px -- TeX reported no box. `gramatiko.md` the same
492,528 bytes, an e for an o; `chapitri/` the one chapter (ACENTO TONIKA);
`temi/`, `temi/index.md` and `afixi/` unchanged; anchors, paragraphs, notes
and blocks unchanged. `tools/hbox.txt`: the same nine boxes, nine lines
further down. veraPDF 1a PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan].

## Merkûrdio

**FOLIO 16 NAMES SEVEN DAYS AND LISTS SIX.** Leaf 20: « Ma, pro ke la nomi
di la sep dii semanala ne esas kompozaji (quale *festo-dio, ca-die*) li
recevas la acento sur la silabo qua preiras *di* e qua esas reale la
prelasta. On do pronuncas : **sûndio, lûndio, mârdio, jôvdio, venêrdio,
satûrdio** (3). » Wednesday is missing; note (3), called from this list,
names « merkurdio » among the five days named after the heavens. The
commissioner asked whether it made sense to add it, and ruled it added
(3 December 2026): « merkûrdio », accented as the paragraph's own rule
wants, between « mârdio » and « jôvdio ».

**The line did not take it.** Trial builds, none kept: with the word the
line is 96.78 mm on the 92.15 mm measure, 12.8 pt overfull with every
space at its least. One line of 1925 being one line of the volume, the
line is tracked:

| tracking | line, mm | box warning | word spaces |
|---:|---:|---|---|
| 0 | 96.78 | overfull | at their least |
| -20, -21 | 92.70, 92.50 | overfull | at their least |
| -22 | 92.30 | none | 1.57 pt, against 3.46 on the line above |
| -25 to -40 | 92.19-92.28 | none | squeezed, the line full |
| -45 | 91.17 | none | natural |

I first proposed « about 2 % narrower (-25) », « barely visible »: the
renderings showed it was not -- the letters near natural, the spaces
collapsed, « sûndio,lûndio, ». Shown both, the commissioner chose -45:
the spaces natural, the letters 4.5 % tighter. As built, the gaps between
the line's words measure 2.74 pt, the tracking taking its kern on each
side of the space. The tracking belongs to the correction, so the whole
line is the `\VUcorrige`: 1925's line untracked as its first argument,
the tracked line with « merkûrdio » as its second.

**And a full stop in note (3).** Checking the note: « e per la 5
*sundio, lundio. merkurdio, jovdio, venerdio* ». Never recorded; put to
the commissioner, ruled a comma. On the photographed spread (spread 11),
where commas and stops look alike at the note's size, the marks measured
against their local baseline: the mark after « lundio » is 3 px high and
reaches 1 px below it, the line's three commas 4 px, reaching 3 -- a full
stop in the print, a typo of the original. Set by `\VUcorrige{.}{,}`.
Both recorded in leaf 20's note; two witnesses, 219 -> 221.

**What moved.** Two lines of one PDF page (page 18), at 100 dpi against
`main`'s build -- TeX reported no box. `gramatiko.md` 492,529 -> 492,541
bytes, « merkûrdio, »; `chapitri/` the one chapter (ACENTO TONIKA);
`temi/`, `temi/index.md` and `afixi/` unchanged; anchors, paragraphs,
notes and blocks unchanged. `tools/hbox.txt`: the same boxes, 24 lines
further down. veraPDF 1a PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan].

## Satûr- / dio

**THE -45 LINE READ TOO TIGHT.** The commissioner, on « Merkûrdio »: « The
new line feels weird compared with the rest of the book. The text is too
tight since merkûrdio was added. » The line is 4.6 % longer than the
measure with the word in it, and that has to go somewhere: into the
letters (-45, letters 4.5 % tighter), into the spaces (-22, spaces 1.6
pt), onto another line, or nowhere, by not adding the word. Put to the
commissioner, who chose another line.

**Folio 16 had no room for one.** Measured on the PDF: the body's last line
(« ... kun la chefa ») ends 11.8 pt above the note rule, and the notes
already reach 462.9 pt down a page of 515.9. A new body line, one leading
of 9.99 pt, would have left 1.8 pt above the rule. So the rule and the
four notes move down that one leading: `\VUnotes{\VUcorrige{108.07mm}{
111.58mm}}`, 3.51 mm; the white above the rule stays 11.8 pt, and the
notes end at 472.8 pt, 15 mm above the foot of the page.

**The list on two lines, broken in the word.** First set ragged after
« venêrdio, » (`\hfil\nl`), « satûrdio (3). » on a line of its own; the
commissioner then pointed out the room left on the first line, and
proposed the word divided, « sa- / tûrdio » or « satûr- / dio ». Trial
builds, the first line justified: « satûr- » sets its word spaces at 4.37
pt, « sa- » at 6.58, the natural 3.19 -- and « satûr- / dio » divides the
word where note (3), on the same page, divides it, « satur(o)dio ». Set so,
by the transcription's own line-end hyphen, `\cc`: « **sûndio, lûndio,
mârdio, merkûrdio, jôvdio, venêrdio, satûr-** / **dio** (3). » Both
changes are in `\VUcorrige`, so that giving `#1` brings back 1925's line
and 1925's rule. It is the first place where one line of 1925 is two in
the volume; the ruling says so, in leaf 20's note, in which the -45
paragraph is corrected where it was written. The witness of the -45 line
is repointed to the two lines; one witness more for the rule, 221 -> 222.

**What moved.** One PDF page (page 18), at 100 dpi against `main`'s build:
the list's two lines, and the rule and notes below them, lowered. The
Markdown reads « satûrdio » whole, one bold run: `gramatiko.md` the same
492,541 bytes as on `main` (the ragged form had made it two runs, 492,545);
`chapitri/` the one chapter; `temi/`, `temi/index.md` and `afixi/`
unchanged; anchors, paragraphs, notes and blocks unchanged. TeX reported
no box. The checks as on `main` [1 to 7; 8 to 12 raise without the scan] but their line count, 9,101 -> 9,102, the
line added. veraPDF 1a PASS.

## Orsù among the Italian

(3 December 2026.) Folio 93, note (2), gives the equivalents of the
interjection **Nu**: « … F. *eh bien! allons!* --- I. *ebbene! andiamo!*
--- S. *orsu! pues!* ». « Orsù » is Italian, « come on! », and the print
gives it unaccented under the Spanish label. Ruled on 27 November
(« Foreign words misformed in the print »): the accent set, « orsù »,
« left where the author put it »; kept so at the second look (« Rulings
looked at again, on the book »). The
commissioner now rules it moved to the Italian, where the word belongs.

**Where in the Italian.** At the end of the Italian equivalents, « I.
*ebbene! andiamo! orsù!* --- S. *pues!* »: the word crosses the « --- S. »
and nothing else moves, the Spanish left with its one word. The
commissioner named no place; the head of the list, « I. *orsù! ebbene!
andiamo!* », would have moved two words to move one.

**Set by two `\VUcorrige`.** `\VUcorrige{}{ orsù!}` at the end of the
Italian run and `\VUcorrige{orsu! }{}` at the head of the Spanish one, the
second replacing the 27 November `\VUcorrige{orsu}{orsù}`: giving `#1`,
the line is 1925's « S. *orsu! pues!* » again, unaccented. Both inside
their `\textit`, so the Markdown reads one italic run each,
« *ebbene! andiamo! orsù!* », « *pues!* ». The earlier rulings corrected
where they are written: leaf 97's note, the table of « Foreign words
misformed in the print » and the second look. One witness, 222 -> 223.

**What moved.** The same characters in another order: one line of one
PDF page (page 95), at 100 dpi against `main`'s build, from « andiamo! »
to « pues! », whose end does not move; TeX reported no box.
`gramatiko.md` 492,541 bytes, unchanged; `chapitri/` the one chapter
(INTERJECIONI), rearranged; `temi/`, `temi/index.md` and `afixi/`
unchanged; anchors, paragraphs, notes and blocks unchanged.
`tools/hbox.txt`: the same boxes, 5 lines further down. veraPDF 1a PASS;
the checks as on `main` [1 to 7; 8 to 12 raise without the scan].

## Maskulo plu multe kam femino

(3 December 2026.) Folio 22, § 11: « La genro (gramatikala) ne existas en
Ido. … Altravorte, la sexuo di ta ento restas nedeterminita : **infanto**
ne indikas maskulo plu multe kam **femino**; e tale pri omna substantivi
di ento anmoza. » The commissioner: none of the words in « maskulo plu
multe kam femino » is bold. The transcription had « femino » bold, the
only one of them.

**Measured, not seen.** On the photographed spread (spread 14, left page),
the two lines enlarged four times, cubic, thresholded (Otsu) and thinned;
each word's mean stroke is its ink area over its skeleton length:

| word | line | stroke, px |
|---|---|---:|
| **infanto** | 1 | 1.79 |
| nedeterminita, ne, indikas, maskulo, plu, multe | 1 | 1.51-1.63 |
| femino | 2 | 1.53 |
| tale, pri, omna, substantivi, ento | 2 | 1.47-1.63 |

« femino » is with the roman words, well below « infanto ». The letters
agree, at actual size: its « o » 34 px of ink area against 42 for
« infanto »'s and 31-36 for the roman o's of the two lines; its « n » 48
against 52 and 49-50. As a control, the « Exemple : » line of § 12, whose
bold is not in doubt, measured the same way: « infanto », « finko » 1.97
and 2.12, the roman words 1.45-1.68 -- with « kato » at 1.65, which is why
one word is never decided on its own figure but against its own line. A
MISREADING of weight, corrected in the transcription; « infanto » stays
bold. Recorded in leaf 26's note; one witness, 223 -> 224.

**What moved.** One line of one PDF page (page 24), at 100 dpi against
`main`'s build, re-spaced: the roman word is narrower. `gramatiko.md`
492,541 -> 492,537 bytes, the four asterisks; `chapitri/` the one chapter
(SUBSTANTIVO); `temi/`, `temi/index.md` and `afixi/` unchanged; anchors,
paragraphs, notes and blocks unchanged. `tools/hbox.txt`: the same boxes,
6 lines further down. veraPDF 1a PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan].

## (Strikte) ento, individuo povra

(5 December 2026.) Folio 28 continues § 24 with three substantivised
adjectives, each glossed alike: « **richo** = (strikte) *ento, individuo
richa* e (konvencione, praktike) *homo richa* », « **blindo** = (strikte)
*ento, individuo blinda* … », and between them « **povro** = (strikte
*ento, individuo povra* e (konvencione, praktike) *homo povra* ». The
commissioner: « (strikte) ento, individuo povra ».

**On the spread** (spread 17, left page), enlarged four times: no bracket
after « strikte » on the « povra » line, where the lines above and below
have one -- a typo of the original, not a misreading. Ruled corrected,
set by `\VUcorrige{}{)}`, roman like the other two. Recorded in leaf
32's note; one witness, 224 -> 225.

**Why no scan had found it.** « Typos the survey did not record », its
step (4), looked for a closing « » » or « ) » with nothing open before it;
« Unclosed quotations checked against the page » then took the opening
« « » that closes nothing. The opening « ( » that closes nothing was
looked for by neither. Run now on `gramatiko.md` (which carries no
tables), block by block: twelve more brackets open and close neither in
their block nor in the five after it, at folios 53, 65, 86, 87, 89, 94,
101, 107, 126, 197, 205 and 207 -- not yet checked against the
page, put to the commissioner. [Checked since, all twelve faults of the
print, ruled corrected: « Unclosed brackets checked against the
page ».]

**What moved.** One line of one PDF page (page 30), at 100 dpi against
`main`'s build, re-spaced to take the bracket; TeX reported no box.
`gramatiko.md` 492,537 -> 492,538 bytes; `chapitri/` the one chapter
(ADJEKTIVO QUALIFIKANTA); `temi/`, `temi/index.md` and `afixi/`
unchanged; anchors, paragraphs, notes and blocks unchanged.
`tools/hbox.txt`: the same boxes, 5 lines further down. veraPDF 1a PASS;
the checks as on `main` [1 to 7; 8 to 12 raise without the scan].

## A note's paragraphs, kept apart in the Markdown

(5 December 2026.) Found while checking « (strikte) »: in `gramatiko.md`,
« …mem plu facile kam *patroj*, *lingvoj* di Esperanto.La logikisti, a qui
ni jus respondis… » -- two paragraphs of the note that runs from folio 21
to 22, welded with not even a space. The reading page is right, each
paragraph of a note its own `<p>`; `as_markdown()` in
`tools/machine_readable.py` stripped every tag, « `</p><p>` » with the
rest, and put nothing in its place.

**Measured.** In the blocks the Markdown is built from, 173 « `</p><p>` »,
all in notes -- 93 of the 412 -- and none in a paragraph of the body. A
first count, of « word.Word » in `gramatiko.md`, gave 44: the welds after
a full stop only. The others follow a colon or a guillemet, « …por
preventar hezito :« On klozas… », and that count could not see them.

**The fix.** Each break becomes a blank line before the tags go, and
`body_of()` quotes it as a bare « > » with no trailing space. In Markdown
that is two paragraphs of one quotation. For `temi.py`, which splits a
chapter into blocks on blank lines, a « > » line is not blank: each note
stays one block, the counts unchanged (1643 blocks searched, the same
blocks found). `afixi.py` looks for its heads at the start of a line,
which a « > » line never matches.

**What moved.** No letter, no pixel. `gramatiko.md` 492,538 -> 493,403
bytes, five a break (« \n>\n> »: 173 x 5 = 865); « word.Word » welds 44
-> 0. `chapitri/` 31 of the 49 files; `temi/` 171,668 -> 171,963 (59
breaks quoted), `temi/index.md`'s unnumbered blocks 249,440 -> 249,810
characters (74); `afixi/` 133,426 -> 133,586 (32), in 17 of the 65 files.
Anchors, paragraphs, notes and blocks unchanged; the PDF and `index.html`
not touched, the generator of neither having changed. One witness, 225 ->
226.

## Unclosed brackets checked against the page

(5 December 2026.) The twelve opening brackets that « (Strikte) ento,
individuo povra » found closing nowhere -- neither in their block nor in
the five after it -- each looked at on its photographed spread, the line
enlarged two to four times. **None is a misreading**: every one is open in
the print, with no « ) » after it on the page. Put to the commissioner,
each with a place to close it, following the book where it has a
parallel; ruled « all as proposed ».

| folio | as printed | set |
|---|---|---|
| 53 | **…cirkum la suno** (on do parolos **pri la movo (jiro) di la tero.** | « …di la tero). », as « (desfidante a sua propra habileso). » three lines above |
| 65, note | pozar *ipsa* (o mem *ipse* apud la vorto | « (o mem *ipse*) apud » |
| 86 | (quale : *en montro*. | « (quale : *en montro*). », as the five « (quale : …) » before it |
| 87 | (Altra avantajo di la verbi transitiva… **da plura autori.** -- a whole paragraph | « …autori.) » |
| 89, note (1) | (On tacas la majora, qua konsideresas kom tro konocata od evidenta. — | « …evidenta.) — » |
| 94 | **decilion** (singla de ta nombri… per un milion (3). -- the one « ) » the note call's | « …per un milion) (3). » |
| 101 | (e ne : **reto la mondo kovranta**, e mem mine : **la mondo kovranta reto.** | « …reto). », as « (e ne : … estimata). » the line above |
| 107 | (il dicis : **me ja esis skribinta** o **skribabis**, e. c.; | « e. c.); », as folio 106's « (il dicis : *me skribis*, e. c.); » |
| 126 | (France *distribuer* (1) **dissendar** | « (France *distribuer*) (1) » |
| 197 | (ne obliviez, ke la questiono… sed (ma) di praktikal komodeso... | « …komodeso...) » |
| 205 | (ex. : L. *hic* = *hi-ce*, … nia *cis* (L.), e. c. (*Progreso*, II, p. 25.) | « e. c.) (*Progreso*… » |
| 207, note (2) | (Videz *Bulletin français-Ido…* nº 69-70, p. 266, | « p. 266.) » |

Set by `\VUcorrige{}{)}`; at folio 207 by `\VUcorrige{,}{.)}`, the comma
the note ends on. At folios 53 and 101 the stop is inside the bold run, so
the bracket goes before it by two: `\VUcorrige{.}{}` takes the stop out of
the run, `\VUcorrige{}{).}` sets « ). » after it, and giving `#1` the line
is 1925's again, the stop bold.

**Folio 207 had been kept.** Leaf 211's survey note: « the note is cut off
in the original. Kept as it stands » -- folio 208 carries no note, checked
to the pixel. That was the survey's call, not a ruling; the commissioner
now closes it, and the leaf note is corrected where it is written.

**Two typos never recorded, found on the same spreads.** Folio 126:
« **dissendar** = sendar hoke ed ibe », where the line above reads « ago
donar hike ed ibe » and the line below « pozar hike ed ibe »; « hoke » is
no word of Ido. Folio 207, note (2): « *-asi, -as, ats, -ais, -mas* »,
« ats » alone without its hyphen. Put to the commissioner with the
brackets and ruled the same way: « hike », `\VUcorrige{hoke}{hike}`;
« -ats », `\VUcorrige{}{-}`. Each leaf carries a RULED note; thirteen
witnesses, one a corrected line, 226 -> 239 -- a count of
`\VUcorrige{}{)}` would have counted the leaf notes that quote it.

**What moved.** At 100 dpi against `main`'s build, one line of each of
eleven pages (PDF 55, 67, 88, 89, 91, 96, 103, 109, 128, 199, 207) and
the two last lines of page 209; TeX reported no new box. `gramatiko.md`
493,403 -> 493,416 bytes: twelve brackets, the stop moved into « ). »
twice for nothing, « , » to « .) » one, the hyphen one, « hike » none.
`chapitri/` 11 files; `temi/` 171,963 -> 171,970, `temi/index.md`'s
unnumbered blocks 249,810 -> 249,815 characters; `afixi/` 133,586 ->
133,587 (« dis- »). Anchors, paragraphs, notes and blocks unchanged.
`tools/hbox.txt`: the same boxes, further down. veraPDF 1a PASS; the
checks as on `main` [1 to 7; 8 to 12 raise without the scan]. [The figures were first written against the `main`
before « A note's paragraphs, kept apart in the Markdown », which merged
ahead of this entry: 492,538 -> 492,551, 171,668 -> 171,675, 249,440 ->
249,445, 133,426 -> 133,427, witnesses 225 -> 238. The same differences;
the PDF of the merge is pixel-identical to the one first built.]

## The prefix headwords end in -.

(5 December 2026.) The commissioner: « As a head, all prefixes should end
with -. for instance anti-. or pre-. »

**What the book prints.** PREFIXI opens each prefix on its head in bold,
a full stop and a dash, as SUFIXI does: « **-ach-.** — », « **bo-.** — ».
Nineteen heads; fifteen carry the hyphen, from « **bo-.** » to
« **ri-.** », and the first four do not: « **anti.** » (folio 122),
« **arki.** », « **auto.** », « **bi.** » (folio 123). On the spread
(spread 64), enlarged six times: no hyphen, where « **bo-.** », on the
same page as the last three, has one -- the print, not a misreading.
The 43 suffix heads all carry both hyphens, the three technical prefixes
(« ***equi-.** », « ***ko-.** », « **mono-.** ») theirs. Ruled corrected,
set by `\VUgras{anti\VUcorrige{}{-}.}` and its three like it; recorded in
the notes of leaves 126 and 127.

**Two kinds of address, and neither moves.** The reading page derives
its anchor from the head, and `slug()` trims a final hyphen as it trims
the stop: « anti-. » gives `prefixi-anti`, as « anti. » did, and
« bo-. » `prefixi-bo`. The set of identifiers is the same as `main`'s,
compared whole; only the label of the headword list reads « anti- ».
But `afixi/` names each file after its head, and the four would have
gone from `anti.md` to `anti-.md` -- moved, beside `bo-.md`, and the old
address answering nothing. `KEPT_FILES` in `tools/afixi.py` keeps them
where they were published: the file's title and the index read
« anti- », the link points to `anti.md`. The tool stops if a kept head is
no longer found, which would bring the file back under a new name
silently -- the same guard as `KEPT_ADDRESSES` in `tools/html.py`.
Considered and left: renaming the four, for a uniform directory. The
rule is that a correction does not move an address; the commissioner may
rule otherwise.

Five witnesses, one a head and one for the kept names: 239 -> 244.

**What moved.** At 100 dpi against `main`'s build, one line of PDF page
124 and three of page 125, nothing else; TeX reported no new box
(`tools/hbox.txt`: the same boxes, 11 lines further down), and the soft
hyphens are 909 as before. `gramatiko.md` 493,416 -> 493,420 bytes;
`chapitri/` the one chapter (PREFIXI); `afixi/` 133,587 -> 133,595, each
head being in its file twice, title and text, and the index's four
rows; `temi/index.md`'s unnumbered blocks 249,815 -> 249,819 characters;
`temi/`'s topics unchanged; anchors, paragraphs, notes and blocks
unchanged. veraPDF 1a PASS; the checks as on `main` [1 to 7; 8 to 12 raise without the scan].
[The figures were first written against the `main` before « A note's
paragraphs, kept apart in the Markdown » and « Unclosed brackets checked
against the page », both merged ahead of this entry: 492,538 -> 492,542,
133,426 -> 133,434, 249,440 -> 249,444, witnesses 225 -> 230. The same
differences; the merge's PDF differs from that `main`'s on pages 124 and
125 only, by the same 1,696 and 5,509 pixels.]

## The Markdown carries what the book sets apart

(5 December 2026.) Recorded the fourth time and left: `BlockCollector`
in `tools/machine_readable.py` kept three kinds of block of the page,
`tit`, `p` and `noto`, and dropped every other without a word. Counted
again on the page as built, it dropped nine kinds, and six of them are
the book:

| kind | blocks | what | now |
| --- | ---: | --- | --- |
| `rangi` | 8 | the tables and set-off lines | 4 Markdown tables, 3 runs of lines; folio 220's diagram of dots, no letter, not at all |
| `cen` | 13 | the Academy's signatures and date, the half-titles, « FINO. », « Qua. », « Pro quo ne havar en la tempi kompozita? » | a paragraph each |
| `sub2` | 13 | « (Apendico 1ma.) » … « (Apendico 10-ma.) », « (Mediata derivado.) », « Derivado per dezinenci », « (Nemediata derivado.) » | the chapter's subtitle, under its title |
| `fer` | 2 | « L. de Beaufront. », « L. B. », set flush right | a paragraph each |
| `orn` | 3 | the asterism « ⁂ » (folios 186, 207, 212) | a paragraph each |
| `avizo` | 1 | folio 224, « *Hike ni pozas la du prepozicioni* **tra** e **trans** *omisita* pos til p. 82. » | a paragraph, without the page's bracket |
| `fig` | 1 | the portrait and its caption | not carried: it stands before the first chapter |
| `parto`, `kapo` | | the page's table of contents and header | not carried: the page's, not the book's |

**The tables.** Read from the page's `<table>`, in the page's grid: a
cell spanning rows is written in the first of them, the rows below leave
its column empty -- « Komparativo » in the row of « egaleso », « de o
ek » in the row of « maxim ». The braces go, a column holding nothing but
braces with them: they are drawing, and `tools/tags.py` makes them
artifacts of the PDF for the same reason. A first row with an empty first
cell, in a table of three rows or more whose other rows all fill it, is a
row of column heads, as the tags read it -- « Singularo / Pluralo »
(folio 32), « En E. F. I. S. / En D. » (folio 94); the comparatives of
folio 31 have none, and get an empty head, Markdown wanting one. Folio
220's family, a brace with no table under it, is a head and a row,
« Ludovikus » over « Petrus | Paulus | Ioannes | Maria ». The set-off
lines -- the two passives of folio 50, the address of folio 223 -- keep
their breaks, two spaces at each line's end. Rendered by pandoc as GFM:
four tables, every row of each with the same number of cells.

**The subtitles are not blocks.** Counted as their chapter's first block,
« (Apendico 1ma.) » moved every rank of the ten appendices by one, and
`temi/` cites an unnumbered block by its rank: 60 citations moved, for a
line that belongs to the title. A subheading that comes before its
chapter's first paragraph is written under the title, in the file's
head -- all thirteen are -- and the ranks of the appendices stay.

**What did move: 25 citations**, by one to three ranks, in KONJUGO-SISTEMO
DI IDO (two asterisms, folios 207 and 212, and the centred « Pro quo ne
havar en la tempi kompozita? », folio 212) and LA PLURALO EN IDO (one
asterism, folio 186). The rank is a
block's place in `chapitri/`, which now holds those lines; a rank that
skipped them could not be counted by a reader, and a citation that
cannot be counted is no citation. Considered and left: not carrying the
asterisms, which is the only way to keep those 25 -- the asterism is the
book's mark between two sections, and the Markdown is the book.

**§ 28 EXISTS.** Folio 31 sets « 28. » in the first cell of the table of
the degrees of comparison, with no dash, the table being the paragraph;
confirmed on the spread (spread 18). `temi.py` reads the paragraph number
at the head of a block, « 28. — », and it never saw this one, the
Markdown carrying no table: « absent: [28] » from its first run, and
`temi/index.md` published « § 28 ne existas en la transskripturo. La
chapitro GRADI KOMPARALA … ne portas numero ». `TABLE_PARAGRAPH` reads a
number in the first cell of a table's first row: 139 -> 140 numbered
paragraphs, « absent: none », 27 -> 26 chapters without a number; the
index's false line is gone, and the branch that wrote it with it.
Corrected where written: README, CLAUDE.md (« THE BOOK NUMBERS LESS THAN
HALF »), the fourth time's entry above.

**What moved.** `gramatiko.md` 493,420 -> 495,503 bytes, 1692 -> 1731
blocks: 39 inserted, compared block by block with `main`'s, and not one
changed or removed. `chapitri/` 21 files and the index. `temi.py`
searches 1669 blocks where it searched 1643 (the 13 subtitles are not
among them); `temi/kondicionalo.md` 21 -> 22 blocks, folio 50's « me
esabus amata (antea kondicionalo) »; `temi/` 171,970 -> 172,012 bytes;
its unnumbered blocks 723 -> 736, 249,819 -> 247,486 characters, GRADI
KOMPARALA's now numbered. `temi/pasivo.md` does not gain the passive
tables: they do not say « pasiv- », its one term. [It has since: « The
passive's own forms ».] `afixi/`, `index.html`,
`gramatiko.pdf` and `tools/hbox.txt` unchanged; the checks as on `main` [1 to 7; 8 to 12 raise without the scan].
Four witnesses, 244 -> 248.

## The first line of folio 136 is flush

Check 10 has flagged folio 136 since the « 8 quatervicies » entry above:
the first line of the body, « = *stofo ek silko*; **kotonajo** = … »,
lies +60 px from the margin on the facsimile and +10 in the composed
page, which would make its `\VUcontinue` one too many. The surveyor
held the +60 to be an artefact of a pale « = ». The entry left the flag
standing because the scan's measurement was clouded by the binding's
shadow. Measured now on the photographed spread (spread 71, the left
page). The line opens at the outer margin there, away from the gutter.

**On the spread, the line is flush.** In the band of its x-height, its
left edge is at x = 133 at every threshold from 130 to 190. The five
lines below it are at 134-135, the page leaning by 5 px over its
height. The two paragraphs on the page that open with an indent,
« Per extenso » and « Aplikata », start at 157 and 158: an indent is
22-23 px on this photograph. The first line sits 1 px to the LEFT of
the margin, which no indent does. +60 px at 300 dpi is 5.1 mm, the
width of an indent: the detector read the line as indented.

**And the « = » is the palest glyph that opens a line on the page.** It
runs from x 133 to 151. Its darkest pixel is 40, where the « s » of
« stofo » beside it reaches 6, the first glyphs of the lines below 3
to 10, and the paper is 213. A detector that counts ink below a fixed
threshold loses the thin bars of a lightly printed « = » before
anything else on the line. That is what the surveyor said, and what the
photograph shows. The detector's own +60 cannot be reproduced here: it
runs on the scan, which is not in the repository. [The scan says
otherwise. Its « = » is as dark as any letter, two bars 39 x 4 and 38 x
4 px at norm < 185, darkest 0, measured on the commissioner's Mac on 7
December 2026. The detector does not count ink below a fixed threshold:
`page.glyph_mask` thresholds at Otsu's level and keeps a component by
its shape, and on the photograph it keeps these bars. See « Check 10
reads the ink the mask leaves out ».]

**The composed page agrees with 1925.** PDF page 138 at 300 dpi puts the
« = » at x 148 and the lines below at 144-145: +3 to +4 px, inside the
check's tolerance of 12 (the check's +10 is its own detector's). The
`\VUcontinue` is right and the transcription is right. Nothing in it
changes.

**What is left belongs to the check.** Check 10 will go on flagging
folio 136 until its detector sees a pale glyph at the head of a line,
or is told about this one. Neither change can be tested without the
scan, and neither has been made: put to the commissioner. [The
commissioner asked for the first on 7 December 2026, and it passed on
their Mac's run of the scan the same day: « Check 10 reads the ink the
mask leaves out ».] Corrected
where written: CLAUDE.md, the status table at the head of this journal,
the « 8 quatervicies » entry, and leaf 140's note.

## Signi

**`temi/index.md` CALLED CHARACTERS BYTES.** Its paragraph on the
paragraph numbers gives the size of the text the book leaves
unnumbered, « 736 bloki, 247,486 okteti, ne portas numero »; `temi.py`
sums the `len()` of each block, which counts characters, and the entry
« The Finno-Ugric group in quotation marks » found it out: « bé » ->
« be », one byte less, did not move the figure. Recorded there and left
for the commissioner, who agreed on 5 December 2026 to the word for
what is counted: « signi ». The variable in `tools/temi.py` is renamed
with it, `bytes_un` -> `chars_un`, and says why.

**What moved.** `temi/index.md` by one byte, « signi » being a letter
shorter: `temi/` 172,012 -> 172,011 bytes. The figure itself, 247,486,
does not move; CLAUDE.md already called it characters. Nothing else
moves. One witness, 248 -> 249.

## A word printed twice

**ONE IN THE WHOLE VOLUME, AND IT IS IN THE TABELO.** A scan for a word
set twice in a row (« la la », « di di »), a typo the seventh and
twelfth times' scans did not look for. Two passes:

* `gramatiko.md`, emphasis and links stripped, the text continuous
  across lines and pages: **62** hits. **10** have a space between the
  two words, and every one is meant. Seven quote a form and then use the
  same word: « **tote ne** ne equivalas », « *eble eble* », « la
  substituco di **o** a **a** », « Il chanjis a *a* sua infinitivo »,
  « ne ne-utro », « -e e. c. », « -e e semblas ». One is « D. e E. »,
  two languages. Two are a heading followed by its first word, « VORTO /
  Vorto », « DERIVADO / Derivado ». **52** have punctuation between,
  and are all meant too: correlatives and their glosses, « sive...
  sive », « D. weder... noch »; an example that repeats its word, « Dankez
  Deo, Deo esez dankata », « en-irar, irar en »; and a sentence that
  ends on the word the next one opens with, « kam eli. Eli meritis ».
* The text layer of `gramatiko.pdf`, for what the Markdown does not
  carry (title pages, TABELO, notices): **14** hits. They are the same
  ones; the cover's letterspaced lines read letter by letter (three);
  « exerco X X VI » twice, which is pdftotext guessing a space between
  two capital X's from their spacing, where pypdf reads « XXVI » and the
  text layer holds no space; and the TABELO's coordinating
  conjunctions, folio 227, « **e ed** », then « **od od** ».

**« Od od » is a typo of the print.** The entry names the conjunction by
its two forms, as « e ed » does above it, and the forms are « o » and
« od »: folio 89 heads its paragraph « Od, o ». On the photographed
spread (spread 116, enlarged six times), the print reads « od od », and
so does the transcription. Recorded in leaf 231's note and put to the
commissioner, with « o od », like « e ed », as the proposal; RULED the
same day, the proposal adopted. Set by `\VUcorrige{od}{o}`, the 1925
reading kept as its first argument.

**What moved.** One line of PDF page 229, at 100 dpi against `main`'s
build: 136 px, « o od » where « od od » stood, and one leader dot
more, 49 -> 50; the text layer that line alone. The Markdown and the
reading page do not carry the TABELO: `gramatiko.md`, `chapitri/`,
`temi/`, `afixi/` and `index.html` unchanged, and no figure in CLAUDE.md
moves. `tools/hbox.txt` unchanged. veraPDF 1a PASS; the checks as on
`main` [1 to 7; 8 to 12 raise without the scan]. One witness, 249 -> 250.

## The comma after puêri is printed

**THE COMMA IS THERE, UNDER THE CREASE: A MISREADING, NOT A TYPO.** The
twenty-first time read folio 16's list (leaf 20) as « ... trôno, mêa,
puêri opi- », the one word without its comma, and the commissioner ruled
it corrected (« Puêri, opiniôno », above). The reading was made on the
photographed spread enlarged eight times, with a crease of the page
crossing the place, and was written down as a reading to be confirmed.
The scan is still out of reach -- the Drive connector refuses a file of
167 MB -- and the commissioner photographed the page of the book close
instead (5 December 2026, 1764 x 824 px, the line « ...ôno, mêa, puêri,
opi- » on rows 380-489, ascenders to descenders): « There is a comma ».

Measured on that photograph. The crease runs down to the left at about
one pixel across for two down (fitted on 80 rows clear of the type,
x = 1343.3 - 0.4955 y). Above the line and below it, 6 px either side
of that path:

* the crease alone (rows 300-429 and 490-559): dark (grey < 120) over
  5.5 px of width, its darkest grey 68 (median by row);
* rows 444-476, just after the « i » of « puêri » and clear of it (the
  i's last ink is at x 1097-1112, the window starts at 1107-1113): 9.5 px
  wide, darkest grey 15 -- the letters of « puêri » give 9;
* the ink in excess of the crease's own lies on rows 434-480; the line's
  two other commas, after « trôno » and « mêa », lie on 421-478 and
  431-488, the line sloping down to the right in the photograph.

Type's ink, at a comma's height and depth, where the crease alone is pale
and thin. The excess comes to a quarter of a whole comma's ink (22,504
against 96,258 and 96,902, grey below the paper's 214 summed): the rest
is under the crease's own shadow, or folded into it.

**What changed.** The comma is in the transcription, « mêa, puêri,
opi- », and `\VUcorrige{}{,}` is gone; the ruling's note in leaf 20 is
bracketed WITHDRAWN where it is written, and so are the twenty-first
time in CLAUDE.md and the entry above. The witness is repointed to the
plain comma, not deleted: the count does not move.

**What moved.** Nothing outside the source. `\VUcorrige` sets its second
argument, and the comma was set before as it is now: the PDF is the same
at 100 dpi on every page, and so is its text; `gramatiko.md`, `temi/`,
`temi/index.md` and `afixi/` byte-identical; anchors, paragraphs, notes
and blocks unchanged. `tools/hbox.txt`: the same boxes, seven lines
further down, the note being seven lines longer.

## The TABELO's page numbers, against the book

**ONE NUMBER IS WRONG: « PRONUNCO DIL KONSONANTI E DIGRAMI ... 13 ».**
The chapter's title and its § 3 stand on folio 12, under the end of the
vowels. 40 entries of the TABELO are a chapter's title word for word,
and 37 give the folio of that title: « Pronunco dil vokali » 11,
« Gradi komparala » 31, « Pronomo « lo » » 39… Of the other three,
« Verbo : » carries no number, and « Vortordino » (100) is a paragraph
of SINTAXO named like the appendix, whose own entry, 215, is right. The
third is this one. Confirmed
on the photographed spreads: spread 115, the TABELO prints « 13 »;
spread 9, folio 12 carries « PRONUNCO DIL KONSONANTI E DIGRAMI. » and
« 3. — B = b ». A typo of 1925. It is kept as printed and recorded in
leaf 229's note, and put to the commissioner with « 12 » as the
proposal: RULED the same day, the proposal adopted. Set by
`\VUcorrige{13}{12}`, the 1925 reading kept as its first argument.

**And our link follows the misprint.** `\VUindex` makes each entry a
link to the folio its number names, so this one opens folio 13, a page
after the chapter's start. Tried: `\VUcorrige{13}{12}` as the number
sets « 12 », the link opens folio 12 (`\pdfmatch` and `\numexpr` see
the set reading), and `tools/tags.py` and the PDF/A pass. Reverted
until the ruling. [Set since, on the ruling: the link opens folio 12, PDF
page 14, where it opened page 15.]

**How the entries were matched.** Each of the 264 `\VUindex` and
`\VUindexNu` entries was compared with the text of the folio it names,
taken from the transcription. The macros were dropped, `\VUcorrige`
was read as set, and words broken at a line's end were joined. The
first pass lost twelve entries, and the fault was the extractor's,
not the book's. A title's text came out welded to its letterspacing
(« 0 70mmgradi komparala »). Pages set without a folio, such as folio
11, opening the body, were missed. With both fixed, of the 256 entries
that carry a number:

* **213** are found on the folio they name, word for word.
* **7** are found one folio off. Six are the book's way: « Koordinala »
  and « Subordinala » (88, 90) name paragraphs that open « Yen la
  *koordinal* konjuncioni »; « adavane » (94) is set « (ad)avane »
  there; « Vortordino » (100) is § 125, « l'ordino » on folio 100;
  « participi » and « absoluta participo » (112) are § 137, which opens
  on 112 and names the absolute participle overleaf. The seventh is
  « Pronunco dil konsonanti e digrami ».
* **36** do not quote their folio word for word. Most paraphrase it
  (« Verbo de radiko neverbala »), set a number before an appendix's
  title (« 1. L'acentizo en Ido »), or give a form with its variant
  (« ad (a) », § 57: « Ad (o a, kande eufonio permisas… »); one is
  « od od », the typo of the entry « A word printed twice ». They were
  scored by the share of their words' stems found on the folio named:
  28 find them all, « ad (a) » and « od od » have no word long enough
  to score, and six fall short. Each of the six is the book's way.
  « Adjektivo qualifikanta e lua plaso » (27) opens the chapter whose
  « plaso » comes on 30. « Verbo de radiko neverbala » (121) reads
  « radiko ne esas verbala » there. « 5e Prepoziciono o nombro-nomo
  kun adjektivo » (168) lacks one word of five. « addope » (94) is set
  « (ad)dope ». « infinitivi » (112) is § 136, whose infinitives,
  « pruvir », « pruvor », « existar, existir, existor », fill folio 112
  without the word. « indikativo (prezenta, pasinta, futura) » (106)
  has its words on 109, in § 133, but 106 opens § 131, on the tenses
  kept in indirect speech. Its number is the one already read « 1(6 »,
  a broken zero (leaf 233's note). Not ruled a typo.
* The numbers that run backwards follow the book's grouping:
  « pasiva » 48 after « netransitiva » 51, « ultre » 82 after « trans »
  224, « imperativo o volitivo » 107 e 110 after 109. Each number of
  « transitiva » (46 e 51), « reflektiva » (53 e 54) and « imperativo
  o volitivo » was checked alone.

The limit: an entry whose words are common can find them on a wrong
folio and pass. The exact match catches a heading quoted whole, as this
one was, and a paraphrase is only checked word by word.

**Punctuation doubled or clashing, scanned in passing:** none. In
`gramatiko.md` and in the PDF's text layer, ellipses and « Ex. : » set
aside, the 18 hits of the one and the 19 of the other (the notices'
« Sophienstr., 7 ») are all abbreviations followed by a comma or a
colon: « Progr., VI », « (qual., demons., nedefin., posedala) »,
« (pron. : bo) ».

**What moved.** [Before the ruling, nothing: a comment in the
transcription and this entry.] With « 12 » set: one line of PDF page 227
at 100 dpi against `main`'s build, 42 px, the one digit -- « 2 » and
« 3 » being of a width, the leader dots do not move; the text layer that
line alone; and the entry's link, PDF page 15 -> 14. The Markdown and
the reading page do not carry the TABELO: `gramatiko.md`, `chapitri/`,
`temi/`, `afixi/` and `index.html` unchanged. `tools/hbox.txt`
unchanged, its last box well above leaf 229. veraPDF 1a PASS; the checks
as on `main` [1 to 7; 8 to 12 raise without the scan]. One witness, 250 -> 251.

## The checks as on main, without the scan

**« THE CHECKS AS ON `main` » MEANT CHECKS 1 TO 7.** Checks 8 to 12
compare the PDF with the scan, which is not in the repository, and
without it they raise at once, on `main` as on any branch. The entries
up to « Nine hyphens that are the words' own » said so each time --
« checks 8 to 12 not run, for want of the scan ». From the entry after
it to « The TABELO's page numbers, against the book », 29 times, the
journal wrote « the checks as on `main` » alone. True, the outputs being
the same; but it reads as twelve checks passed, and five did not run.
The last run, on `main` after « The TABELO's page numbers »: checks 1, 2,
3, 5, 6, 7 OK; check 4 its one false alarm, folio 174's « sen /
fingro », which README.md explains; 8, 9, 10, 11 and 12 « the check
raised an exception », OpenCV's resize given an empty image, the page
it should have read.

Each of the 29 is bracketed where it is written, « [1 to 7; 8 to 12
raise without the scan] ». CLAUDE.md says it once, under the two checks
expected to speak: check 11's seven pages and check 10's folio 136 are
those checks' last word with the scan, not seen since « Folios 82 and
98: two notes chained again », and a run without the scan reports 1 to
7 by name.

**What moved.** Nothing but this journal and CLAUDE.md.

## The book's references to itself

**ONE REFERENCE OF 52 IS WRONG: FOLIO 46 SENDS THE READER TO « LA 7-MA
APENDICO » FOR THE s OF THE VERB.** Note (4) of folio 46 reads « Pri
**s** en *as, is, os, us* videz la 7-ma apendico : « Verbal rolo di s
en la helpolinguo. » ». The seventh appendix is VORTORDINO (folio 215).
The verbal s is argued in the sixth, KONJUGO-SISTEMO DI IDO, at folio
207 -- « 2e La sisanta s, tre facile pronuncebla ed audebla, konvenas
tre bone kom tala por la verbo… To esis un plusa motivo por lasar a s
lua rolo verbala » --, and folio 207's note (2) gives the quoted title
to an article apart: « En specal artiklo « Verbala rolo dil s en la
helpo-linguo » ni pluse citis la susteno… ». No appendix bears it.
Confirmed on the photographed spread (spread 26, the left page): the
print reads « 7-ma ». Recorded in leaf 50's note and put to the
commissioner, the proposal « 6-ma », the title left as printed, being
the article's: RULED the same day, the proposal adopted. Set by
`\VUcorrige{7}{6}`, the 1925 reading kept as its first argument.

**How the references were read.** Every line of the transcription
holding « p. N », « pag. N », « pagino N », « § N », « paragrafo N » or
« apendico » was listed with its folio, a page's notes parsed apart from
its body so that a reference to « noto 2, pag. 37 » is set beside that
note and the call that leads to it. A reference into another work --
*Progreso*, the « Grammaire Complète », the *Compte Rendu*, Brugmann's
§ 495 and § 497, Meillet -- was set aside, and so was folio 174's
« (p. 217-8) », which stands inside a quotation of *Progreso*, VII, 495,
and means that volume's pages. What remains, the book's own:

* **11 references to a §**, every one to the paragraph it names: § 4
  (the accent), § 6 (elision), § 17 (proper names), § 28 (the degrees of
  comparison, the table of folio 31), § 33, § 35, § 39, § 49, § 52,
  § 109, and « ye la fino di § 131 », which does end « La linguo ne
  havas subjuntivo ».
* **27 references to a page**, every one to a page that holds what it
  names: « la prelasta alineo koncernanta u, p. 12 » and « p. 12, ye la
  2-ma alineo » (the diphthongs), « la 38-ma paragrafo (p. 43) »,
  « noto 2, pag. 37 » twice (« Kozo »
  havas hike la tota ampleso…), « noto 2 dil pagino 40 », « noto 3-ma,
  pag. 48 », « noto 2, pag. 61 », « pag. 64 » (*kom* and *quale*),
  « noto 2 dil pag. 88 » (*nam*), « p. 96 por 679 », « pag. 95 ye la
  2-ma remarko », « pagino 30 » (la plaso dil adjektivo), « verbi mixita
  p. 52 » (§ 46), « p. 224 » and « til p. 82 » (each sending to the
  other), « noto 1 p. 140 », « p. 132 », « p. 168 » twice, « pagino
  196 », « pag. 196, noto 2 », « p. 198 » and « p. 199 » (Sro de Janko's
  first and second proposal), « pag. 55 », « p. 217 », « p. 221 ». Two
  name the page where a passage opens rather than the line: « V. p.
  217 » for the full stop's other use, which folio 218 gives, the
  section « Punto (.) » opening on 217; and « pag. 55 » for the end of
  the verb chapter, whose answer to the critics of -as, -is, -os, -us
  opens on 55 and runs to 56. The book's way, as with the TABELO's
  « participi » (« The TABELO's page numbers », above).
* **14 references to an appendix**, by number or by title, 13 right:
  the first (the accent), the second (the plural), the third twice
  (genro, « -o, -a e. c. kom sexual karakterizivi ») and once by title,
  « Genro e maskulismo »; the fourth three times and once by title; the
  fifth (« la justifiko dil formi selektita », ca, ta, qua); the sixth
  twice by number -- for the motives against *havar* (folio 212, « Pro
  quo ne havar en la tempi kompozita? ») and for « La konjugo-sistemo di
  Ido » e « Verbal dezinenci Idala » -- and once by title. The fourteenth
  is folio 46's.

Not checked: the references by name alone -- « Videz la sufixo -al »,
« videz ica », « Videz ye la *verbi reciproka* ».

**What moved.** [Before the ruling: a comment in the transcription and
this entry. The PDF built from this branch was identical to `main`'s at
100 dpi on all 236 pages, and in its text, so `main`'s file was kept;
the Markdown, `temi/`, `afixi/` and `index.html` unchanged.] With
« 6-ma » set: one line of PDF page 48 at 100 dpi against `main`'s build,
49 px, the one digit, « 6 » and « 7 » being of a width; the text layer
that line alone. The one digit in `gramatiko.md`, `chapitri/verbo.md`,
`temi/infinitivo.md` (the note is quoted there) and `index.html`; no
figure moves, a digit for a digit. veraPDF 1a PASS. One witness,
251 -> 252, in CLAUDE.md and README.md. `tools/hbox.txt`: the same
boxes, the three that follow leaf 50 in the first part thirteen lines
further down, the note being thirteen lines long. The checks: 1 to 7 as
on `main`; 8 to 12 raise without the scan.

## The bracket before the call

6 December 2026. Folio 120 opens a bracket in its body, « (ma on darfas
dicar : **gardenpordo** o **pordo gardenala** (3). », and never closes
it. The commissioner ruled it closed on 27 November, and it was set
after the call: « gardenala (3)). ». The commissioner found the « (3)) »
unusual, and the book agrees. Counted in the transcription, comment
lines and our own corrections left out, the print sets a closing bracket
and then a call 39 times and the other way round never: twice on this
very page, « *en maniero* (tala) (4) » and « (**noktale vestizita** =
*per vesti di nokto*) (5). », and at « (Videz la lexiko) (3). » (folio
25), « (un del du genitanti) (1); » (folio 22) and 35 more. Folio 94's
bracket, ruled the same day, was set before its call already: « per un
milion) (3). ». The bracket of folio 120 now closes before the call,
« **pordo gardenala**) (3). », by the same `\VUcorrige{}{)}` moved past
the call; the leaf's note says so where the ruling is written.

« (3)) » was the only place in the volume where a call met a bracket
that way.

**What moved.** One line of PDF page 122 at 100 dpi against `main`'s
build, 180 px at the end of the line, the bracket and the call changing
places; the text layer that line alone. The same exchange in
`gramatiko.md`, `chapitri/reguli-di-derivado.md`, `temi/komplemento.md`
(the passage is quoted there) and `index.html`; no figure moves:
495,503 bytes and 172,011. veraPDF 1a PASS. One witness, 252 -> 253, in
CLAUDE.md and README.md. `tools/hbox.txt`: the same boxes, the twelve
that follow leaf 124 in the second part five lines further down, the
note being five lines longer. The checks: 1 to 7 as on `main`; 8 to 12
raise without the scan.

## The tables of contents, capitalised as the TABELO

6 December 2026. **THE PDF'S BOOKMARKS AND THE READING PAGE'S TABLE OF
CONTENTS NOW NAME THE CHAPTERS AS THE TABELO DOES**, at the commissioner's
request: « Pronunco dil konsonanti e digrami », where both gave the title
as it is set, « PRONUNCO DIL KONSONANTI E DIGRAMI » (the page with its
closing full stop). The TABELO (folios 225-232) writes an entry with a
capital at its head and at the head of each sentence, « Nomi. Adresi »,
keeps Ido's own, sets the rest in lower case and ends on no full stop;
it heads the parts in capitals, « UNESMA PARTO » over « MORFOLOGIO E
SINTAXO », « APENDICI ».

**One rule, in one place**: `tabelo_case()` in `tools/html.py`. It changes
the capitals and nothing else: where the TABELO words a chapter otherwise
-- « Adjektivo qualifikanta e lua plaso », « Demonstativ adjektivi-pronomi »
(its own misprint) [ruled 6 December 2026 a typo, « Demonstrativ »
by `\VUcorrige`: see « The second typo list »], « La pluralo per
*-i* », « La Konjugo-sistemo di Ido », « Prefixi teknikala (equi-, ko-, mono-) » -- the table of contents keeps
the title's words, « Adjektivo qualifikanta », « Demonstrativ
adjektivi-pronomi », « La pluralo en Ido ». Eight chapters are named so;
the TABELO has no entry at all for « Reguli di derivado * », « Derivado
per afixi » and « Remarko pri la afixi ». The parts follow the TABELO
into capitals, « UNESMA PARTO -- MORFOLOGIO E SINTAXO »: on the page no
different to the eye, `nav .parto` having set them in capitals already,
but the text is what a copy, a search or a screen reader takes.
« Introdukto », « Portreto dil autoro », « Averto (1) » and the PDF's
« Kovrilo », « Titulo » are the volume's own and stay as they were.

**Held to the book at every build.** `check_contents()` reads the TABELO
from the transcription -- the reading page stops at leaf 228, before it
-- and every chapter the TABELO names in the same words, 39 of the 47,
must read exactly as the TABELO writes it, or the page is not written.
And the bookmarks: `content/90-marks.tex` is written by hand, pdfTeX's
`\pdfoutline` in ASCII, a second list of the same 47 chapters; it is read
back and held to the page's, chapter for chapter, the chevrons as
straight quotation marks. Tried before it was written into the file: the
old capitals stop the page, « BOOKMARKS (content/90-marks.tex) differ
from the table of contents ».

**What moved.** The PDF's outline: 47 chapters and the two parts,
renamed; its 236 pages identical to `main`'s at 100 dpi, its text layer
identical. veraPDF 1a PASS. `index.html`: the table of contents, 48
labels -- the 47 chapters and « KONSTATO. », now « Konstato » -- and the
two parts. The Markdown, `chapitri/`, `temi/` and `afixi/`
unchanged -- the chapters' titles in the text are the book's, set as
printed. Witnesses 253 -> 256, `main` having 253 when merged in. The checks: 1 to 7 as on `main`; 8 to 12
raise without the scan.

## The book's numbers

6 December 2026. **THE BOOK'S ARITHMETIC IS RIGHT, AND TWO OF ITS NUMBERS
ARE NOT; FOUR MISREADINGS CAME UP ON THE WAY.** No check had ever been run
on what the book says about numbers, though it can be checked against
itself as the cross-references were (« The book's references to
itself »): a number written in words and in digits, a sum, a fraction,
a count announced and then given.

**The chapter NOMBRI** (§§ 113-124, folios 94 to 100), every statement:
the cardinals; the table of folio 94-95, Miliono to Quadriliono in both
systems, and « l'exponento = *n* + *1* »; « decilion » 1,000¹¹ against
1,000²⁰; « dua-dek (20) » to « kina-dek (50) », « Duadek-e-ok (28) »,
« sepadek-e-du (72) », « mil e okacent e nonadek e ok (1898) »;
345,000, and 345,679 read digit by digit; « 3,14159... : tri, komo, un,
quar, un, kin, non »; « cent ok dek tri » as 108, 13 / 100, 83 / 183;
243ma; 1/100, 1/2; « du triimi de sis esas quar »; 15/273; 10/300
against 13/100; « 12 esas triople granda kam 4 »; « triople quar esas
dekedu »; 83×246 read « ok, tri per du, quar, sis »; sixty pages at
fifteen a day in four days; « du hori » as 120 minutes; 2³, ∛2. A
reader of Ido numbers written for the purpose (words to value: « duacent
e sepadek e tri » 273) agreed with each digit the book gives. **All
right but two, both on folio 98**, both printed so -- each enlarged
seven times on the photographed spread -- and put to the commissioner,
NOT set [ruled the same day, both proposals adopted, and set: see the
end of this entry]:

* « **okadek e tri per duacent a quaradek e sis**=83×246 »: 246 is
  « duacent e quaradek e sis »; § 113 joins a sum by *e* and marks a
  product by *-a-*, and « duacent a quaradek » is no number. The « a »
  stands beside the line's own « e » and is not one. Proposal: « duacent
  e quaradek e sis ».
* « **centope** o **micentope** (dek e kinope) »: *mi-* halves (folio 131,
  « mi-axo, mi-cirklo »), so *micento* is fifty, and the gloss gives
  fifteen -- « dek e kin » for « kinadek », the inversion that note (1) of
  folio 96 says the new numbers make impossible (« ne povos miskomprenar
  *triadek* e *dek e tri* »). Proposal: « (kinadekope) », or kept as the
  author's slip.

And one line noted, not a fault for certain: folio 96's « exemple : / =
3,14159... » opens on « = » with nothing before it, as printed; what
equals 3,14159 is left to the reader. Put to the commissioner. [Ruled
the same day: « π » set before it. See the end of this entry.]

**The rest of the book.** A number written both in words and in digits,
searched through the whole book: the eight pairs it has are all in the
chapter, and agree. Arithmetic in digits outside the chapter: none. Twenty-odd passages that announce a count and
then give it, the kind that found « merkûrdio » (« Merkûrdio »): all
right -- « 26 literi : kin vokali, duadek-e-un konsonanti », the five and
the twenty-one listed; « la tri tempi », « la quar speci », « la tri
prefixi : hemi-, semi- e demi- », « la 5 sensi », « tri radiki : w, n,
l », « la sis participi », « sis klasi » (1a to 6a), « tri kazi » (1a to
3a), « du motivi » (1e, 2e) and the rest. Not checked: the issue and page
numbers of *Progreso* and the dates of the Academy's decisions, which
want the review itself.

**Four misreadings**, each found reading a number's passage and confirmed
on its spread, corrected in the transcription where they were made:

* folio 17, « --- Kompreneble en dek-e-un », and folio 95's note (1),
  « Kompreneble la acento tonika »: the adverb, as the book has it
  everywhere else, transcribed « Komprenebla », the adjective, twice.
  The book's only two.
* folio 95, « **dek-** / **e-un** »: transcribed with a hyphen of
  division, `\cc`, which welded it into « deke-un » on the page, a form
  neither the book's hyphenated « dek-e-un » nor a welded « dekeun ». The
  hyphen is the word's own -- « dek-e-du, dek-e-tri, dek-e-quar » follow
  it on the line, and note (2) gives « dek-e-un » -- and becomes `-\nl`,
  as the nine of « Nine hyphens that are the words' own ». It is bold now
  with its word: `\cc` had set it roman, outside `\VUgras{dek}`.
* folio 96, note (1): the Academy's three motives are numbered « 1. »,
  « 2. », « 3. »; the first was transcribed « I. ». Enlarged eight times,
  it is the « 1 » of the note's own « (1) », its head flagged down to the
  left, where the « I » of « Ica » beside it has a flat serif both sides.

**And `compound_break()` learned one case.** « dek- » is the whole bold
run of its line, which is what a cited affix looks like to the
transcription (`\VUgras{des-}\nl o \VUgras{ne-}`), and the page would have
read « dek- e-un ». What tells them apart is the next line: a word broken
at its hyphen runs on in the same emphasis, and each of the book's six
cited affixes at a line's end is followed by a line that opens outside
it. `compound_break(h, rest)` now looks.

**Two other scans, nothing found.** Note calls against notes, page by
page: every note has its call -- folio 90 sends to note (2) by « (Videz
infre la noto 2.) » rather than a call, and folio 124's two calls (1),
« desbona (1) », « desamar (1) », share the one note that names both
*bona* and *amar*. And the paragraph numbers: `tools/temi.py` already
checks their sequence, and finds none missing, § 55 twice.

**What moved.** Four lines of the PDF at 100 dpi against `main`'s build,
each re-spaced: page 19 (« Kompreneble »), page 97 twice (« dek- », its
hyphen bold; « Kompreneble »), page 98 (« 1. »); the text layer those four
lines, « dek- » a hyphen where it was a soft hyphen, 909 -> 908.
`gramatiko.md` 495,503 -> 495,504 bytes, « dek-e-un » one hyphen longer
than « deke-un »; `chapitri/acento-tonika.md`, `chapitri/nombri.md`,
`index.html`; `temi/` and `afixi/` unchanged; anchors, paragraphs, notes
and blocks unchanged. veraPDF 1a PASS. Witnesses 252 -> 257: the four
corrections and the new case of `compound_break()`, whose old witness is
repointed to its new signature. `tools/hbox.txt`: the same boxes, those
after the four leaves' notes further down. The checks: 1 to 7 as on
`main`; 8 to 12 raise without the scan.

**Ruled, the same day.** The commissioner adopted both proposals, the
second rather than keeping the author's slip: « duacent **e** quaradek e
sis », and « **micentope** (kinadekope) ». Set by `\VUcorrige{a}{e}`
inside the bold run and `\VUcorrige{dek e kinope}{kinadekope}`, the 1925
readings in the first argument, and recorded in leaf 102's note. Folio
96's « = 3,14159... » stays as printed, still before the commissioner.
[Ruled after this paragraph was written: see the next.]
Two more lines of PDF page 100 against `main`, both re-spaced -- at
100 dpi the first differs from column 56 to 381 of its 49 to 409, its
« =83×246. » alone in place; the text layer those two. `gramatiko.md` 495,504 -> 495,502 bytes,
« kinadekope » two fewer than « dek e kinope » -- against `main`, whose
bracket of folio 120 moved without lengthening it, 495,503 -> 495,502;
`chapitri/nombri.md` and `index.html` the two lines; `temi/` and `afixi/`
do not quote them; anchors, paragraphs, notes and blocks unchanged.
Witnesses 257 -> 259, the two settings, and 263 with `main`'s 256 merged
in. `tools/hbox.txt`: the same boxes. veraPDF 1a PASS; the checks: 1 to
7 as on `main`; 8 to 12 raise without the scan. And CLAUDE.md's figure
for `machine_readable.py` was left at 495,503 by this entry's first
commit while the file read 495,504: a number written in a second place,
and not moved with the first. It reads 495,502 now, and the move is
the thirty-second time there.

**« π », ruled the same day.** The commissioner: « Put the pi symbol
before ». Set by `\VUcorrige{}{π} = 3,14159...`, the line opening on
nothing when the macro gives `#1`, as in 1925 [not as in 1925, which
leaves a white there: `\VUcorrige{\hphantom{π}}{π}` since « Exemple : π,
one paragraph »]; the character is the
transcription's, and `\VUpi` in the preamble draws it
(`\DeclareUnicodeCharacter{03C0}`). XCharter has no Greek. Its design
is Bitstream Charter's, and so is mathdesign's Charter math: its UPRIGHT
π was set first, as a constant is set. veraPDF failed the volume on ISO
19005-1, 6.3.6: the font's Widths say 744.8 units for π, the TFM's
width, and its Type 1 program 742. The italic, which matches the book's
own algebra (« l'exponento = *n* + *1* », folio 95), failed the same
way, 709.3 against 707 -- and a first test PDF had said it passed: its
`grep -A8` read only the first failed check under the rule, and the
italic's was the second. Read whole, the same test passes Computer
Modern's π (light beside the text), newtx's (Times), Euler's and Adobe
Symbol's upright ones (calligraphic, Times), and fails both of
mathdesign's. Charter's π was kept, and its metric brought to its
program: `fonts/vupi.pl`, md-chri7m's metric for π alone, its width
0.707 where the TFM says 0.709292, made `vupi.tfm` by `pltotf` in
`build.mk` (git ignores the TFM) and mapped by `\pdfmapline` to
`md-chri7m.pfb`. veraPDF 1a PASS. TeX sets π 0.02 pt narrower than
mathdesign's TFM would, the advance the glyph's own program gives it.
The text layer reads « π = 3,14159... » from the glyph's name, with no
ActualText; `tools/tags.py` matched every line.

What moved: one line of PDF page 98, re-spaced -- at 100 dpi columns 67
to 405; against `main`, seven lines of four pages (19, 97 twice, 98
twice, 100 twice). `gramatiko.md` 495,502 -> 495,505 bytes, « π » two
and its space one -- 495,503 -> 495,505 against `main`;
`chapitri/nombri.md` and `index.html` the one line; `temi/`,
`temi/index.md` and `afixi/` unchanged (the passage is in § 113,
numbered); anchors, paragraphs, notes and blocks unchanged. Witnesses
263 -> 267: the ruling, `\VUpi`'s Unicode declaration, the metric's width
and its rule in `build.mk`. README names mathdesign and `pltotf` among
what the build needs. `tools/hbox.txt`: the same boxes, two of them
three lines further down for leaf 100's note. The checks: 1 to 7 as on
`main`; 8 to 12 raise without the scan.

## The passive's own forms

6 December 2026. **`temi/pasivo.md` LACKED THE PASSIVE ITSELF.** Its one
term was `\bpasiv`, a word opening on « pasiv- », and it found 41 blocks:
every place the book NAMES the passive. Folio 50, where the book SETS IT
OUT -- « *Indikativo prezenta* : **me esas amata** (on amas me). », the
same down to « *Antea volitivo* : (to) **esez finita** », and the
« **me esabis amata** » of the antea tempi -- names it once, in the
sentence that introduces the antea tempi (« …dil voco pasiva… »), and
that sentence was the only one of them in the file. Recorded twice in
this journal as a consequence of the term (« Exponents in the Markdown,
and what the Markdown leaves out », « The Markdown carries what the
book sets apart »), and put to the
commissioner, the search terms being the one editorial act of `temi/`.

Two options were put: keep `\bpasiv` alone, or add the forms of the
book's own model verbs, *amar* and *finar*. Tried first over `chapitri/`
without writing anything: `\b(am|fin)(ata|ita)\b` added 22 blocks, every
one quoting a passive form. **Ruled: the forms added.** Written
`\bpasiv|\bam[ai]ta\b|\bfin[ai]ta\b`: the file prints its terms by
splitting the pattern on « | », and `(am|fin)(ata|ita)` would have come
out in four pieces. The same four words are matched.

The 22, each read: 19 in VERBO -- the three participles « **am-at-a**
(qua esas amata) », « am-it-a », « am-ot-a »; the passive's eight simple
tenses and moods and its four antea tempi; « **me esabis amata** »;
« **amesar** = … esar amata » and its note (3); and its note (4), whose
second paragraph lists « *amar, amir, amor; amanta…; amata, amita,
amota* », the forms one rule teaches, active and passive. Then
KONJUGO-SISTEMO DI IDO's note (2), which sets « *amita, amata* » against
the German forms; SUFIXI's **-ind-**, « *qua meritas esar amata* »; and
VORTORDINO's block of examples, « **El esas laudata ed amata da ti
omna…** ». Not one of the 41 went out.

What moved: `temi/pasivo.md` 41 -> 63 blocks, 22,614 -> 29,648 bytes;
`temi/index.md` its line; `temi/` 172,011 -> 179,045 bytes. The other
eight topics, the index's unnumbered figure (247,486 characters),
`gramatiko.md`, `chapitri/`, `afixi/`, `index.html` and the PDF
unchanged. README's table, 41 -> 63. One witness, the term, 267 -> 268.

## Exemple : π, one paragraph

6 December 2026. **FOLIO 96'S « exemple : » DOES NOT END ITS PARAGRAPH.**
The commissioner: « "exemple:" and the pi symbol are in the same
paragraph, and both should be justified ». The transcription read two
paragraphs, « …o senfina, exemple : » the last line of one, « = 3,14159...
: *tri, komo…* » the first of the next, and the volume set them so: the
first line ragged, the second indented. « Ol konvenas precipue por la
decimala nombri longa o senfina, exemple : π = 3,14159... » is one
sentence.

Measured on the photographed spread (spread 51, left half, 700 px for
the page), ink at a threshold of 110 then 140, each line's extent:

* « cipue … exemple : » ends at column 665, every full line of the page
  at 665-666: it reaches the margin. Its word spaces are 12-14 px, the
  full line above's 9-11: stretched, as a justified line is and a
  paragraph's last line is not.
* « = 3,14159... » begins at 143, its « = » (145 at the darker
  threshold, the « = » pale at its ends), the full lines at 124-125, the indented « La sama
  procedo » and « 3ª. On povos » at 147: 19 px in, against 22-23 for a
  paragraph. Not a paragraph's indent.

At the photograph's scale, 542 px for the volume's 91.69 mm measure, π
and a word space (7.21 + 2.84 pt, 3.53 mm) are 21 px: within 2 px of the
white before « = », as near as the photograph tells -- the room of a
character the print does not show. Not more is claimed for it.

**A misreading, corrected in the transcription:** « exemple : » ends on
`\nl`, and the blank line and its « no white » comment before the « = »
line go: one paragraph, both lines justified. The ruling's first
argument, empty, becomes `\hphantom{π}`: giving `#1`, the line keeps
1925's white before « = », where empty it would have opened flush. The
leaf's note records it; the preamble's comment at `\VUpi` and the two
places that quoted `\VUcorrige{}{π}` (« The book's numbers », CLAUDE.md's
thirty-second time) are bracketed where written.

What moved: two lines of PDF page 98 against `main`, « exemple : »
justified to the margin and « π = 3,14159... » flush left, re-spaced;
the text layer the second line's indent. `tools/tags.py` 1312 -> 1311
P. `index.html` and its count, « 1231 alinei » -> « 1230 »;
`gramatiko.md` 495,505 -> 495,504 bytes, two newlines a space; 1731 ->
1730 blocks, `chapitri/nombri.md` 55 -> 54; `temi.py` searches 1668
blocks, and `temi/` and `afixi/` do not move. No address moves: the page
gives a paragraph no id. Witnesses 268 -> 269, the π ruling's repointed
to its new first argument, and the misreading's own. `tools/hbox.txt`:
the same boxes, two further down for the leaf's note. veraPDF 1a PASS;
the checks: 1 to 7 as on `main`; 8 to 12 raise without the scan.

## The second typo list

**ANOTHER READER'S LIST OF « FIFTY-ODD TYPOS », PUT TO THE COMMISSIONER
ITEM BY ITEM, AND IT FOUND OUR MISREADINGS AS WELL AS THE PRINTER'S.** On
6 December 2026 the commissioner brought a list another AI had drawn from
the PDF -- Ido slips, words of Ido wrong in their context, foreign
examples misformed, numbering and references, punctuation -- and asked to
go through it one by one, having already found that some are typos and
some are good Ido.

**How each item was checked before it was put.** Each was found in the
transcription, its earlier rulings and the journal searched, and its line
cropped from the photographed spread (spreads 008-118 here; 007 and 120
fetched from the commissioner's Drive for the AVERTO and the back cover),
the doubtful letters enlarged five times.

* **Every item is on the page as quoted**, the PDF being the 1925 print
  wherever no ruling has touched it.
* **Six are the transcription's, not the printer's**: the print is right
  and we read it wrong -- folio 30 « kompreneble » (read « komprenebla »),
  32 « suficas » (« sufikas »), 86 « suficas » (« sufias »), 113
  « konve- / nanta » (« konvena- / nanta »), 157 the italic « agez »
  (« ayez »), and very probably 163 « sali- / zebla » (« saligebla »),
  where the photograph is out of focus at the gutter: the first letter
  of the line shows no ink below the baseline, where the g of « saligar »
  on the line above descends 5 px. To be seen on the book. [Seen: printed
  « salizebla », the commissioner, 6 December 2026.] [Eight: folio
  54's « l'uzo » and folio 56's « olu », read « d'uzo » and « elu »
  through stains, the commissioner seeing them printed -- see their
  rulings below.] [Nine: folio 110's « serait », read « scrait » on a
  photograph that shows the e without its bar -- the commissioner, on
  the book.] [Ten: folio 73's « nam E. dicas », a stop read as a comma
  through a smear -- the commissioner, on the book.] [Eleven and twelve:
  folio 156's « sendar » and « Ioannes », ruled typos on 27 November as
  « scndar » and « Icannes » -- the commissioner, on the book: printed
  whole.]
* **Six were settled before**: § 55 used twice (§ 9 above; 56 follows on
  folio 67, so no number can move); « V. p. 217 » and the TABELO's
  « absoluta participo 112 », the book's way of naming the page where a
  section opens (« The TABELO's page numbers »); the « ) » after
  « lektesar », ruled kept as the quoted source's; the quotations of
  folios 145 and 217, one mark serving two (« Unclosed quotations checked
  against the page »).
* **One follows from an earlier ruling**: folio 209's « pre- / zentas os »
  is a fifth « prezent- », which the ruling of « Tante male; prizentar »
  missed, the word broken across the line.

### Rulings

* **Folio 27, « Voronef »** -- Воронеж, which the list's French
  transliteration (« Kharkov », « Dniepr », « Khabarovsk ») writes
  « Voronej »; no spelling « Voronef » is known to me. Ruled corrected:
  `\VUcorrige{Voronef}{Voronej}`.
* **Folio 31, « La sufixe -er ed -est »** -- in an Englishman's remark the
  book gives in Ido; « -e » makes an adverb, and the same remark says « ta
  sufixi » two lines on. Ruled corrected: `\VUcorrige{sufixe}{sufixi}`.
* **The five certain misreadings, corrected in the transcription**, each
  leaf with its note: folio 30 « Ma kompreneble » (the adverb, read
  « komprenebla » as at folios 17 and 95 before it), 32 « suficas
  komplete » (« sufikas »), 86 « suficas por sugestar lu » (« sufias »),
  113 « konve- / nanta » (« konvena- / nanta », a syllable doubled
  across the line), 157 the italic « agez por ke ni enirez » (« ayez »,
  its g taken for a y; enlarged five times). Folio 163 waits on the book.
  [Seen on it since: « sali- / zebla », corrected -- below.]
* **Folio 43, note (2), « nederminita »** -- a syllable dropped; the book
  writes « nedeterminita » 21 times. Ruled corrected:
  `\VUcorrige{nederminita}{nedeterminita}`.
* **Folio 56, « la helpolingo »** -- the u of « linguo » dropped;
  « helpolinguo » 18 times elsewhere. Ruled corrected:
  `\VUcorrige{helpolingo}{helpolinguo}`.
* **Folio 102, « esas nomizat inversigo »** -- an elided participle, rare
  in the book (« subit acidento », folio 93, the only other; folio 113
  writes « la aranjo nomizata absoluta participo » in full), but the
  elision is the book's own rule (folio 29): **kept as printed**.
* **Folio 103, note (4), « questiono di Pilatus à Iesu-Kristo »** -- the
  French « à » for Ido's « a »; the book's six other « à » are French (« à
  peu près », « deux à deux »…) or a pronunciation (« à 'tush »). Ruled
  corrected: `\VUcorrige{à}{a}`.
* **Folio 106, note (1), « Me judicas lu kom benigna »** -- the answer to
  « Quala vu judikas lu » on the same line; judik- 31 times, and no verb
  « judicar » (« judiciar » gives « judicias »). Ruled corrected:
  `\VUcorrige{judicas}{judikas}`, bold as printed.
* **Folio 121, « de partikulo nevarieba »** -- the l of -ebl- dropped;
  « nevariebla » 7 times, « variebla » 3. Ruled corrected:
  `\VUcorrige{nevarieba}{nevariebla}`.
* **Folio 145, note (1), « e quo esus : plenaghulo? »** -- I put it as an
  Ido « plenagulo », a needleful, beside folio 144's « aguledo ». The
  commissioner: it is ESPERANTO, « plenaĝulo », an adult, in the
  substitute spelling « gh » for « ĝ » the book uses for Esperanto (« chi »,
  « ghi », folio 191) -- the note's point is what a « plen- » compound
  ends up meaning, against « plenboko » / « bokedo » before it. My count
  of the book's « gh » had the answer in it, « ghi » and « kushighi »
  being that same spelling, and I read it as a list of exceptions instead.
  **Kept as printed.**
* **Folio 180, « ed ultree, omna speci de nesistemo »** -- the adverb
  folio 83 forbids (« nultempe on bezonas adverbigar ultre »), but in
  Jespersen's words, reported from *Progreso*, II, 583: the quoted
  source's, as « lektesar) ». **Kept as printed.**
* **Folio 209, « la verbi, en ica linguo, pre- / zentas os »** -- a fifth
  « prezent- » for « prizentar », missed by the ruling of four (« Tante
  male; prizentar ») because the word is broken across the line. Ruled
  corrected like the four: `\VUcorrige{pre}{pri}` on the first half, the
  break kept.
* **Folio 216, « nur da adverbo relanta la verbo »** -- the syllable -at-
  dropped; no « relar » in Ido, « relatanta » 11 times. Ruled corrected:
  `\VUcorrige{relanta}{relatanta}`.
* **Folio 219, « Bi-punto (:) … ol dikas, ke »** -- a k for a c; no
  « dikar » in Ido, the forms of « dicar » 382 times. Ruled corrected:
  `\VUcorrige{dikas}{dicas}`.
* **Folio 225, the TABELO's « Demonstativ adjektivi-pronomi »** -- an r
  lost; the chapter's title on folio 36 reads « DEMONSTRATIV », and the
  book writes « demonstrativ- » eight times more. The journal had called
  it « its own misprint » (« The tables of contents, capitalised as the
  TABELO »). Ruled corrected: `\VUcorrige{Demonstativ}{Demonstrativ}`.
* **Folios 14 and 206, « ta letro » for a letter of the alphabet** -- « la
  lingui uzanta ta letro, qua sonas *k* », « li generale prenis ta letro
  por la pluralo »; Ido's « letro » is a missive, and the book says so 26
  times out of 28, while « litero, literi », 27 times, is always of the
  alphabet -- three lines after the first, « pronuncante ta litero »; six
  after the second, « la sol verbal litero ». The French « lettre », which
  is both. Ruled corrected, one ruling for the two:
  `\VUcorrige{letro}{litero}`.
* **Folio 54, « pro que vi interdisputas ed interkombatas? »** -- in a
  bold example of the verbs in *inter-*; Ido has no « que », and « pro quo »
  stands in the book 21 times, « pro que » here alone. Ruled corrected:
  `\VUcorrige{que}{quo}`.
* **Folio 54, note (1), « On ne obliviez d'uzo tre komoda »** (*Progreso*,
  IV, 147) -- I put it as a typo of the print, an elision of « de » Ido
  does not have, « obliviar » taking a direct object everywhere else;
  enlarged ten times, the letter before the apostrophe showed a bowl left
  of its stem, paler than the stem, and I read a d. The commissioner: the
  print reads « l'uzo », and there is some sort of stain on the letter. A
  MISREADING, then, the seventh of the list: corrected in the
  transcription. A pale bowl is what a stain looks like; a letter whose
  parts are not equally dark is to be put as doubtful, not read.
* **Folio 56, note (1), « li recevas elu (v. § 52) »** -- « elu », her,
  standing for the « dezinenco » of the line the call hangs on (« Le
  *simpla* … ne bezonas dezinenco : *tre, tro, plu*… »), which Ido calls
  « olu ». Enlarged eight times, the first letter showed the crossbar of
  an e, pale; after folio 54 I put it as doubtful and asked for the book. The
  commissioner: printed « olu », with some kind of stain on the letter. A
  MISREADING, the eighth of the list, the second through a stain:
  corrected in the transcription.
* **Folio 58, « en la maxim, minim granda quanteso / a grado »** -- « a »,
  to, between the two words the book joins by « o » everywhere else: « en
  kelka grado o quanteso », « en tanta grado o quanteso » (folio 44),
  « granda quanteso o alta grado » on this page. The letter clean, enlarged
  six times. Ruled corrected: `\VUcorrige{a}{o}`.
* **Folios 74 and 86, « propozicioni » for prepositions** -- in the
  quotation of *Progreso* (II, 33), « Quankam la tri (prepozicioni *da,
  de, di*) esas necesa, existas por li, quale por mult altra propozicioni,
  kazo-limiti », the right word on the line above; and « Ma preferez la
  propozicioni primitiva a l'adverbi prepoziciona », which goes on to name
  them, « pri, segun, inter ». Clauses for prepositions, both printed so,
  cleanly, enlarged five times; « propozicion- » 42 times besides, always
  of a clause, « prepozicion- » about 120. Ruled corrected, one ruling for
  the two: `\VUcorrige{propozicioni}{prepozicioni}`.
* **Folio 81, « kontigueso o kontrakto »** -- under *proxim*, sending the
  reader to *an*, which § 59 (folio 68) gives as « relato di kontigueso o
  di apogo, tale ke la kozo kontaktas o preske »: a contract for a
  contact, an r added; « kontrakto » here alone, « kontakt- » three times,
  of things touching. The r clean, enlarged four times. Ruled corrected:
  `\VUcorrige{kontrakto}{kontakto}`.
* **Folio 145, « la tristiganta novajo quan vu savigas da me »** -- the
  list read « da » as a slip for « a me ». It is the book's own rule for
  *-ig-* with a transitive root, ten pages on: « vidigar ulo da ulu =
  *igar, ke ulo videsez da ulu* » (folio 155), « me sendigos a vu ta libro
  da Petrus », « me vidigis mea domo da Ioannes » (folio 156) -- the news
  made known *by* me. **Kept as printed**; « a me », the commissioner
  adds, would be an error.
* **Folio 163, « Karno esas sali- / gebla ma ne saligebla »** -- the
  misreading the photograph could not settle, the line's start out of
  focus at the gutter: no ink below the baseline under its first letter,
  where an italic g descends 5 px. The commissioner, on the book: printed
  « sali- / zebla », meat can be salted and not salified, as the sentence
  before (« Ne konfundez *saligar* … a *salizar* ») wants. Corrected in
  the transcription; the eighth misreading of the list is this one
  confirmed, the count unchanged.
* **Folio 187, « la koncio dil skopo vizita »** -- I glossed it « visited »,
  from *vizitar*; the commissioner corrected me: « vizita » is the past
  passive participle of *vizar*, viz-it-a, the aim that was aimed at,
  where the book, of an aim pursued, says the present, « skopo vizata »
  (folio 107), « kozi vizata » (108), « vizata o persequata » (110), and
  « Ido, qua ne vizas neutil eruditeso » four lines up. The letter clean,
  enlarged five times. Ruled corrected: `\VUcorrige{vizita}{vizata}`.
* **Folio 221, « nam kande on parolas od ulu, on ne klamas : « Sioro! » »**
  -- « od », or, for « ad », to: one speaks to someone; the book's own
  « voko od interpelo » two lines up is the « od » it means. A clean round
  o, enlarged six times. Ruled corrected: `\VUcorrige{od}{ad}`.
* **Folio 73, note (2), « The governement of the people by the people »**
  -- Lincoln's English with the French « gouvernement » crossed into it,
  the kind of the foreign words ruled on 27 November (« Foreign words
  misformed in the print »). Clean, enlarged six times. Ruled corrected:
  `\VUcorrige{governement}{government}`.
* **Folio 90, « Ke = D. *das*; E. *that* »** -- the German article or
  relative pronoun for the conjunction, which the book writes « dass » on
  the pages either side, « *sei es* (dass) » (folio 89), « *trotzdem* dass »
  (folio 91). The German of 1925 wrote « daß »; the book sets no ß, and
  the correction follows the book. Ruled corrected:
  `\VUcorrige{das}{dass}`.
* **Folio 91, « Quankam = … E. *as though, as if* »** -- « although »,
  glossed by the English of « Quale se », the entry before it on the last
  line of folio 90; the German, French, Italian and Spanish (*obgleich*,
  *quoique*, *quantunque*, *aunque*) all say « although ». The compositor
  setting again the line he had just set. Ruled corrected, the gloss
  whole: `\VUcorrige{as though, as if}{although, though}`.
* **Folio 110, « Elle nous a écrit / qu'*elle scrait ici demain* »** --
  the French conditional that Ido sets in the future, « el skribis a ni ke
  *el esos* hike ». On the photographed spread, enlarged six times, the
  letter after the s has no bar, and it was put as a typo, kin to folio
  156's « scndar ». The commissioner, on the book: an e, printed
  « serait ». A misreading, corrected in the transcription; the ninth of
  the list.
  **Folio 156's « scndar » and « Icannes »**, ruled typos on 27 November
  from the photographs -- the survey supposing an e without its bar and an
  o open on the right, a damaged sort -- may be the same thing: a letter
  the photograph does not show whole. Put to the commissioner, to be seen
  on the book. [Seen: both printed whole, « sendar » and « Ioannes », the
  commissioner, 6 December 2026 -- misreadings, corrected in the
  transcription, their two `\VUcorrige` gone.]
* **Folio 209, « *amabais, amesteis, habais, habíais* »** -- in
  Beaufront's list of Spanish second persons plural ending in -is, two
  forms Spanish does not have: « amesteis » for « amasteis », the
  preterite of amar (« temis- / teis », the same tense of temer, at the
  end of the line), and « habais » for « habéis », the present of haber, beside its
  imperfect « habíais » (« hayáis », the subjunctive, is further from the
  print). The Spanish-accents entry left them aside as a wrong vowel, not
  a missing accent. Both clear on the spread, enlarged four times. Ruled
  corrected, italic as printed: `\VUcorrige{amesteis}{amasteis}`,
  `\VUcorrige{habais}{habéis}`; « -is » ends both either way, and the
  argument does not move.
* **Folio 205, note (1), « A. Meillet, *Introduction à l'étude comparative
  des langues indo-européennes*, p. 293-599 »** -- the figures clear on
  the spread, and a page the book never had: xxvi + 496 pages in the
  edition of 1915, 516 in a printing of 1953. The commissioner's scans of
  the edition of 1908, pages 292 to 301: « B. Démonstratifs, indéfinis,
  interrogatifs, etc. » opens on p. 292; the sentence Beaufront
  translates, « Le sens précis de \*k₁- est bien défini par le fait que
  c'est le démonstratif qui, uni au mot « jour », donne le sens de
  « aujourd'hui » », is on p. 293; the far object's \*w, \*n, \*l on
  p. 294; the interrogative stems in \*kʷ on p. 295 -- which is what
  folio 206's note (2) cites at « p. 295 », so the pagination is
  Beaufront's; « b. Flexion » from p. 296; « C. Pronoms personnels » in
  the middle of p. 300. « 299 », a 2 for the printed 5, is the one
  reading of one figure changed that falls in the section, at the last
  full page of its flexion; « 293-294 », what Beaufront paraphrases,
  would change two. The likeliest end, not one the scans prove. Ruled
  corrected: `293-\VUcorrige{599}{299}`.
* **The back cover, « *Vollständiges Wurzelwörterbuch Ido-Deutsch* …
  bindita fr. Suisa 4.50 plus afranko; broshita fr. Suisa 5.50 »** -- the
  bound copy cheaper than the paperback, where the *Taschenwörterbuch* on
  the next line has them the usual way round (« brosh. fr. S. 2.50; bind.
  fr. S. 3.00 »). As printed on the photographed back cover (spread 120).
  A bookseller's price, not Beaufront's text, which nothing in the book
  can check; and a fault, if it is one, that cannot be placed -- the words
  swapped or the figures, with « plus afranko » standing by the bound copy
  alone. **Kept as printed**, a leaf note recording the inversion.
* **Folio 37, note (1), « istu, estu, ostu, osto (inspirita da *iste, ista
  istud* Latina) e simetra kun *ilu, elu, olu*). »** -- two faults of the
  print, clear on the spread: the comma missing between « ista » and
  « istud », which « hic, haec, hoc » on the line above has, and one « ) »
  too many. Either bracket could be the stray one; the commissioner ruled
  out the one after « Latina », so that the bracket runs « (inspirita da …
  Latina e simetra kun … olu). », describing its forms as the bracket
  before it does (« (inspirita da *hic, haec, hoc* sen *h*) »), and
  « olu). » keeps its stop as printed. Ruled corrected: `\VUcorrige{}{,}` in
  the italic, `\VUcorrige{)}{}`. **And a misreading found on the way**:
  « *ilu, elu, olu* » was read italic whole; enlarged eight times, the
  italic is the first vowel alone -- « *i*lu, *e*lu, *o*lu », the « l »
  and « u » upright with their serifs, like the « l » of « Latina » -- the
  gender vowel set apart as « **icu, ecu, ocu** » are. Corrected in the
  transcription.
* **Folio 66, « Retroe (de la prefixo *retro*) = per iro inversa del
  avanco, / desavance) : »** -- a « ) » that closes nothing, clear on the
  spread: the one bracket of the two lines is closed after « *retro* ».
  Taken out rather than a bracket opened, which would have wanted the
  comma replaced too: two glosses separated by a comma, « per » and a noun
  and then the adverb, as in « **Itere** (de *iterar*) = per itero,
  iterante. » a few lines up. Ruled corrected: `\VUcorrige{)}{}`.
* **Folios 7-8, the AVERTO, « Cetere, ica *Kompleta Gramatiko* destinesas
  precipue al personi … »** -- the quotation with which Beaufront resumes
  the translation of the preface of 1908 (« Nun ni finos, durante la
  traduko quan ni interruptis : ») opens on folio 7 and runs over folio 8
  to « …aquirar olu ed uzar olu. » and the signature, and nothing closes
  it: on the spread (007), folio 8's only guillemets are those of
  « naturala ». The fault of the 27 unclosed quotations ruled on 5 December,
  and closed as they were, where the quotation ends -- here before the
  signature, where the translation of 1908 stops. Ruled corrected:
  `olu.\VUcorrige{}{ »}`. The second paragraph, « Nam li kustumigas… »,
  keeps its head as printed, with no « : the rulings have closed
  quotations, never reopened them at a paragraph.
* **Folio 67, note (1), « En Progreso : « Ne » freque renkontresas en
  l'expresuro *ne nur… ma (anke).* » La du parti … Ex. : « *Ne nur me
  hungras* … *ma anke vino.* » (VII, 484.) »** -- two « and three », the »
  after « (anke). » without a « of its own. I put it first as the book's
  way, one « opening two quotations at once, the *Progreso* sentence and
  the word « Ne », as one » closes two at folios 49, 57, 145, 153-154 and
  217. Wrong: the commissioner looked the page up, and photographed it.
  *Progreso* VII, 484, « Vortordino », the Respondo to Dro Hermann: the
  lead-in is not there -- it is Beaufront's own; « La du parti di ta
  expresuro devas pozesar singla nemediate *avan* la parti di frazo … e
  qui esas quaza alternativi » paraphrases « Rezume, same kam *ne* e *nur*
  singla aparte, *ne nur* (e *ma anke*) devas pozesar nemediate avan la
  parti di frazo quan li relatas, e qui konstitucas quaza alternativi »;
  and only the examples are quoted, between *Progreso*'s own guillemets,
  its footnote 1 brought into them as « (Remarkez ke, kande la verbo …) ».
  So « *Ne* » is the word quoted and closes itself, and the » after
  « (anke). » closes nothing. Ruled corrected: `\VUcorrige{ »}{}`.
  (Beaufront's first example is not *Progreso*'s either -- « ma **anke**
  mea kamaradi durstas » for « ma mea kamaradi durstas » -- and is his
  text: left alone.) The lesson: a mark that counts as the book's way by
  its pattern is still to be checked against the source, where the source
  can be had.
* **Folio 73, note (2), « nam E, dicas *by*, ne *through* »** -- « E »,
  the book's abbreviation for English, written « E. » some sixty times; a
  comma makes it the conjunction, which every other « E, » of the book is.
  On the spread, enlarged seven times, the mark dropped below the line
  like the comma after « *by* », and I put it as a typo. The commissioner,
  on the book: a full stop, printed, smeared. A misreading, corrected in
  the transcription; the tenth of the list. A smear that lengthens a stop
  into a comma is the stain of folios 54 and 56 again: the photograph
  shows the ink and the dirt as one.
* **Folio 107, « (quale en l'indikativo),ma kom plu o min dubebla »** --
  no space after the comma, in a full justified line: a space the
  compositor left out. Scanned for, a comma followed straight by a letter
  is this one alone in the transcription. Ruled corrected:
  `),\VUcorrige{}{ }ma`, as folio 16's « en -ar » was given its space.
* **Folio 139, « ordinare on ne uzas *-ala*, ma nur *a-* Ex. : omnadia,
  singladia … »** -- two faults of the print, clear on the spread
  enlarged seven times: the ending set with its hyphen after it, where the
  same sentence writes « *-ala* » hyphen first -- compounds take not
  *-ala* but plain *-a*, *omnadia*, *internaciona* --; and no stop before
  « Ex. : », which every other « Ex. : » of the book has a mark before («
  …to. Ex. : », « …e. c. Ex. : », « …o). Ex. : »). Ruled corrected, « ma
  nur *-a*. Ex. : »: `\textit{\VUcorrige{a-}{-a}}\VUcorrige{}{.}`, the
  ending italic as printed, the stop roman.
* **Folio 199, Couturat quoted: « ke la finalo- **u** nule indikas la
  personi »** -- the hyphen set against the noun and a full word space
  before the bold ending, clear on the spread enlarged seven times; the
  transcription had it right. The same page writes « la finalo **-u** »
  three times more (« ke la finalo **-u** esis institucata », « Uzez la
  finalo **-u** », « La finalo **-u** indikas personi »), and the book
  writes the phrase two ways, « la finalo **-a** », « **-e** », « (finalo
  **-i**) », the hyphen on the ending, and « la finalo **o** », « **a** »,
  with none; never « finalo- ». Ruled corrected, « la finalo **-u** »:
  `finalo\VUcorrige{-}{} \VUgras{\VUcorrige{}{-}u}`, the hyphen bold with
  its ending, as on the rest of the page. The quotation (*Progreso*, II,
  602) was not checked against its source.
* **Folio 90, the gloss of « Ecepte se »: « D. *ausserwenn* … S.
  *exceptuado si* »** -- found while checking « Ke = D. *das* » two lines
  above, and missed by the 27 November pass over the foreign words, which
  ruled « come si » on this page and kept its Italian graves. Both are as
  the transcription has them, clear on the spread enlarged seven times.
  German has no « ausserwenn »: « außer wenn » is two words, in 1925 as
  now, and the book never sets ß. Spanish « exceptuado » is a participle,
  « excepted », which cannot open a clause: « excepto si » or
  « exceptuando si ». Either the press dropped an n, or Beaufront made a
  calque of the French « excepté si » just before it; ruled the smaller
  change that gives Spanish. Ruled corrected, both:
  `\VUcorrige{ausserwenn}{ausser wenn}`,
  `\VUcorrige{exceptuado}{exceptuando}`, italic as printed.

### What moved

**TWELVE OF THE READINGS PUT IN DOUBT WERE OURS, AND SEVEN OF THEM THE
PHOTOGRAPH'S DAMAGE.** Of the fifty-one items, 30 ruled corrected, 5 kept,
10 misreadings of the transcription, 6 settled before; found on the way,
folio 90's « ausserwenn » and « exceptuado si », ruled corrected, and
folio 156's « scndar » and « Icannes », typos ruled on 27 November from
the photographs, which the book prints whole. Every letter the photograph
showed without a stroke -- the e's bar in « scrait » and « scndar », the
o's right side in « Icannes » -- the book prints whole; a stain
(« d'uzo », « elu »), a smear (« E, ») and the blur at the gutter
(« saligebla ») hid four more. A letter that lacks a stroke on the
photograph is not a typo until the book has been seen. And one judgment of
« the book's way » made from the page alone, folio 67's « (anke). » »,
fell when the commissioner read its source (*Progreso* VII, 484): the
quotations of folios 49, 57, 145, 153-154 and 217 were judged the same
way, and their sources have not been read.

From `main` (585e2ca) to the end of the list:

* `gramatiko.md` 495,504 → 495,517 bytes; `temi/` 179,045 → 179,055
  (« infinitivo », « kondicionalo », « participo », « pasivo »);
  `temi/index.md`'s unnumbered blocks 247,486 → 247,493 characters;
  `afixi/` 133,595 → 133,596 (« -al- », « -ig- », « -iz- »); 21 files of
  `chapitri/`.
* Anchors 868, paragraphs 1230, notes 412, blocks 1730: unchanged. Soft
  hyphens 908: unchanged.
* `\VUcorrige` in the text, comments aside, 216 → 252: 38 set, two of 27
  November's taken out. Witnesses 269 → 315, none deleted.
* The PDF: 37 pages differ from `main`'s, one or two lines each -- 10, 16,
  29, 32, 33, 34, 39, 45, 56, 58, 60, 68, 69, 75, 76, 83, 88, 92, 93, 105,
  108, 109, 112, 115, 123, 141, 159, 165, 189, 201, 207, 208, 211, 218,
  221, 223 and 227 -- each the page of an item, and no other. The same
  overfull boxes. veraPDF 1a PASS; checks 1 to 7 as on `main`, 8 to 12
  raise without the scan.
* Two commit messages of this list say what is not so. c60a43c's « one
  line each of seven PDF pages » was six: 32, 33, 34, 88, 115 and 159.
  f0d7c1e's « tools/hbox.txt: line numbers only »: `tools/hbox.txt` did
  not change in that commit. A commit message cannot be corrected where it
  is written; it is corrected here.

## The contents without the note call; the folios of the right-aligned lines

**« AVERTO (1) » IN THE PAGE'S TABLE OF CONTENTS NAMED THE CHAPTER WITH A
NOTE CALL.** The commissioner, 6 December 2026: the « (1) » is a footnote
call, and a table of contents should not carry it. The title of folio 5
calls its note from the title itself (`\VUtitreAppel`), and the page took
the chapter's name from the heading's text, call included. The PDF's
bookmarks, written by hand in `content/90-marks.tex`, have always read
« Averto ».

* `title_label()` in `tools/html.py`: a title as it NAMES its chapter, read
  from the transcription with its `\VUtitreAppel` left out. The table of
  contents uses it, and so does `check_contents()`. The heading keeps its
  call, which is the book's, and the address does not move: the chapter's
  id is still made from the whole title, `#averto-1`.
* **On the way, the chain button's name.** The copy-link button beside
  each chapter title took its accessible name, `aria-label`, from the
  heading's HTML, which opens on the folio's link. So 49 screen readers'
  names read « Kopiar la ligilo di 11ALFABETO », and « … di 5Averto (1) ».
  It now uses the same label as the contents, capitalised as the TABELO:
  « Kopiar la ligilo di Alfabeto ».

**THE FOLIO OF A RIGHT-ALIGNED LINE STOOD AGAINST THE LINE.** Also the
commissioner, the same day: on folio 8, the signature « L. de Beaufront. »
carried its folio at the right, beside the name, and not in the margin
where every paragraph's and every centred line's folio stands. The rule
that puts the opening folio in the margin listed the paragraphs, titles,
centred lines, tables, subheadings, the notice and the portrait. It did
not list the right-aligned lines (`.fer`, two in the book) or the
asterisms (`.orn`, three). The asterism's folio stood in the centre, and
inherited the asterism's letter-spacing besides: « 1 8 6 ». Both are added
to the rule, desktop and phone. On a phone every folio comes back into the
flow, as before; the asterism's is no longer letter-spaced.

Checked by rendering the page before and after (Chromium, 1200 and 390 px
wide). Only `index.html` changes: `gramatiko.md`, `chapitri/`, `temi/`,
`afixi/` and the PDF do not move, the PDF rebuilt and rendering identical
page for page. Anchors 868, paragraphs 1230, notes 412, blocks 1730.
Witnesses 269 -> 272. veraPDF 1a PASS; the checks: 1 to 7 as on `main`; 8
to 12 raise without the scan. [Not so since the commissioner's
second word, below: `chapitri/`, `temi/` and the PDF's bookmarks move
too.]

**AND THE MARKDOWN'S TABLES, AND A SECOND TITLE WITH A CALL.** Asked
whether the Markdown's indexes should drop the call as well, the
commissioner said yes, the same day. Looking for every place a chapter is
named, a second title turned up that calls a note: folio 118's « REGULI DI
DERIVADO *. », whose « * » calls the note at the foot of the page. It is
set in the title's own text, not by `\VUtitreAppel`, so `title_label()`
had let it through: the page's contents read « Reguli di derivado * », and
so did the PDF's bookmark, written by hand. « Averto » was the only one
the bookmarks had right.

* `title_label()` also takes off a star standing alone at the end of a
  title. No title of the book ends on one otherwise.
* `content/90-marks.tex`: « Reguli di derivado ».
* `tools/machine_readable.py`, `chapter_name()`: a chapter's name in
  `chapitri/index.md` is its heading with the call's link taken out of the
  page's HTML: « Averto », « REGULI DI DERIVADO ».
* `tools/temi.py` names a chapter as `chapitri/index.md` does, not by its
  file's heading. So `temi/index.md`'s two tables and its list of
  unnumbered chapters drop the call, and so do the three citations of
  REGULI DI DERIVADO in `komplemento.md`, `participo.md` and `pasivo.md`.
  A citation is a chapter's name too.
* **What keeps the call:** the headings. `# Averto (1)` in
  `chapitri/averto-1.md` and `## REGULI DI DERIVADO *` in `gramatiko.md`
  are the book's titles, and the note they call follows them. **The file
  names do not move:** `averto-1.md` is an address.

`temi/` 179,045 -> 179,027 bytes, 18 fewer: « (1) » with its space is
four bytes, twice, and « * » with its space two, five times.
`chapitri/index.md` loses six bytes. `gramatiko.md`, the chapter files,
`afixi/` and `temi/index.md`'s count of unnumbered characters do not move.
The PDF renders identical page for page; its outline changes by one
entry. Anchors, paragraphs, notes and blocks unchanged. Witnesses 272 ->
276. veraPDF 1a PASS; the checks: 1 to 7 as on `main`; 8 to 12 raise
without the scan.

**Merged after « The second typo list »**, which went into `main` first
(d6e23ee): `main` merged into the branch, the outputs regenerated and
checked again. The figures above were taken against the `main` before it.
From d6e23ee: `temi/` 179,055 → 179,037, the same 18 bytes; witnesses 315
→ 322, the same seven; `gramatiko.md`, `afixi/`, `chapitri/`'s chapter
files and `temi/index.md`'s count of unnumbered characters unchanged. The
PDF renders identical to d6e23ee's page for page, its outline differing in
one entry, « Reguli di derivado * » → « Reguli di derivado ». veraPDF 1a
PASS; checks 1 to 7 as on `main`, 8 to 12 raise without the scan; the same
overfull boxes. CLAUDE.md's thirty-sixth time.

## The title as the KONSTATO writes it

**THE PAGE NAMED THE BOOK IN A CASE THE BOOK NEVER USES.** The
commissioner, 6 December 2026: the KONSTATO gives the title as « Kompleta
Gramatiko detaloza di la linguo internaciona Ido », and the website should
too. The page's <title> and <h1>, its description and its JSON-LD name,
the PDF's /Title (and so its XMP dc:title), the citation line « Ek *…* »
heading every file of `chapitri/`, `afixi/` and `temi/`, `gramatiko.md`'s
title, the README and the brief all read « Kompleta Gramatiko Detaloza di
la Linguo Internaciona Ido », every word capitalised but « di la ». The
preamble said where that case came from: « in the case the README cites
them in ».

**What the book writes.** The cover, the half-title and the title page set
the title in capitals (« KOMPLETA GRAMATIKO DETALOZA », « di la »,
« LINGUO INTERNACIONA IDO »), which say nothing of case. In its own text
the book writes it three times, and always with a small d: the KONSTATO,
folio 4, « ica **Kompleta Gramatiko detaloza di la linguo internaciona
Ido** », whole; the AVERTO's notes, folios 6 and 7, « la « *Kompleta
Gramatiko detaloza* » » and « la *Kompleta Gramatiko detaloza,* ». So the
title is now written as the KONSTATO writes it, everywhere the project
names the book; the short form, as the AVERTO writes it (`temi/`'s
description of its blocks, `temi/index.md`'s heading, the README's).

**What keeps its capitals:** the cover, half-title and title page in the
transcription, which are the book; the comments of `tools/checks.py` and
`tools/tags.py` that quote the title page; this journal's earlier entries,
the record of what was. The PDF's file name, « Kompleta Gramatiko.pdf »,
has no third word to change.

**Nothing measured moves**: a capital and its small letter are one byte
each. `gramatiko.md` 495,517 bytes, `temi/` 179,037, `afixi/` 133,596;
anchors, paragraphs, notes and blocks unchanged; 138 files differ, each by
its case. The PDF renders identical page for page; its /Title and dc:title
read the KONSTATO's form. Witnesses 322 -> 324: the /Title one repointed,
not deleted, and two added, the page's <h1> and the Markdown's citation.
veraPDF 1a PASS; checks 1 to 7 as on `main`, 8 to 12 raise without the
scan; the same overfull boxes.

## Two make targets: all and verify

**THE CHECKS BEFORE A PUSH WERE NINE COMMANDS TYPED BY HAND, READ BY EYE
AGAINST FIGURES WRITTEN IN CLAUDE.md, AND NOTHING COMPARED THEM.** Every
entry above that ends « witnesses N; veraPDF 1a PASS; checks 1 to 7 as on
`main` » was a reading of nine outputs against six lines of CLAUDE.md, the
README's witness count and the rule « THE BOOK NUMBERS LESS THAN HALF OF
ITSELF ». CLAUDE.md, under § 32: a number written by hand in a second
place is a number that will be wrong there. Now one command reads them and
compares, at the commissioner's request of 6 December 2026, the first
step of the refactor recommended that day.

**`make -f build.mk all`**: the volume, then `outputs` -- `html.py`,
`machine_readable.py`, `temi.py`, `afixi.py`, in that order, each from the
one before. `outputs` is always rerun, never judged up to date: the four
take about a second and a half together, and they read more than make
could be told of (`temi/` is emptied at every run).

**`make -f build.mk verify`**, `tools/verify.py`, after the volume is up
to date (make rebuilds it first if it is not). It exits non-zero on any
difference:

1. **The produced files**, `index.html`, `gramatiko.md`, `chapitri/`,
   `temi/`, `afixi/` (128 files): hashed, regenerated, hashed again. Any file
   changed, added or removed was stale or edited by hand. It is left
   regenerated, for `git diff`. `verify` does not depend on `outputs`, which
   would have regenerated a stale file before anyone could see it.
2. **The figures.** The generators' output is held to CLAUDE.md's five
   « python3 tools/… » lines, READ FROM CLAUDE.md, not copied into the
   tool. `temi/index.md`'s numbered and unnumbered counts (140 paragraphs;
   736 blocks, 247,493 characters; 26 of 49 chapters) are held to CLAUDE.md's
   « THE BOOK NUMBERS LESS THAN HALF OF ITSELF », whose sentence wraps where it will.
   The witness count is held to CLAUDE.md and the README. A figure that
   moves must be written in the same commit, or `verify` says which.
3. **The witnesses.**
4. **PDF/A-1a by veraPDF.** NOT CHECKED, exit 2 of `tools/verapdf.sh` (no
   Java, no Maven), is a failure: it is not a pass.
5. **The twelve checks, each held to what CLAUDE.md expects of it.**
   - Checks 1, 2, 3, 5, 6 and 7 must be silent.
   - Check 4 must fail once, at folio 174's « sen / fingro », and only there.
   - Without the scan (`scan/pages/f0001.jpg`), checks 8 to 12 must raise.
     `verify` reports « 1 to 7; 8 to 12 raise without the scan », NOT
     CHECKED, and does not count it a failure: no container has had the scan
     since « Folios 82 and 98 ».
   - With the scan: 8, 9 and 12 silent; check 10 at folio 136 alone; check
     11 on exactly 7 pages, all under 3.8 mm. **That branch has never run.**
     It is written from `checks.py`'s messages, and it will say so if they
     do not match. [It ran the same day, on the output of the commissioner's
     Mac fed to it by hand: it read it right, and failed on checks 10, 11 and
     12, whose figures were wrong. Check 11 is now 5 pages, and both figures
     are read from CLAUDE.md. See « Checks 8 to 12 against the scan, 6
     December 2026 ».]

**Two interpreters.** `tools/checks.py` imports `cache`, which imports
OpenCV at its head, so even checks 1 to 7 need cv2. In this container the
`python3` that has pypdf and pikepdf (3.13) has no cv2, and
`/usr/bin/python3.12` has cv2 and no pypdf. `build.mk` takes `PYTHON` for
the tools and `CHECKS_PYTHON` for the checks, the second defaulting to the
first:

    make -f build.mk verify CHECKS_PYTHON=/usr/bin/python3.12

An interpreter without cv2 is reported NOT RUN, a failure, with its
traceback. `checks` runs under `CHECKS_PYTHON` too.

**Tried, and it caught what it should.** The clean run: everything OK,
NOT CHECKED for 8 to 12, exit 0, 42 s, 36 of them the checks. Then four
faults planted at once: « 867 anchors » in CLAUDE.md, « 247,494
characters » in CLAUDE.md, a line appended to `gramatiko.md` by hand, and
the checks under the `python3` without cv2. Four failures, each named, exit
non-zero, `gramatiko.md` regenerated identical to the committed file.
The first clean run had failed too, on `verify`'s own fault: the CLAUDE.md
sentence wraps at « carry a / number », and the pattern wanted a space.

**On the way:**
- `tools/html.py`'s template held three `\d` in its JavaScript, invalid
  escapes in a Python string. Python 3.12 warns of them, and a later Python
  will refuse them. Now `\\d`: the string is the same, `index.html`
  byte-identical.
- The build's four `python3 tools/…` became `$(PYTHON) tools/…`, and the
  four witnesses that named them are repointed, not deleted.
- `.gitignore` said `checks/` was rebuilt by `make -f build.mk controles`,
  a target dfab5b7 renamed `checks`. Corrected where written.

**Nothing measured moves.** `make all` rebuilt the PDF, `tools/html.py`
being one of its prerequisites. 3,855 of its 3,857 objects are
byte-identical to the committed build. The other two are the document
information and the XMP, their dates, besides the trailer's /ID. The
committed PDF is kept. `gramatiko.md` 495,517 bytes, `temi/` 179,037,
`afixi/` 133,596; anchors, paragraphs, notes and blocks unchanged.
Witnesses 324 -> 331: four repointed, seven added (the three targets,
three of `verify`'s rules, the escaped `\d`). veraPDF 1a PASS; checks 1 to
7 as on `main`, 8 to 12 raise without the scan.

---

## Checks 8 to 12 against the scan, 6 December 2026

The commissioner ran checks 8 to 12 on the whole scan, on their Mac -- the
first run of those checks against `gramatiko.pdf` -- and sent the output,
then `scan/cache` (the 236 analyses, 956 KB) and five pages: leaves 8, 39,
52, 134 and 199.

**What CLAUDE.md expected, and what came.**
- Check 8: 236 juxtapositions. Check 9: silent. As expected.
- Check 10: folio 136, and seven lines more -- five on leaf 8, the
  KONSTATO, and folio 8's two signatures.
- Check 11: 7 pages, as written; but two over 3.8 mm, folio 130 at
  4.91 mm and folio 195 at 6.43 mm.
- Check 12, expected silent: folios 35 and 48, « 5 indented lines, 6
  paragraphs ».

`verify`'s with-scan branch, fed this output by hand, read it right and
failed on checks 10, 11 and 12.

**The figures had never been measured on this PDF.** Until e3eeb9d (25
August) the checks opened `main.pdf`, a file the build never made, and
CLAUDE.md's two figures come from those runs. No line of folios 130 and 195
has moved since the build of 16 August: what changed is the file measured.

**Run again here, on the cache: the same.** Checks 9 to 12 read only
`scan/cache` and the composed page, so they run without the scan's pages.
Check 11 came out identical line for line. Checks 10 and 12 accused four
pages more, folios 29, 79, 161 and 171. Those pages carry a fold or a speck
in the margin, which `_fold()` looks for on the page's image. Without the
image it returns False and says nothing, and the guard that sets those
pages aside is lost. A run on the cache alone is therefore not held to the
figures: `verify` says NOT CHECKED, and why.

### Folio 130: the volume's fault

**THE NOTES STOOD 4.7 MM TOO HIGH.** Registered on the body's baselines,
title and body agree to within 75-84 px of a constant 79 px. The fifteen
note lines sat at 19-29 px: 56 px (4.74 mm) above their places.
`tools/align_notes.py`, on the line tops, gives -55.9 px. The photographed
spread had already shown it, 3.7 to 4.7 mm, before the cache came: the rule
stood 0.7 mm under the descenders of « Pro analogeso », where 1925 leaves
about 4 mm.

**THE ORDINATE HAD BEEN MOVED THE WRONG WAY.** `tools/rule.py` measures the
rule at y = 1272 on the scan and gives 114.05 mm. It also warns that the
page opens on a title, and that the white before the title must be ADDED.
The source had 110.47 mm, 3.58 mm less. Set at 110.47 + 4.73 = **115.20
mm**. The notes now fall where the body does (79 px, 75-84, both), and
`align_notes` gives -0.1 px. Rendered at 100 dpi, page 132 is the only page
of the PDF that differs.

**The rule is still 14 px low, and that is not this page's alone.** We set
the rule `\VUsautFilet` above the first note: 52 px to that note's baseline,
on every page. 1925 leaves 66 px at folio 130, 70 at folio 35 and 63 at
folio 48. `align_notes` places the notes, so our rule comes 2 to 19 px from
where 1925 draws it. Three pages are not enough to set a constant of the
volume: recorded, not changed.

### Four faults of the detectors

**Folio 195: two slips that cancel.** The scan's detection misses
« tikala. », its line 5 being already the title. The composed page's
detection welds « vorto … (qualifikanta) » with « pri ta punto … » into one
band, 815-896 px. That makes 37 lines for 37, and check 11 pairs by rank
once the counts agree. Lines 5 to 9 were paired one apart -- the title with
« tikala. », the subtitle with the title -- hence 76 px.

From « pioniro » on, every line is within 8 px. On the photographed spread
every landmark is within 0.85 mm.

The slip shows in the widths: two consecutive pairs that disagree by more
than 30 % of the measure, and agree once shifted by one line. Over the 152
pages check 11 measures, folio 195 is the only one. `_slipped()` sets such a
page aside, NOTE, « vertical drift not measured ». A first criterion, a
run of consecutive pairs whose widths disagree, was set aside. 21 pages
have one such pair. A run of two also took the TABELO's folios 227 and
228, where check 11 finds nothing to say; a run of three would have been
a threshold fitted to one page. The shift is what tells a slip.

**Folios 35 and 48: a descender in the band.** On the scan « On darfas
dicar » and « Memorez bone » are indented like their neighbours, about +35
px. The cache measured them at +1 and +2 px. The « p » of « propoziciono »
and of « praktikesas », at the margin of the line above, drops its
descender into the top row of the next band, and the band's x0 is the
descender's. `_core_x0()` measures a line's left edge on its core instead:
the rows carrying at least 40 % of the band's heaviest row. Without the
image, the cache's x0 stands.

**Leaf 8: lines laid at their ordinate, and a title taken for a folio.**
The KONSTATO writes its four signatures and its date BEFORE the text, and
sets them below it. Check 10 pairs the page's lines with the
transcription's by rank, so it judged the signatures (+568 to +634 px) as
text lines, and the date's 6.77 mm (+82 px) as a stray space.

`_page_order()` now puts each line flagged `absolute` at the composed band
nearest its ordinate, read from its macro in the page's block, and the
other lines in the bands that remain. If a count disagrees, nothing moves.
The six pages with absolute lines (leaves 3, 4, 8, 13 and 119, folio 176)
all give as many ordinates as lines.

It still did not reorder leaf 8. The check drops a first band that is
short and centred, taking it for the folio, and leaf 8 has no folio: its
title went, 12 bands for 13 lines. A first band is now dropped only on a
page that has a folio. Leaves 8, 9 and 15 thereby get their line endings
checked for the first time. Leaf 9's line 28 is noted « end of paragraph
running to the margin », a NOTE.

**Folio 8: a line set flush right.** `\VUauFer` sets « L. de Beaufront. »
and « L. B. » at a measured recess from the RIGHT margin (3.47 and 3.64
mm). Check 10 knew the margin, the indents and the centre. A `\VUauFer`
line whose right edge stands at its recess is now accepted.

`_fold()` and `_core_x0()` share `_prepared()`, which keeps the last two
leaves prepared: check 12 now reads each band's image, and
`PG.prepared_img` normalises and deskews the whole page at each call.

### After

Run here on the cache, with five pages:
- check 9 silent;
- check 10 at folio 136, plus folio 79;
- check 11 on **5 pages**, folios 22, 131, 147, 176 and 183, the worst
  3.77 mm;
- check 12 at folios 29, 161 and 171.

Folios 79, 29, 161 and 171 are the four pages the missing images accuse;
on the Mac they were « not judged ». Check 10's full output against
`main`'s: the seven lines gone, nothing new failing.

CLAUDE.md now writes check 11 at 5 pages, all under 3.8 mm. `verify` reads
that line and check 10's folio from CLAUDE.md, rather than keeping its own
7 and 136.

**To confirm on the Mac, with the whole scan.** `_core_x0()` reads the
page's image, and here only five leaves had one. `make -f build.mk verify`
there is the with-scan branch's first run on real ground.
[Confirmed the same evening: checks 8 to 12 ran on this branch, on the
Mac, with the whole scan. See « Confirmed on the Mac » below. `make
verify` itself did not run there: its with-scan branch read that output
here.]

**Not done, and why.**
- **The other four pages over `align_notes`' 4 px threshold** (folios 199,
  203, 214, 217: 0.41-0.99 mm) are left as they are. Check 11 does not see
  them, and a run of `--write` belongs with the scan.
- **The five pages check 11 still names** are as they were.
- **`scan/cache` is not committed:** `scan/` is ignored, and the choice is
  the commissioner's.

**`verify`, both ways.** On this branch, in this container:
- the produced files are identical;
- the figures and witnesses hold;
- veraPDF 1a: PASS;
- checks 1 to 7 are as on `main`;
- 8 raises, and 9 to 12, run on the cache alone, are NOT CHECKED.

Its with-scan branch then ran for real on canned output, through a stand-in
for `CHECKS_PYTHON` and a placeholder `scan/pages/f0001.jpg`, removed
after:
- on the Mac's output as it came, three failures, checks 10, 11 and 12;
- on the same output less the lines fixed here, nothing differs: check 10
  at folio 136 alone, check 11 on 5 pages, all under 3.8 mm (worst
  3.77 mm).

Witnesses 331 -> 338, seven added: folio 130's ordinate, the four
detectors, the leaf without a folio, `verify` reading CLAUDE.md. The PDF
differs on page 132 alone; `gramatiko.md`, `temi/`, `afixi/` and the page
do not move.

### Confirmed on the Mac

The commissioner ran `tools/checks.py 8 9 10 11 12` on this branch, at
08bf2c9, with the whole scan:
- check 8: 236 juxtapositions;
- check 9: silent;
- check 10: folio 136 alone;
- check 11 on the **5 pages**, folios 22, 131, 147, 176 and 183, the worst
  3.77 mm at folio 147. Folio 195 is now the note of the slip, so 151
  pages are measured where there were 152;
- check 12: silent, 123 pages judged. Folios 29, 139, 159, 161 and 171
  are « not judged », for a stray trace in the margin, as in the first
  run.

Compared line for line with the first run, the failures are the first run's
17 less exactly those fixed here. The notes go 1243 -> 1246:
- check 10, two fewer. Folios f8, f9 and f15 now have their endings
  verified, and folio f9's line 28 newly asks to be looked at. Folio
  f238's count reads 26 composed lines where it read 25: its first band
  is no longer dropped as a folio it does not have.
- check 11, one more: folio 195.
- check 9, four more, all on folio 130 (below).

Checks 1 to 7 ran here on the branch. Joined to the Mac's 8 to 12, they
went through `verify`'s with-scan branch, as above. Nothing differs from
what CLAUDE.md writes down.

**Check 9 pairs some pages one line off.** Folio 130's notes under check
9 went from 10 to 14, one pair at +722 % and the next at -86 %. Check 9
matches the lines by POSITION (`pair_up.matched`); check 11 matches them by
rank. Folio 130 by rank, the folio aside: every composed line falls 71-89
px below its facsimile line, so the pairing is right. Check 9 pairs
facsimile line k with composed line k+1 on 28 of its 36 pairs. It set
« sam-centra … (Progreso, » against « III, 2.) », and so gives +722 %
and -86 %.

It did the same before the notes were moved: the 10 notes it gave there
were the same noise.

Over the book, take the 147 pages where pairing by rank is clean: equal
counts, and every line within 20 px of the median offset, the folio
aside. Check 9 pairs 137 of them the same way and 10 otherwise:

| folio | pairs off rank |
|------:|---------------:|
| 37    | 2 of 33        |
| 119   | 19 of 42       |
| 130   | 28 of 36       |
| 132   | 11 of 30       |
| 188   | 28 of 36       |
| 205   | 18 of 30       |
| 219   | 25 of 33       |
| 226   | 12 of 33       |
| 227   | 5 of 35        |
| 228   | 10 of 33       |

It also names each line by its rank among the PAIRS: `txt[k]` for the
quoted text, `lg[k]` for the size group. So on a page with an unmatched
line, the text quoted and the group it is judged in can be another
line's.

Check 9 only notes, and it is held to no figure; nothing above moves.
Not corrected on this branch. [Corrected on the next: see « Check 9 pairs
its lines as they stand ».]

## Check 9 pairs its lines as they stand, 6 December 2026

Check 9 compares the ink of each line, facsimile against composed page.
On 10 of the 147 pages whose lines pair cleanly by rank, it set each line
against a neighbour (see « Confirmed on the Mac »). It had three faults,
one in `tools/pair_up.py` and two in check 9 itself.

Check 9 runs on `scan/cache` and needs no page image. Run here on `main`,
it gave the Mac's check 9 line for line, so all of this was measured and
judged in this container.

### The fit started one pitch off

`pair_up` fits y_composed = a · y_facsimile + b, then pairs the lines by
dynamic programming within 16 px of the fit. The fit started from the
first and last bands, and the first band is the folio, which stands
apart from the body: at folio 130, 136 px from its facsimile band against
71-89 px for every line under it. So the start scale was 0.971, a whole
pitch over 1700 px. The iteration, which pairs each line with its nearest
neighbour, kept the pitch it started in.

`MAX_GAP`'s comment said that at 16 px « such a slip is forbidden ». It is
forbidden line by line under a given fit, and a fit one pitch off moves
every line together. Corrected where written.

Tried, on the 147 pages, counting those paired as by rank (137 before):

| starts | matching weighs | paired as by rank |
|---|---|---:|
| one pitch apart, -3 to +3, around the old start | heights | 138 |
| the same, at a scale of 1 only | heights | 117 |
| the same, at both scales | heights | 145; folio 219 still off, folio 187 (right before) gone wrong |
| the median offset of line j to line j+k, k from -4 to 4, both scales | heights | 146; folio 29 gone wrong |
| the old start | heights and widths | 138 |
| the median offsets, both scales | heights and widths (weight 20 or 40) | **147** |

Folio 29 shows why heights are not enough. Its 48 lines are so evenly
spaced that pairing them TWO lines off, with the scale moved 1.7 %, costs
222.9 against 255.4 for the true pairing. The four lines that leaves
alone (88) are paid back by smaller residuals on a page that is not quite
affine (-7 to +9 px by rank). Every paragraph ends on a short line on both
pages, and the widths tell those lines apart.

So both changes were kept:
- **eighteen starts** (`START_SHIFTS`), the cheapest matching kept;
- **a pair also pays its difference of width** (`WIDTH_COST`, 40), each
  width a fraction of its page's widest line.

The weight is set from the 5721 pairs of the 147 pages, the folio aside.
Their widths differ by 0.5 % of the measure at the median, 1.8 % at the
90th percentile and 6.3 % at the 99th. 27 differ by more than 30 %,
where the detection took in a mark or a speck. At 40:
- a right pair pays 0.2 to 2.5 px;
- a short line against a full one pays 12 to 24;
- the rare right pair at 80 % still pairs: 32, against 44 for leaving both
  lines alone.

80 also gives 147, but refuses those pairs.

Over the whole book, the pairs whose widths differ by more than 10 % fall
from 271 to 133. Counting only pairs of two full lines, they fall from 118
to 70, and the pages with three or more from 13 to 6.

### Each pair was named after the line under it

Pair k took the text and the type size of the transcription's line k. The
composed page's first band is its folio, which the transcription does not
count as a line. So on every page with a folio, each pair was quoted and
grouped as the line under it, and further off past each line left
unmatched.

Now a pair is named after its composed band. The bands are set against
the transcription's lines as check 10 sets them:
- the folio band dropped, by `_folio_band()`, check 10's test, now shared
  (check 10's output is identical, line for line);
- the lines placed absolutely put where they stand (`_page_order`);
- and only where the counts then agree.

Where they do not, the page is said not compared rather than compared
under another line's size. That is 12 pages: the eleven where check 10
does not verify endings (f3, f4, 31, 147, 157, 195, 220, f229, 232, f237,
f238), and leaf f7, with 2 composed lines for 9 transcribed, which check 10
skips at under six bands. Check 9 had given 74 notes on them.

### A short line was judged by the facsimile alone

Check 9 leaves short lines out, their ratio being noise. It measured
length on the facsimile, whose band can run the whole measure where the
line does not:
- at folio 130, « III, 2.) » stands in a band 1083 px wide, something
  faint beside it;
- at folio 49, the scan's band where « tita. » stands is a full line's
  (1082 px, 6742 of ink). The line under it was lost by the detection, 44
  lines surveyed for 45. The photographed spread reads « konstruk- /
  tita. » and then « « Por savar », as transcribed and composed; check 9
  found +1822 %.

A line now counts as long enough when it is so on both pages. That
removes 19 notes, each on a line short on the composed page, and adds
none.

### After

| check 9 | before | after |
|---|---:|---:|
| notes | 911 | 619 |
| weight, running text | 501 | 238 |
| weight, notes | 265 | 240 |
| weight, apparatus lines | 4 | 0 |
| lines left unmatched | 138 | 128 |
| matching too uncertain | 2 | 0 |
| which band is which line not known | -- | 12 |
| ratios over +100 % | 68 | 3 |

No change of weight explains a ratio over +100 %: 68 of them were pairing
faults. The three left are:
- two headings of folio 230's contents, +161 % and +209 %, rightly paired;
- leaf f15's line 30, +136 %, where the scan has merged two lines into one
  band 65 px tall.

Folio 130 keeps no weight note and folio 51 one; they had 13 and 10.

**What remains, and why:**
- **Folio 16.** By the ruling « satûr- / dio (3). », the volume has one
  line more than 1925 and its notes stand one leading lower. No single
  fit pairs both the body and the notes, and its notes are still paired
  one line off. The widths show that composed line k+1 is facsimile line
  k there (644/650, 597/582). A matching that let the offset jump once, at
  the notes' rule, would pair it; not attempted.
- **Leaf f15.** The merged band above.
- **Folio 49.** Its widths disagree on 7 pairs. Where looked at on the
  photograph, the pairs are right and the bands are wrong: a speck beside
  the last line, « konvinkita » (segun *Progreso*, III, 396.) », makes its
  band full width. A guard that refused a page on its width disagreements
  would refuse this right one, so none was added.

`verify` on the branch:
- the produced files are identical;
- veraPDF 1a: PASS;
- checks 1 to 7 are as on `main`;
- 8 raises, and 9 to 12 run on the cache alone, NOT CHECKED: 0, 2, 5 and
  3 failures, as on `main`.

Check 9 raises no failure, only notes, so the Mac's figures for checks 10
to 12 do not move. Checks 9 and 10 together take 33.4 s, against 31.7 s.

Witnesses 338 -> 343: five added, for the starts, the width cost, the
widths given, the naming by band and the length on both pages. Check 10's
« no folio removed from a leaf without one » is repointed into
`_folio_band()`.

## The scan's cache in the repository, 6 December 2026

`scan/` was ignored whole, the page images (167 MB) and « the caches drawn
from them », both said to be rebuilt from the two source PDFs. The pages
stay out. Their analysis is committed: `scan/cache/`, 236 files, one per
leaf from 3 to 238, 956 KB in all. Each holds the leaf's skew, its text
column and its lines (y0, y1, x0, x1, ink), 8920 lines in all, and nothing
else: no image, no path.

**Why.** Check 9 was corrected and verified entirely in a container, on
the Mac's cache, which the commissioner had sent as a zip
(« Check 9 pairs its lines as they stand »). Checks 9 to 12 run on it
where the pages are not. Check 8 still raises, and checks 10 and 12 cannot
look for a fold or a speck on the page's image, so they accuse folios 29,
79, 161 and 171. So `verify` says NOT CHECKED of 9 to 12, as before.

**What it costs.** `tools/cache.py` reads a leaf's file if it is there and
never measures that leaf again. That was already true on the Mac, but a
committed cache travels: when the detection in `tools/page.py` changes,
the cache must be deleted, the checks run where the pages are, and what
they write committed. `.gitignore`, README.md and CLAUDE.md say so where
the scan is described, each earlier assertion bracketed where written.

`.gitignore` now reads `scan/*` and `!scan/cache/`, so the pages and
anything else under `scan/` stay out. Two witnesses guard it, 343 -> 345:
the unignoring line, and folio 130's leaf as measured on the scan.

---

## Check 11's five pages, 6 December 2026

On the Mac's run, check 11 failed on five pages, all under 3.8 mm: folios
22, 131, 147, 176 and 183, the worst 3.77 mm. Four of them were the
volume's, and one was the detector's. Now it fails on none. Its worst
drift is 14 px (1.19 mm), at folio 63, over 150 pages.

Everything was measured from `scan/cache`, the composed page at 300 dpi
and the photographed spreads. This container has the scan's pages for
leaves 8, 39, 52, 134 and 199 only, and none of the five. So
`tools/baselines.py` and `tools/carding.py` could not run on them;
`tools/note_white.py`, below, makes the Mac's run the confirmation.

### Folio 176: « FINO. » 83 px low

The page holds the end of the second part's last paragraph, three
lines, then its note, then « FINO. » alone at mid-page. Paired by rank,
the note was at -12 px and « FINO. » at +83 px (7.03 mm).

`\VUcentreA` places its line at `#1 - \VUmargeSup` below WHERE IT
STANDS. Every other use of it stands at the head of its page, where
that is the top of the text block; so do `\VUnotes`, `\VUsignature` and
`\VUplancheA`, whose comments say so. This one stands under the text,
in the reading order. It therefore counted from one leading under the
baseline of « homi » (1)… ». The vbox began at 442 px, and 89.24 mm,
which is « FINO. »'s top in the scan's frame (1054 px), set the
capitals at 1209.

The scan sets them 837 px under the top of « dicar ». The composed
page's « dicar » is at 287, so the target is 1126 px; the body's offset
gives the same, 72 px + 1054. Set: **82.21 mm**, the value that gives
1126 from where the macro stands. Measured after: +0 px.

Tried in thought and abandoned:
- **moving the line to the head of the page.** « FINO. » would then come
  before « dicar » in the reading page, the Markdown and the tags.
- **`\vskip-\pagetotal` inside `\VUcentreA`.** It would change the
  meaning of every apparatus page's ordinate, since there `\pagetotal`
  already holds `\topskip`. The value is set on this page alone, and
  its leaf comment says it is not an ordinate from the edge of the
  paper.

The note, 12 px high under its rule, is within the tolerance and left
as it is.

### Folio 183: the rule under its paragraph

The lines above the title were right. The title was at +36 px, the
subtitle at +19 and the text under them at +12.

Measured on the baselines:
- **on the photographed spread** (spread 94, at a scale of 2.0 to the
  scan's: 283 px of the scan from « 16 reguli » to « Ta punto », top to
  top), from the baseline of « 16 reguli »: the centred rule at
  22.7 px, the title's baseline at 70.0, the subtitle's at 94.0 and the
  body's at 141.5;
- **on the composed page:** 96.0, 177.0, 211.0 and 295.0 px.

1925 draws the rule a line and a tenth under the paragraph and then
leaves a wide white before the title. We drew it two lines and a third
under it. The rule therefore stood 50 px (4.22 mm) too far down, and
the three whites under it were 15, 13 and 10 px short.

Set:

| white | before | after |
|---|---|---|
| paragraph to rule | 4.61 mm | 0.39 mm |
| rule to title | 3.20 mm | 4.50 mm |
| title to subtitle | 0.87 mm | 2.00 mm |
| subtitle to text | 3.60 mm | 4.41 mm |

After: title +1 px, subtitle -3, text 0.

The subtitle's size, 5.67 pt, looked too small on the enlarged
photograph. Measured, it is not: its x-height is 0.58 of the body's.

### Folio 131: a page of its own leading

The lines climbed from +20 px at the head of the page to -30 at its
foot. That is not the whites but the pitch.

Measured over the 26 body lines whose top is an ascender's, by least
squares (one offset above the title, one below), the pitch is
**43.20 px**, residual 1.7 px. On the spread (spread 68), baseline to
baseline, it is 21.56 and 21.60 px at a scale of 2.00, that is 43.16 and
43.24. Against 41.47 everywhere else, that gives
`\VUinterlignePage{10.41pt}`, 43.20 x 72.27/300. Leaf 34 has 10.38.

The body then fell within 2 px, but the notes, which `\VUnotes` places
at an ordinate, stood 22 px high against it. `align_notes --write` took
them from 143.55 to 145.42 mm (-22.1 px to -0.1). After: every line
within ±2 px, except those whose top is an x-height (-6 to -10, as on
every page).

### Folio 22: no white between two notes

The block of notes opens on the end of folio 21's note, then this
page's note (1). The transcription set a `\VUblancAlinea` between them
(since 11 August), and the composed page put 41 px between those two
note lines where its notes are 33 apart. The scan's notes are 33 px
apart there, as everywhere in the block: 1567 to 1861, 32.7 px a line.
That is what the journal found at leaf 34: « le fac-similé ne laisse
aucun blanc entre deux notes ». Taken out. After: note (1)'s three
lines at +1, +9 (a top that is an ascender's) and +4.

**The same white stands in three other blocks of notes, not changed:**
- **folio 13**, before « Yen la motivi », inside note (1). The scan's
  tops leave no white there, but the composed page's band tops do not
  bear the same reading.
- **folio 21**, before « Se o sola suficas », inside note (1). The scan
  lost a line there, but its two lines across the gap are 74 px apart,
  2 x 32.7 + 8.6: 1925 has the white. Kept.
- **folio 23**, before note (2). The scan's two lines across it are
  67 px apart, against 74 on the composed page. 1925 has no white
  there. The page is not measured by check 11, since its scan lost a
  line, and its notes as a whole stand some 14 px low.

These are left for the baselines on the scan's pages, by
`tools/note_white.py`. [Measured so on the Mac the same day: folio 13
has no white there, 33.7 px where the pitch is 31.0 to 34.1 around it,
and folio 23 none, 32.7 px; both taken out. Folio 21 has its white, and
a second one, before « Fine, ka li povus », 40.2 px; set. See « The
notes' leading, on the baselines ».]

### Folio 147: a weld, and the page right

Paired by rank, lines 21 to 30 were 44 px low: one pitch, 41, plus 3.

The composed page is right. The descenders of « *bar* : *papero,
plumo,* e. c. » touch the ascenders of « Ta sufixo darfas » under them,
and the detection makes one band of the two (1075-1148 px, 73 px
high). `_split_bands` finds the split but refuses it, the short line's
ink being under 40 % of the median. The scan's detection loses a line
near the foot of the page. That makes 40 for 40.

`_slipped`, written for folio 195, did not see it: it asks two
consecutive pairs to disagree in width, and « Ta sufixo » against
« plikendo » are both full lines.

Check 11 now counts the composed page's bands, the folio aside, against
the transcription's lines, as check 9 does. Over the 151 pages it
measured, folio 147 alone disagrees, 39 for 40. It is now said not
measurable rather than accused.

Tried in thought and abandoned: pairing check 11's lines with
`pair_up`, as check 9 now does. `pair_up` fits a scale, which absorbs a
uniform drift like folio 131's. Its 16 px gap leaves unpaired the lines
that stand far from their place, like « FINO. ». Both are what check
11 exists to see.

### align_notes' four pages

From the cache, before anything else on this branch, `align_notes
--write` set four blocks of notes. A second pass gives every one within
0.2 px.

| folio | gap | before | after |
|---|---|---|---|
| 199 | -10.0 px | 140.72 mm | 141.57 mm |
| 203 | -11.7 px | 123.02 mm | 124.01 mm |
| 214 | +6.7 px | 100.67 mm | 100.11 mm |
| 217 | +4.8 px | 108.12 mm | 107.71 mm |

### After

- **Check 11:** 0 failures, worst drift 14 px (1.19 mm, folio 63) over
  150 pages; folio 147 is said not measurable.
- **Check 9:** five pages that left lines unmatched now pair whole:
  folios 131 (3 lines), 176, 183, 214 and 217 (1 each). Its weight notes
  do not change.
- **Checks 10 and 12:** unchanged.
- **The produced files:** identical; only the PDF moves. The
  overfull-box inventory, `tools/hbox.txt`, moves only in its line
  numbers.
- **`verify`:** veraPDF 1a PASS; checks 1 to 7 as on `main`; 8 raises;
  9 to 12 on the cache alone, NOT CHECKED, with 0, 2, 0 and 3 failures.
  Run on a canned with-scan output, it says check 11 passes, and fails
  when one FAILED line is put back.

`CLAUDE.md`'s line for check 11 now reads « passes », and `verify`
reads either form.

Witnesses 343 -> 349: six added, for the guard, the four pages and
`verify`'s « passes ». The witness of `verify`'s check 11 regex is
repointed, the regex being split over two lines.

### `tools/note_white.py`: the white under the rule, for the Mac

At folio 130, the journal found 1925's note rule 66 px above the first
note's baseline, 70 at folio 35 and 63 at folio 48, where `\VUnotes` sets
52 on every page. Three pages are not enough to set a constant of the
volume.

`tools/note_white.py` measures that white on every leaf the scan has,
on the scan and on the composed page, both on the baselines. It takes
the rule at the centre of its dark rows, not its first row, which moves
with the threshold on a pale stroke.

Tried here on the four leaves with notes whose pages this container has:

| leaf | folio | scan | composed |
|---|---|---|---|
| 39 | 35 | 71.1 px | 53.0 px |
| 52 | 48 | 63.0 px | 53.0 px |
| 134 | 130 | 66.9 px | 53.0 px |
| 199 | 195 | rule not found | 53.0 px |

`tools/rule.py` does not find leaf 199's rule.

With `--confirm`, it measures on the scan's pages what this branch set
from the cache and the photographs: folio 131's pitch, folio 183's four
whites, folio 176's « FINO. », and the note blocks of folios 13, 21, 22
and 23. The composed side of folio 183 already reads, from the baseline
of « 16 reguli »:
- the rule at 45.4 px;
- the title's baseline at 142.2;
- the subtitle's at 188.9;
- the text's at 282.9.

The spread gave 45.4, 140.0, 188.0 and 283.0.

## Check 11 on the pages whose counts differ, 7 December 2026

**CHECK 11 HAD NEVER LOOKED AT 71 PAGES OF THE 220 IT CAN MEASURE.** It
paired the composed lines with the scan's by rank, and gave up wherever
the two pages count different lines: a short line the scan's detector
loses, two lines it welds, a title, an ornament. Those pages were
reported as notes, « N composed lines for M surveyed », and never
counted. `tools/align_notes.py` gave up on the same pages, 79 of 230, so
their notes stood where the survey of the rule had put them.

### The pairing

`_pair_lines()` in `tools/checks.py` pairs on the STEPS between
consecutive lines, not on their positions:
- a dynamic programme matches each step of the scan with a step of the
  composed page, at a cost of `|Δscan − Δcomposed|`;
- a line left alone on either side costs 20 px;
- the lines' left and right edges, against the page's full lines, add a
  cost where they disagree;
- holes of equal length on both sides are then filled by rank, if their
  edges agree.

It refuses (« too few lines pair ») rather than accuses when fewer than
six lines pair, or fewer than 85 % of the longer page. `align_notes.py`
uses the same pairing, and knows which composed band is a note from the
transcription when the composed page has as many bands as it has lines.

**Tried and abandoned:**
- a programme on absolute offsets: it left unpaired exactly the lines
  that had drifted, which are the ones check 11 is for;
- the step programme alone: on 38 of the pages already paired by rank it
  left the last lines alone. The fill by rank put them back.

`_ADDED_LINES` names the one line the volume adds by ruling, folio 16's
« dio (3). » (« Satûr- / dio »): every line under it stands a leading
lower than 1925's, which is the decision and not a drift.

### What the 71 pages showed

**24 failures.** Each was looked at on the photographed spread's
baselines, or the scan's tops where the spread could not be read. None
was let through by widening the tolerance.

- **Whites the transcription said were not there,** now set by
  `\VUblanc`, each comment bracketed where it said « no white in the
  facsimile »:
  - folio 18: 6.17 pt before § 6, a step of 67 px against 41.4;
  - folio 20: 5.51 pt before § 8, 64 px against 41.3;
  - folio 23: 5.59 and 5.35 pt before §§ 15 and 16, 65 and 64 px;
  - folio 143: `\VUblancAlinea` before five paragraphs, 0.89 pt before
    « Ne konfundez »;
  - folio 181: 2.55 and 3.76 pt;
  - folio 194: 2.41 pt twice.
- **Whites that are not there,** removed:
  - folio 33: the « +24,2 px » before note (1) was a weld of the detection
    read as a white;
  - leaf 15: two `\VUblancAlinea` inside its note, where the scan's tops
    give 327 px for 10 pitches, 32.7.
- **Three leadings of their own:**
  - **Folio 122** is carded. Its 16 body lines fit one pitch of 43.07 px
    (10.37 pt), every line within 2.6 px, by `\VUinterlignePage`. The
    whites around PREFIXI., set in August, were re-measured on the
    baselines: 6.93 and 4.49 mm become 6.46 and 4.80. Its witness is
    repointed.
  - **Folio 65's notes** run at 34.70 px (Theil-Sen on the scan's tops,
    32 pitches), not 33.25. A new macro, `\VUinterligneNotePage{8.35pt}`,
    sets the note leading for one page. The first build read « 8.35pt »
    as a line of text, and folio 65 dropped out of `align_notes.py` (44
    lines transcribed for 43 composed). The macro is now registered as
    layout in `checks.py` and `html.py`.
  - **The exponents:** folio 95's three lines with a raised digit stood
    48, 49 and 49 px under the line above, against 41-42. Their box is
    taller than the leading allows, and TeX falls back on `\lineskip`.
    `\VUinterligneFixe` on folios 94, 95 and 100 keeps the leading.
    Tried first and abandoned: a global `\smash` on `\textsuperscript`,
    which took the page numbers off the Tabelo's lines that carry
    « 1\textsuperscript{e} ».
- **34 note blocks moved,** by `align_notes.py --write`, 0.1 to 4.9 mm:

  | folios | |
  |---|---|
  | part 1 | 18, 20, 23, 33, 42, 44, 49, 57, 65, 76, 81, 86, 87, 89, 93, 95, 100, 102 |
  | part 2 | 122, 128, 135, 141, 143, 152, 160, 169, 173, 175, 184, 186, 190, 194, 196, 204 |

  Folio 86's rule now stands 2.7 mm low: 1925 leaves 81 px from rule to
  note where `\VUsautFilet` gives 50. That waits for the volume-wide
  white under the rule, from `tools/note_white.py` on the Mac.
- **Folio 16** is left as it is: its ordinate is a `\VUcorrige`, by
  ruling, and `align_notes.py` lists it without writing it.

**Two faults of the detection, which the exponents brought out.** At
1925's leading, the raised digits of folios 94 and 95 rise into the white
under the line above. No row of pixels stays empty between the two
lines, and the composed page's detection makes one band of several lines:
- folio 94: two lines in 85 px, and the four rows of millions in 160 px;
- folio 95: two lines, and three lines.

The print is no different: 1925 sets them as close.

- **`cache.compose` filtered too much.** It dropped bands under 3 % of
  the richest band's ink BEFORE `_split_bands` cut the welds. On folio
  95 the richest was three welded lines (24,462 px of ink against about
  8,000 for one line). The folio (516) and « 710.) » (682) went with the
  specks: 38 lines for 39, and the page left checks 9 and 10. The
  reference is now the richest band of one line's height.
  - Checks 9 to 12 run before and after: folio 95 is read again line for
    line, and folio 51 loses an unmatched line.
  - Otherwise only notes move, on pages refused either way: leaves 3, 4
    and 7, where the portrait now breaks into 55 bands, and 237.
  - Check 8 reads the rendered page, not the bands.
- **Check 10 read folio 94 one line out.** `_split_bands` cuts a band into
  as many pieces as it holds MEDIAN heights, and the median is the notes'
  31 px: five pieces where there are four, one too poor in ink, and the
  band is kept whole. Check 10 then accused « plu internaciona. » of
  standing 544 px in, where the line was the table's heading.
  - `_unweld()` counts a band taller than 1.55 median heights for one
    line more per leading beyond the first. Where that gives the
    transcription's count, the welded lines are set aside and said, and
    the lines after them are read at their rank.
  - Folios 31, 147 and 195, which check 10 did not read for their
    endings, are read now: notes, no failure.
  - Check 10 on the cache is back to folios 79 and 136.

**A bug found on the diff.** `align_notes.py`'s search for a page's
`\VUnotes` ran on, by « .*? », to the next page whose ordinate is a bare
figure. It rewrote folio 17's notes with folio 16's gap. It was undone,
and the search now stops at `\end{VUpage}`.

### After

- **Check 11:** 0 failures over 220 pages, 70 of them paired with lines
  left alone (folio 95, whole again, by rank). The worst drift is still folio 63's, 14 px (1.19 mm).
  Sixteen pages are refused rather than measured: leaves 3 to 7, 13,
  14, 119, 120, 181, 182, 229, 237 and 238, and folios 230 and 232.
- **`verify`:**
  - the produced files are identical but for `index.html`, where five
    paragraphs of folio 143 open on `\VUblancAlinea` and take its space,
    as everywhere else;
  - `gramatiko.md`, `temi/` and `afixi/` do not move;
  - veraPDF 1a PASS;
  - checks 1 to 7 as on `main`; 8 raises without the scan's pages;
  - 9 to 12 on the cache alone, NOT CHECKED, with 0, 2, 0 and 3 failures.
- **`tools/hbox.txt`** moves only in its line numbers.

Witnesses 349 -> 372:
- 23 added: the pairing, the added line, `align_notes.py`'s two changes,
  the two macros and their registration, the pages set, `_unweld()` and
  the filter's reference;
- three repointed:
  - folio 122's white;
  - the weld of check 11, which now gives its reason to the pairing
    instead of a warning;
  - check 10's call to `_page_order`, now on `lg_text`.

## The notes' leading, on the baselines, 7 December 2026

The commissioner ran on the Mac, on commit 9ef9530, checks 8 to 12 over
the whole scan, `tools/note_white.py`, and `tools/note_white.py
--confirm`. `make` stopped at `pltotf`, which the Mac lacks; the checks
ran on the committed PDF, which is that commit's.

### Checks 8 to 12 on the scan

Exactly what CLAUDE.md writes down:
- check 8 OK;
- check 9: no failure;
- check 10: folio 136 alone;
- check 11 OK: 14 px (1.19 mm), folio 63, over 220 pages, 70 of them
  paired with lines left alone;
- check 12 OK, 123 pages.

« 1 failure(s), 858 note(s) ». The widening of check 11 and the 24 pages
set on its findings hold on the scan's own pages.

### THE NOTES' LEADING WAS 8.01 PT, AND 1925'S IS 7.88

`\VUinterligneNote` came from the calibration of August, « 33,25 px =
2,82 mm », on the band detection that gave the body its 41 px. The
body's was measured again on the baselines (41.45 px, 9.99 pt); the
notes' never was. Yet this journal had it, in the carding of part 1:
« le pas des notes de la même page vaut 32,83 px, exactement comme aux
feuillets 30, 32, 35, 36, 37 ». Three measurements now agree:

- **On 49 photographed spreads**, by regression over every run of
  regular steps, the ratio of the notes' pitch to the body's on the same
  page, which no scale of the photograph touches: median 0.789, 41 pages
  between 0.776 and 0.796. Then 0.789 x 9.99 = 7.88 pt.
- **On the scan's cache**, over the 150 pages whose counts agree, the
  composed note lines ran down from 1925's by +0.55 px a line (median),
  the body by +0.04. Then 33.25 - 0.55 = 32.70 px = 7.88 pt.
- **The Mac's baselines** on folios 13, 21, 22 and 23: 32.67 to 32.8 px.

A note block of twenty lines ended 11 px low; `align_notes` centred each
block on its mean, so its first lines stood high and its last low. Set
`\VUinterligneNote{7.88pt}`. Afterwards the note lines drift +0.015 px a
line (median), and the scan's note pitch, taken page by page by
Theil-Sen, is 32.70 px (median of 150 pages).

### Eight blocks of notes carded to their own pitch

With the leading right, check 11 failed on seven pages: 63, 64, 119,
135, 138, 175 and 187. At 8.01 pt the widest blocks had been the nearest
right. Theil-Sen on the scan's tops, page by page, finds:
- the volume's 32.70 px on most pages;
- 33.75 to 35.00 px on eight, a straight drift through the block:

| folio | lines | px    | pt   |
|-------|-------|-------|------|
| 63    | 16    | 34.77 | 8.38 |
| 64    | 20    | 34.00 | 8.19 |
| 90    | 24    | 33.77 | 8.14 |
| 135   | 14    | 34.78 | 8.38 |
| 138   | 29    | 33.75 | 8.13 |
| 158   | 11    | 35.00 | 8.43 |
| 170   | 14    | 34.45 | 8.30 |
| 175   | 13    | 34.45 | 8.30 |

- Where the photographs can be read, they agree: folio 64, 34.04 px;
  folio 170, 34.37.
- Folio 65, between 63 and 64, already had its own: 8.35 pt.
- Each is set by `\VUinterligneNotePage`.
- Folio 90 did not fail; its notes drifted -0.75 px a line, 23 px end
  to end.

The other two were not a pitch:
- **Folio 187.** The notes step 32.6 to 33.0 px on the spread, then
  56.7 before the sub-note « (*) En Espo »: 23.9 px of white, a step of
  -21 px in the scan's tops. `\VUblanc{5.76pt}` there.
- **Folio 119.** Its body steps 43.39 px on the scan's tops by Theil-Sen
  (43.37 on their bottoms), 43.55 on the spread's baselines: a page of
  its own leading, like 131. `\VUinterlignePage{10.45pt}`. Its notes
  alternate +40 and +47 px line by line, one +41 in the middle of the
  +47s: the tops' noise, not a white. Left.

### THE WHITE UNDER THE RULE IS THE PAGE'S OWN

`note_white.py` measured 176 pages, from the rule's centre to the first
note's baseline:
- median 58.2 px;
- 44.8 to 81.5;
- in clusters at 46-48 px (18 pages), 50-52 (21) and 62-64 (28).

`\VUsautFilet` lays 52.5 on every page. No single value fits:
- 52.5 comes within 4 px of 54 pages;
- the best single value, 49.7 px, of 63;
- the median, of 38.

The compositor justified the page there, as the pages' own leadings and
whites show elsewhere. The photographed spreads give the same whites
within 2 to 4 px:

| folio | spread (px) | scan (px) |
|-------|-------------|-----------|
| 13    | 49.6        | 51.1      |
| 17    | 50.6        | 48.4      |
| 24    | 48.2        | 46.7      |
| 26    | 50.0        | 46.1      |
| 35    | 69.8        | 69.2      |
| 196   | 74.6        | 75.2      |
| 197   | 72.8        | 76.3      |

My quick detector on the spreads missed the rule on folios 21, 28 and
209, and took welded bands for the first note on 30 and 48: not used.

Set page by page:
- **`\VUsautFiletPage{…}`** (preamble), on the 122 pages more than 4 px
  from the composed white, which is `align_notes`' threshold. Each
  carries its scan figure in a comment.
- **On the same page**, `\VUnotes`' ordinate goes up by as much. The
  notes stay where `align_notes` put them, and only the rule moves; no
  first note line moved more than 1.5 px.
- **Composed against scan, before:** median 6.4 px, worst 28.9, 122
  pages at 4 px or more.
- **After:** median 0.2 px, worst 3.7, none.
- **Folio 158's pitch** lowered its first note 2.7 px. Seven of the
  eight pitched pages had their white corrected for it; folio 175's rule
  was not measured.
- **The 16 pages whose rule the Mac's tool did not find** keep 1.6 mm.
  So do the pages within 4 px. [Not « did not find »: `note_white.py`
  gives those 16 no scan figure, which is either no rule or no baseline
  under it. Folio 183's rule is not found (`--confirm`); the other 15 are
  not told apart. [Told apart since, on the Mac: `rule.py` finds no rule
  on any of the 16. See « Why the rule is not found », 7 December 2026.]
  Ten of the 16 now carry the photographed spread's white, and folio
  175's is among them. See « The rule's white on the spreads », 7
  December 2026.]
- **Folio 114's end-of-part ornament** was « estimated on » its note
  rule, 275 px under it. The rule rose; the ornament did not move, and
  is not measured here.

### What `--confirm` said, page by page

- **Folio 13:** no white before « Yen la motivi », 33.7 px where the
  pitch runs 31.0 to 34.1. Taken out.
- **Folio 23:** none before note (2), 32.7 px. Taken out.
- **Folio 21:**
  - the white before « Se o sola suficas » is there: the scan's 73.3 px
    is two pitches and 7.9;
  - a second one stands before « Fine, ka li povus »: 40.2 px against
    32.7. `\VUblancAlinea` there.
- **Folio 22:** right.
- **Folio 183:** from « 16 reguli », the scan's baselines stand within
  3 px of ours (+143.3/+191.9/+283.5/+324.9 against
  +142.2/+188.9/+282.9/+324.9). The rule was not found on the scan.
  Left.
- **Folio 176:**
  - from « dicar »'s baseline, the scan puts the note at +195.3 px and
    « FINO. » at +834.6;
  - the spread, at the scan's scale, +195.8 and +835;
  - ours, +182.1 and +838.2.
  The note went down 13.2 px, and « FINO. » up 3.6 (82.21 -> 81.91 mm).
  Now +195.0 and +835.2.
- **Folio 131 KEPT at 10.41 pt.** The scan's carding reads a pitch of
  42.61 px (10.27 pt) and four whites of 3.0 to 3.8 px, before lines 5,
  8, 14 and 23, three of them after a full line. The spread's baselines
  step 43.7, 43.7, 42.9 and 43.2 at those four places, against 42.4 to
  44.5 everywhere else: no white. Both readings fill the same height,
  and they put no line more than 3 px apart, under the 4 px threshold.
  The uniform pitch, which the photograph shows, stays.

### Folio 16

Its rule and notes stand one leading lower than 1925's, by ruling, and
`align_notes` does not touch a `\VUcorrige`. The new leading had raised
the notes' mean by 5.2 px. Its white is set (58.9 px), and both
ordinates moved: 107.97 and 111.48 mm.

### After

- **Check 11:** 0 failures over 220 pages, 70 of them paired with lines
  left alone. The worst drift is 13.5 px (1.14 mm), folio 32.
- **The note lines, page by page** (the worst smoothed residual on each
  page's notes, 168 pages):

| pages              | before | after |
|--------------------|--------|-------|
| over 8 px          | 47     | 6     |
| over 10 px         | 23     | 0     |
| worst residual     | 14 px  | 10 px |

[The table is wrong for two pages. The measure took a page's single note
line in a median of three with the body's last line, and it hid folios 12
and 172, whose note lines stood 20 px off their bodies. Folio 12's rule cut
the descenders of « Angla give ». The Mac's run of the whole scan showed it
that night. With the notes smoothed apart from the body, over the 188
pages whose bands name their lines, after « One or two note lines » below:
the worst is 13.5 px, folio 162; past 10 px are folios 82 (12) and 162.]

- The body lines do not move, but for folio 119's. Their worst is
  folio 16's added line, by ruling.
- **Checks 9, 10 and 12 on the cache:** as before, 0, 2 and 3 failures
  on the same pages.
- **`verify`:**
  - the produced files are identical;
  - `gramatiko.md`, `temi/`, `afixi/` and the page do not move;
  - veraPDF 1a PASS;
  - checks 1 to 7 as expected; 8 raises without the scan's pages;
  - 9 to 12, on the cache alone, NOT CHECKED.
- **Witnesses 372 -> 387.**
  - 15 added: the leading, the macro and its registration in checks.py
    and html.py, the 122 whites by file, the nine pitched pages by file,
    folios 13, 21, 23, 119, 176 and 187.
  - Four repointed, whose ordinates the rule's white moved: folios 16,
    65, 130, and folio 176's « FINO. ».

**To be run on the Mac**, the leading having moved every block of notes:
`python3 tools/checks.py 8 9 10 11 12` and `python3 tools/note_white.py`.

**`main` merged in** once #94 was: the scan's cache is now committed, and
its two witnesses make 389.

## One or two note lines, 7 December 2026

### The Mac's run of the whole scan, on #95

On d1c71e3:
- **Checks 8 to 12:** one failure, folio 136's expected. Check 11 passes,
  14 px (1.14 mm), folio 32. Check 12 passes over 123 pages. All as
  CLAUDE.md writes them.
- **`note_white.py`:** 176 pages measured, composed against scan within
  3.7 px (folio 102). The same 16 pages have no rule found on the scan.
  [No scan figure, rather: see the bracket under « The notes' leading, on
  the baselines ».]
- **One page lost its composed figure: folio 12.**

### FOLIO 12'S RULE CUT ITS LAST LINE

Its white went to the scan's 63.5 px, 11 px over the composed 52.5. The
rule rose with it into the descenders of « Angla give, od en la Franca
gant ». `note_white.py` wants the rule alone on its row, and no longer
found it.

The white was right; the note was not. Two tools let it through:
- **`align_notes`** aligns a note block only from three lines on. Folio
  12 has one. It stood where the rule's first survey put it.
- **Check 11's rolling median of three** takes a page's last line as the
  mean of two. The note line stood 20 px over the page's median and the
  body's last line 20 px under it, so the pair read 0. The page's worst
  read 13 px, and it passed.

On the photographed spread, raw, its body leading 21 px for 41.47:
- **The body matches ours** from the folio to « esar tre klare
  dicernebla de v. », within 7 px:
  - folio to title: 1129 against 1125.5;
  - title to « esar »: 368.3 against 367.5.
- **From « esar » to the note's baseline:**

| source                        | px    |
|-------------------------------|-------|
| spread                        | 195.5 |
| scan, from the line's bottom  | 196   |
| ours                          | 167   |

And a second fault, the white before « g = g sempre guturala » doubled:
- the transcription had `\VUblancAlinea`, a blank line, `\VUblancAlinea`,
  since the first upload;
- 15.5 px, against 7.5 before « f = f »;
- the spread's baselines step 21, 24, 21, 24, 21 raw px from « d = d » to
  « Angla »: the two whites are equal.

One white taken out. The note lowered 29 px, 155.44 -> 157.90 mm.

### The pages with one or two note lines

There are 15. Each is measured two ways:
- **scan:** on the cache, the note's top against the last five body
  lines' tops;
- **spread:** on its raw baselines, scaled by the page's own leading,
  from the last body baseline to the first note baseline.

| folio | lines | scan  | spread        | set           |
|-------|-------|-------|---------------|---------------|
| 12    | 1     | -30.2 | -28.5 / -31.6 | lowered 29.0  |
| 121   | 2     | -7.7  | -8.5          | lowered 8.1   |
| 127   | 1     | -11.0 | -11.5         | lowered 11.3  |
| 165   | 1     | -6.6  | -8.9          | lowered 7.8   |
| 172   | 1     | -24.0 | -27.0         | lowered 25.5  |
| 218   | 1     | +10.2 | +10.3         | raised 10.3   |
| 20    | 1     | +11.2 | +2.1          | left          |
| 129   | 2     | +5.4  | +0.6          | left          |
| 189   | 2     | +7.5  | +2.2          | left          |

The other six (folios 56, 86, 114, 176, 201, 202) are within 4 px on the
scan. Left.

Where scan and spread agree within 4 px, the block moved by their mean.
Where they disagree by more, nothing moved.

**Folio 20 is the scan's top, biased.** The cache's band for the short
bold « ni ne salvos l'infanto. » begins 20 px above its baseline, against
29 on ours. Its few ascenders fall under the cache's threshold, and the
top reads 9 px low. On baselines (the scan's bottoms, the spread) the
page is within 3 px.

**After**, last body baseline to note baseline on our page:

| folio | ours | spread |
|-------|------|--------|
| 12    | 106  | 108.6  |
| 121   | 109  | 109.5  |
| 127   | 113  | 113.5  |
| 165   | 109  | 109.9  |
| 172   | 109  | 111.5  |
| 218   | 70   | 69.7   |

Folio 12's rule is found again, at 1865.5 px, 42.5 px under « Angla »'s
baseline. Every page's rule has 13 px of white or more above it (median
38). Folio 204 has no rule, by design.

Abandoned: extending `align_notes` to these pages on its own measure,
the note against the mean of the body. On folio 12 it gives -21.8, where
the spread gives -28.5 to -31.6. The page's body drifts 29 px from top to
bottom against the scan's tops, and the mean of the body places the note
against the middle of the page. They are set by hand instead, each from
two measurements, with both written in its comment.

### Check 11: the notes apart from the body

The rolling median is now taken within each run of body lines and of
note lines (`_note_flags`, `_runs`), where the composed page's bands
count the transcription's lines (214 pages of 220). A run of one or two
lines is read as it stands.
- On d1c71e3's PDF it accuses folios 12 and 172, 20 px each (1.69 mm),
  and nothing else.
- On this one: 0 failures, the worst 14 px (13.5), folio 32, as before.

On the way: `_page_order` reads its bands as (y0, y1), and `_added_line`
and `align_notes` passed it the band dicts. Those raise KeyError on a
page with an absolute line whose counts agree. There is none yet. They
pass tuples now.

### `note_white.py`

It printed « the journal says 52 on every page » under its composed
median. That has been false since the per-page whites. It now says what
`\VUsautFilet` lays, and that the pages with `\VUsautFiletPage` carry
their own.

### And

- **`verify`:**
  - the produced files are identical; the reading page and the Markdown
    do not move, even with folio 12's white out;
  - veraPDF 1a PASS;
  - checks 1 to 7 as expected;
  - 9 to 12 on the cache, 0, 2, 0 and 3 failures as before, NOT CHECKED.
- **Witnesses 389 -> 401:** the six ordinates, folio 12's white, check
  11's runs and `_note_flags`, the two `_page_order` calls, and
  `note_white.py`'s summary.

**To be run on the Mac**, for the six pages:
`python3 tools/checks.py 11` and `python3 tools/note_white.py`. [Run on
`main`, 5188441, the same night: check 11 0 failures, 14 px, folio 32;
the five pages that have a scan figure within 0.6 px of it, folio 12 at
63.5 against 63.5. See « The rule's white on the spreads ».]

## The rule's white on the spreads, 7 December 2026

### The Mac's run on `main`

On 5188441, the merge of #95, the run that « One or two note lines »
asked for:
- **Check 11:** 0 failures. The worst drift is 14 px (1.14 mm), folio
  32, over 220 pages, 70 of them paired with lines left alone.
- **The transcription:** 236 pages, 9103 lines, one fewer than 9104:
  folio 12's second `\VUblancAlinea`, taken out.
- **`note_white.py`:** 176 pages with a scan figure. Composed against
  scan within 3.7 px (folio 102), as before. The six pages:

| folio | scan | composed | composed - scan |
|-------|------|----------|-----------------|
| 12    | 63.5 | 63.5     | -0.1            |
| 121   | 63.2 | 63.5     | +0.4            |
| 127   | 64.9 | 64.5     | -0.4            |
| 172   | 62.1 | 61.6     | -0.5            |
| 218   | 45.0 | 45.6     | +0.6            |
| 165   | --   | 52.5     | --              |

Folio 12's rule is found on both pages again. Its white is the scan's.

The first try failed on the Mac with « No module named numpy ». The
commands I gave left out `source ~/.venvs/gramatiko/bin/activate`. My
fault, not the tools'.

### The 16 pages with no scan figure

`note_white.py` gives no scan figure for folios 43, 139, 145, 159, 161,
163, 165, 167, 169, 171, 173, 175, 183, 185, 187 and 195. They kept the
1.6 mm `\VUsautFilet` lays.

« No scan figure » is not « no rule »: it is either no rule from
`rule.find_rule`, or no baseline under it from the line analysis. Folio
183's rule is not found (`--confirm`, 6 December). The other 15 are not
told apart here, the scan's pages not being in the container.

### Measured on the photographed spreads

Each spread half, stretched twice to about 300 dpi:
- **the rule:** a run of 100 to 320 px starting at the column's left
  edge, with under 8 % of the column's width inked elsewhere on its row
  (adaptive threshold). Its centre is the mean of its rows.
- **the first note baseline:** the first x-height core under the rule.
  A core is the rows where the ink profile of the left 60 % of the column
  stands over 30 % of its 95th percentile. The baseline is the core's
  last row.

**Calibrated first, on the 173 pages that have a scan figure.** 158 give
one reading between 35 and 95 px. Spread minus scan:

| pages        | n   | median | sd  | worst from the median |
|--------------|-----|--------|-----|-----------------------|
| all          | 158 | -1.0   | 2.2 | 9.2 (folio 80)        |
| left-hand    | 85  | -0.5   | 2.4 | 8.7                   |
| right-hand   | 73  | -1.4   | 1.6 | 5.7                   |

131 of the 158 are within 3 px of the median, and 149 within 5. All 16
pages are right-hand pages, so each reading takes the right-hand
pages' +1.4 px.

**Abandoned on the way:**
- **The longest run on the whole half** (`rulewhite.py`) took welded
  bands for the first note. It gave 127 to 408 px on six of the 16.
- **The bands' baselines** (Otsu over the page) weld two or three note
  lines into one band on 8 of the 16. Calibrated, 11 of 99 pages read
  about one note pitch too far, +23 to +35 px.
- **The first run of more than 3 px of ink under the rule** took the
  second note line when the first was welded to it: folio 163 at 83 px
  for 52.
- The x-height cores read every one of the 16. Each was then looked at,
  the rule and the baseline marked on an enlarged crop.

### The sixteen

As the other 122 pages were set: where the reading stands 4 px or more
from this build's composed white, `\VUsautFiletPage` takes it. `\VUnotes`'
ordinate rises by as much, so the notes stay and only the rule moves.

| folio | spread | +1.4 | composed | delta | set              |
|-------|--------|------|----------|-------|------------------|
| 43    | 52.0   | 53.4 | 52.5     | +0.9  | kept             |
| 139   | 61.0   | 62.4 | 52.5     | +9.9  | 2.44 mm          |
| 145   | 73.0   | 74.4 | 52.0     | +22.4 | 3.50 mm          |
| 159   | 57.5   | 58.9 | 52.5     | +6.4  | 2.14 mm          |
| 161   | 60.5   | 61.9 | 52.5     | +9.4  | 2.40 mm          |
| 163   | 52.0   | 53.4 | 52.4     | +1.0  | kept             |
| 165   | 60.0   | 61.4 | 52.5     | +8.9  | 2.35 mm          |
| 167   | 54.0   | 55.4 | 52.7     | +2.7  | kept             |
| 169   | 60.5   | 61.9 | 52.0     | +9.9  | 2.44 mm          |
| 171   | 69.5   | 70.9 | 52.5     | +18.4 | 3.16 mm          |
| 173   | 53.5   | 54.9 | 52.9     | +2.0  | kept             |
| 175   | 61.0   | 62.4 | 54.5     | +7.9  | 2.27 mm          |
| 183   | 49.5   | 50.9 | 52.5     | -1.6  | kept             |
| 185   | 54.5   | 55.9 | 52.5     | +3.4  | kept             |
| 187   | 62.0   | 63.4 | 52.0     | +11.4 | 2.56 mm          |
| 195   | 60.5   | 61.9 | 52.0     | +9.9  | 2.44 mm          |

Folio 175's composed white is 54.5, its notes' own pitch (8.30 pt)
lowering the first note. The same formula holds there, from the composed
figure.

[The scan has since read 14 of the 16, once `rule.py` found their pale
rules. The spread plus 1.4 stands within 2.5 px of the scan on all 14,
median +0.4. Folio 185 reads 57.7 on the scan, 5.2 px from the composed
white where the spread read 3.4, and has its own white since. Seven of
the ten set here took the scan's figure. See « The pale rule on the
scan », 7 December 2026.]

**After:**
- The ten whites are within 0.6 px of their figures: 62.5, 74.5, 59.0,
  62.5, 61.5, 62.0, 70.5, 62.5, 63.5, 62.0.
- No first note line moves. Folios 139, 145, 159, 161 and 165 read 968,
  796, 1003, 973 and 1920 px before and after.
- `align_notes` reads the eight of them it measures within 0.1 px, as
  before. It leaves folio 165 alone (one note line) and 195 (below).
- **Above the rule**, from the body's last baseline to the rule's centre,
  composed against spread:

| folio | composed | spread |
|-------|----------|--------|
| 139   | 47.9     | 52.0   |
| 145   | 71.3     | 69.0   |
| 159   | 45.0     | 47.5   |
| 161   | 53.2     | 53.5   |
| 169   | 49.9     | 52.5   |
| 171   | 54.3     | 54.5   |
| 175   | 53.5     | 57.0   |
| 187   | 52.5     | 56.0   |

The nearest rule stands 45 px under its body's baseline (folio 159).
Folio 165's last line, « exemple. », is too short for the spread's
profile.

### Folio 195: its notes stood 8 px high

Its rule raised, folio 195 read 43.6 px above the rule against the
spread's 54.5. The rule was right; the notes were not.

Neither tool had measured them. Check 11 and `align_notes` both set the
page aside for the slip of its title (« Checks 8 to 12 against the
scan »). On the scan's cache the counts agree, 18 body lines and 19 note
lines on both sides. Composed top minus scan top:
- the last eight body lines: +94 to +96;
- the nineteen note lines: +87/+88, or +80/+81 on the lines whose scan
  band reaches no ascender;
- the step from the body's last line to the first note: 112 px, against
  the scan's 120.

Lowered 8 px, 106.90 -> 107.58 mm, the white kept. Then:
- the note lines read +95/+96 (+88/+89), like the body's;
- the step is 120 against 120;
- above the rule, 51.6 against the spread's 54.5.

### And

- **The PDF** changes on those ten pages and on no other, rendered at
  50 dpi against `main`'s.
- **`verify`:**
  - the produced files are identical;
  - veraPDF 1a PASS;
  - checks 1 to 7 as expected;
  - 9 to 12 on the cache: 0, 2, 0 and 3 failures, as before, NOT
    CHECKED. Check 11's worst is 14 px, folio 32.
- **Witnesses 401 -> 403:**
  - the ten spread whites, counted;
  - folio 195's ordinate.
  - Folio 165's is repointed: its rule rose, 158.06 -> 157.31 mm.
  - The count of `\VUsautFiletPage` in part 2 goes 51 -> 61.

**To be run on the Mac**, to tell the 16 apart:

    source ~/.venvs/gramatiko/bin/activate
    python3 tools/rule.py 47 143 149 163 165 167 169 171 173 175 177 179 187 189 191 199

Then `python3 tools/note_white.py` and `python3 tools/checks.py 11`. For
each leaf, `rule.py` gives the ordinate or « rule not found ». Where it
finds the rule, the missing baseline is `note_white.py`'s to mend, and
the scan can check the spread's white.

## Why the rule is not found, 7 December 2026

### The Mac's run on `main`, after #96

On 0a8c4e7:
- **`rule.py` on the 16 leaves:** « rule not found » on every one. The
  missing scan figure is the rule, not the baseline under it.
- **`note_white.py`:** the scan's figures do not move (176 pages, median
  58.2). The ten pages set from the spreads read as set: 62.5, 74.5,
  59.0, 62.5, 61.5, 62.0, 70.5, 62.5, 63.5 and 62.0. The composed median
  goes 55.3 -> 58.5, against the scan's 58.2.
- **Check 11:** 0 failures, the worst « 14 px (1.14 mm, folio 32) », the
  13.5 px of CLAUDE.md rounded. That includes folio 195's notes, lowered.

### What « rule not found » did not say

`find_rule` gives no reason. Three things are already ruled out:
- **The code:** it has not changed since it found leaf 199's rule, 212
  px. The comment on `RULE_LENGTH` says so, and folio 195's old 107.74 mm
  came from it. The passage into English renamed and left the AST the
  same.
- **The text column's left edge**, `span[0]` in the cache: it stands
  within 0 to 2 px of the flush-left lines on all 16, as on the 176
  others.
- **The skew:** median 0.43 deg on the 16, 0.32 on the others, ranges
  overlapping.

All 16 are rectos, but so are 81 of the 176 others.

**`python3 tools/rule.py --why`** now prints, for each leaf:
- the rows that could be a rule: a stroke from the margin, and a column
  clean beyond it;
- each of `find_rule`'s tests on them:
  - the continuous run;
  - the ink in the rule's place;
  - the run at a laxer darkness (`norm < 200`);
  - the run over the cluster's rows together, for a rule left tilted;
  - the two remainder tests;
- the verdict.

It repeats the tests and leaves `find_rule` alone. It calls `find_rule`
and says if they disagree.

**Tested on stand-ins, not the scan.** I built 189 stand-in leaves, one
per leaf with notes, from the photographed spreads, stretched twice.
- **Agreement:** `why()` and `find_rule` agree on all 189.
- **The rule is not found** on 17 of them:
  - 15 of the Mac's 16, every one but folio 43;
  - and folios 133 and 197, which the scan does find.
- **On seven of the 15** (folios 145, 161, 163, 165, 175, 187 and 195),
  `why()` shows the rule's row: alone, clean, but starting 17 to 28 px
  right of the column's edge and measuring 183 to 192 px, under the 195
  floor. Enlarged on three of them, the rule is there from the margin,
  but its first 20 to 28 px, at the gutter on a recto, are paler than
  `norm < 185`. At `norm < 200` the run is no longer.
- **On folios 151 and 157**, rectos whose rule is found, it is dark to
  the margin: 212 and 210 px.

That is a hypothesis for the scan, not a finding: the photographs are
not the scan. The detector does not move until `--why` has run where the
pages are. [It ran the same evening. On the scan, five of the seven are
so (folios 145, 161, 163, 165 and 175), and folio 167 besides; folios 187
and 195 are pale along their whole length. See « The pale rule », 7
December 2026.]

### And

- **`verify`:** nothing moves.
  - The produced files are identical.
  - veraPDF 1a PASS.
  - Checks 1 to 7 as expected.
  - 9 to 12 on the cache: 0, 2, 0 and **5** failures, NOT CHECKED.
- **Check 12 on the cache gives five pages here, not three:** folios 29,
  161 and 171 as before, and 35 and 48. It is the same on `main`, and at
  d1c71e3, the commit that brought the cache. Nothing in the volume moved.
  - The container is new, and has no leaf of the scan at all.
  - The run that first counted three, « Run here on the cache, with five
    pages » (« Checks 8 to 12 against the scan »), held the five leaves
    the commissioner sent: 8, 39, 52, 134 and 199. The entries after it
    write « 0, 2, 0 and 3 », most of them « as before ».
  - `_core_x0()` measures a note line's left edge on its x-height, on the
    page's image (« Folios 35 and 48: a descender in the band »). Leaves 39
    and 52 are folios 35 and 48. Without them it keeps the cache's x0, the
    descender's: +1 and +2 px, and five indents for six paragraphs.
  - CLAUDE.md and `tools/verify.py`, which name the four folios the
    missing images accuse, are corrected in brackets where they say so.
    The « 3 » of the entries since is left as written: it was true where
    it was counted.
- **Witnesses 403 -> 404:** `rule.py --why`.

**To be run on the Mac:**

    source ~/.venvs/gramatiko/bin/activate
    python3 tools/rule.py --why 47 143 149 163 165 167 169 171 173 175 177 179 187 189 191 199

## The pale rule, 7 December 2026

### What `--why` said on the scan

The commissioner ran `python3 tools/rule.py --why` on the 16 leaves, on
`main` (6e5b378). Each row it printed was set against the cache's bands
and the transcription's count of note lines. **Eleven of the 16 have the
rule, in the white between two bands:** 38 to 67 px under the band above,
27 to 50 over the band below, alone on its row. It is missed three ways.

- **A clean stroke that begins in from the margin:** leaves 149, 165, 167,
  169 and 179 (folios 145, 161, 163, 165, 175).
  - It begins 18 to 32 px right of the column's edge, and is 153 to 191
    px long.
  - Begun at the edge it would reach 204 to 218 px, the rule's 213 (leaf
    165's at `norm < 200`).
  - Its gutter end, on a recto, is paler than `norm < 185`. The stand-ins
    showed this on seven folios: on the scan it holds for five of them,
    and for folio 167 too.
- **A stroke broken at 185 and whole at 200:** leaves 187, 189, 191 and
  199 (folios 183, 185, 187, 195), and leaf 171 (folio 167), which also
  begins at +28.
  - At 185, runs of 1 to 7 px from the margin, while 164 to 199 of the
    280 px in the rule's place are dark.
  - At 200: 185, 211, 208, 212 and 181 px.
  - Leaf 199's 212 px is the rule `RULE_LENGTH`'s comment says this
    detector once found. It stood at the threshold's edge and has fallen
    under it since. What moved it is not measured here.
- **Tilted over two rows:** leaf 47 (folio 43), 138 px on either row and
  211 over the two together.

**Five show no row with 60 dark px in the rule's place:** leaves 143,
163, 173, 175 and 177 (folios 139, 159, 169, 171, 173). Their rule is
paler still, or begins further in.

### The pale search

`find_rule` keeps its strict search as it was. **Only where that finds
nothing**, it now searches again:
- **Darkness:** `norm < rule.PALE` (200), over three rows together, for
  the tilt.
- **Start:** of the strokes that begin near the margin, the one that
  reaches furthest. At 200, a speck before the rule's pale end is dark
  too, and on two stand-ins the first stroke was the speck's, 2 px.
- **Length:** the rule's reach from the column's edge, in the strict
  window, 195 to 260. The rule is printed from the margin; its pale end
  is the scan's, not the book's.
- **Remainder:** judged at 185 over the three rows, with the strict
  thresholds, which were set there.
- **Isolation:** the rows 5 to 14 px above and below may hold at most 30
  dark px over the rule's reach. A laxer darkness over three rows could
  weld a line of text into a stroke, as leaf 231's serifs did once at
  185.

No leaf whose rule the strict search finds can move.

`find_rule(leaf, how=True)` also returns the darkness the rule was found
at. `note_white.py` centres the rule at that darkness. `missing_lines.py`
takes the ordinate as before.

`--why` now reports, for each leaf:
- the strict search;
- then each run of rows the pale search keeps;
- then its verdict;
- where neither finds a rule, for each white of 40 px or more between two
  bands, the row with the most ink at `norm < 215`, and where its ink
  begins and how far it runs at 185, 200 and 215.

### Tried on stand-ins, not the scan

The stand-ins are the 189 from « Why the rule is not found », and the 32
leaves without notes made the same way.
- **The 32 without notes,** leaf 231 among them: nothing found, either
  way.
- **The 172 the strict search finds:** run alone, the pale search finds
  the same rule on 171, within 2 px, and nothing on leaf 106. It never
  finds anything else.
- **The 17 it misses:** 15 of the Mac's 16, and folios 133 and 197.
  - It finds a rule on 15, each in the white between two of the cache's
    bands, reaching 206 to 217 px. On the ten where `--why` found a row on
    the scan, it is within 3 px of that row.
  - Nothing on leaves 173 and 177. Their rule is whole only at `norm <
    215`, and at 215 the paper itself is dark on other leaves: on folio
    165's stand-in the white runs 707 px there.

### Abandoned

- **Lowering the 195 px floor.** Leaf 187's stroke is 185 px at 200
  from -1. But leaf 231's serifs made 185 px at the margin, which is why
  the floor stands at 195. Leaf 187 is left to its reach instead: on its
  stand-in, 210 px. The scan's figure is the Mac's to give. [It gave
  it: the pale search finds leaf 187's rule over three rows at y 1439,
  211 px from -1, reaching 210.]
- **Darkness 215.** At 215, the rows of leaves 173 and 177 run 210 and
  208 px from the margin on their stand-ins. But on folio 165's stand-in
  the white itself runs 707 px at 215. Not tried as a search.

### What comes next

The ten pages set from the spreads (« The rule's white on the spreads »)
keep their white until the scan gives its figure. Where the two differ,
the scan's takes over: it is the book, and the spread is a photograph of
it. [Done the same evening: see « The pale rule on the scan ».]

### And

- **`verify`:** nothing moves.
  - The produced files are identical.
  - veraPDF 1a PASS.
  - Checks 1 to 7 as expected.
  - 8 raises without the scan's pages.
  - 9 to 12 on the cache: 0, 2, 0 and 5 failures, NOT CHECKED.
- **The volume:** untouched. `rule.py` and `note_white.py` are not in the
  build.
- **Witnesses 404 -> 407:**
  - the pale search, where the strict one finds none;
  - the stroke that reaches furthest;
  - `note_white.py`'s darkness.

**To be run on the Mac:**

    source ~/.venvs/gramatiko/bin/activate
    python3 tools/rule.py --why 47 143 149 163 165 167 169 171 173 175 177 179 187 189 191 199 > rule-why-2.txt
    python3 tools/note_white.py > note-white-5.txt

## The pale rule on the scan, 7 December 2026

### What the Mac's run found

The commissioner ran `rule.py --why` and `note_white.py` on
`claude/pale-rules` (08d7173).

**The pale search finds 14 of the 16 rules.** They reach 204 to 220 px
from the column's edge:

| leaf | folio | y    | from margin | length | reach |
|------|-------|------|-------------|--------|-------|
| 47   | 43    | 1055 | +1          | 211    | 212   |
| 143  | 139   | 837  | +21         | 188    | 209   |
| 149  | 145   | 649  | +11         | 209    | 220   |
| 163  | 159   | 840  | +30         | 180    | 210   |
| 165  | 161   | 826  | +2          | 210    | 212   |
| 167  | 163   | 1235 | +15         | 194    | 209   |
| 169  | 165   | 1792 | +16         | 188    | 204   |
| 171  | 167   | 1366 | +25         | 184    | 209   |
| 175  | 171   | 795  | +13         | 194    | 207   |
| 179  | 175   | 1296 | +11         | 198    | 209   |
| 187  | 183   | 1439 | -1          | 211    | 210   |
| 189  | 185   | 1038 | +2          | 213    | 215   |
| 191  | 187   | 1184 | +0          | 209    | 209   |
| 199  | 195   | 1175 | +0          | 212    | 212   |

- **Where the first `--why` showed a row,** each is on it: eleven rows.
- **Leaves 143, 163 and 175** showed none, at 185. Their rules lie in the
  white between the cache's bands, within 3 px of the row the pale search
  found on their stand-ins.
- **Nothing on leaves 173 and 177** (folios 169, 173), as on their
  stand-ins. The darkest row of the white above their notes:
  - at 185 it begins 59 and 62 px in;
  - at 200 it is broken: 160 and 158 of its 300 px dark, but the stroke
    at its first dark pixel only 1 and 3 px long;
  - at 215 it runs whole from the margin, 210 and 207 px.
  - The darkest row of each other white on the same leaves holds 88 to
    175 dark px at 215.

**`note_white.py`:**
- 190 pages with a scan figure, 176 before. The median is 58.2 px, as
  before.
- The composed median is 58.5.
- Composed minus scan is within 3.7 px everywhere (folio 102), but on
  folio 185: -5.2.

### The spread against the scan

The 14 pages have both a spread reading and a scan figure. The spread
plus 1.4 stands within 2.5 px of the scan on all 14 (folio 159), median
+0.4: -1.8 (folio 185) to +2.5. The calibration on 158 pages gave a
right-hand sd of 1.6.

### Set from the scan

**Seven of the ten set from the spreads** take the scan's figure where
it stands 0.5 px or more from the composed white. `\VUsautFiletPage`
moves by the difference, and `\VUnotes`' ordinate by as much the other
way: the rule moves, and the notes stay, as before.

| folio | scan | composed before | saut, mm     | after |
|-------|------|-----------------|--------------|-------|
| 139   | 61.7 | 62.5            | 2.44 -> 2.38 | 62.0  |
| 159   | 56.4 | 59.0            | 2.14 -> 1.92 | 56.5  |
| 161   | 61.2 | 62.5            | 2.40 -> 2.29 | 61.0  |
| 165   | 62.5 | 61.5            | 2.35 -> 2.43 | 62.5  |
| 171   | 69.3 | 70.5            | 3.16 -> 3.06 | 69.5  |
| 175   | 63.3 | 62.5            | 2.27 -> 2.34 | 63.0  |
| 187   | 62.8 | 63.5            | 2.56 -> 2.50 | 62.5  |
| 185   | 57.7 | 52.5            | 1.60 -> 2.04 | 57.5  |

- **Folio 185** had no white of its own: the spread read 3.4 px over the
  composed, under the 4 px the volume sets a page's own white at. The
  scan reads 5.2.
- **Folio 159** reads 56.4 on the scan, 3.9 px over the default's 52.5.
  Never set, it would have stayed at the default. Set from the spread, it
  takes the scan's figure rather than going back to a white the scan
  puts 3.9 px off.
- **Folios 145 and 195 keep their white,** the scan within 0.5 px of it
  (74.5 against 74.5, 62.2 against 62.0). Their comments say so.
- **Folio 169 keeps the spread's,** having no scan figure.
- **Folios 43, 163, 167 and 183,** within 4 px of the composed white,
  keep the default, as before.

**After**, measured here on the composed page at 300 dpi, as
`note_white.py` measures it:
- The eight whites are within 0.3 px of the scan's figure.
- No first note line moves. Its baseline and band are the same to the
  pixel on all 16 pages.
- Rendered at 300 dpi against the build before, the PDF changes on those
  eight pages and on no other, and on each only in the rule's rows: one
  to four.

### Not done

- **A search at 215 for leaves 173 and 177.** At 215 their rule runs
  whole, 207 and 210 px. But the paper itself is dark there: 88 to 175 px
  of the darkest row of each other white on the same leaves, and on folio
  165's stand-in a run of 707 px. Folio 169 keeps the spread's white, which stands within 2.5 px
  of the scan on the 14 that have both. Folio 173 is within 2 px of the
  composed white on the spread. A third darkness would buy two figures
  that would move nothing, and could find the paper elsewhere.

### And

- **`verify`:**
  - the produced files are identical;
  - veraPDF 1a PASS;
  - checks 1 to 7 as expected;
  - 8 raises without the scan's pages;
  - 9 to 12 on the cache: 0, 2, 0 and 5 failures, NOT CHECKED.
- **Witnesses 407 -> 409:**
  - the eight scan whites, counted;
  - folio 185's white and ordinate.
  - Folio 165's is repointed: 157.31 -> 157.23 mm.
  - The count of `\VUsautFiletPage` in part 2 goes 61 -> 62.
- **133 pages** now carry their own white: 68, 62 and 3.

## The scan's run on main, after #98, 7 December 2026

### What the Mac's run found

The commissioner ran `python3 tools/checks.py 8 9 10 11 12` and
`python3 tools/note_white.py` on `main`, 25c8b0e, the merge of #98, with
the scan's pages. It was the first run of checks 8 to 12 on the scan's
pages since #95's, on d1c71e3. Since then:
- `ed5383b` had set the six pages with one or two note lines;
- #96 and #98 had moved the rule on eleven pages: folios 139, 145, 159,
  161, 165, 169, 171, 175, 185, 187 and 195.

- **The first try ran nothing.** The commands I gave left out
  `cd ~/gramatiko`, and ran in the home folder. The checks then ran
  alone rather than through `make -f build.mk verify`. `verify` rebuilds
  the volume and wants veraPDF, and the PDF on `main` is the build.
- **Checks 8 to 12: one failure,** check 10's at folio 136, the false
  alarm CLAUDE.md expects.
  - Check 8: 236 juxtapositions.
  - Check 11: 0 failures. The worst drift is 14 px (1.14 mm), folio 32,
    over 220 pages, 70 of them paired with lines left alone.
  - Check 12: 123 pages pass. The five pages it does not judge for a
    trace in the margin are #95's: folios 29, 139, 159, 161 and 171.
- **Against #95's run,** five lines of that output and six of this one
  differ, and all of them come from `ed5383b`:
  - 9104 lines become 9103: folio 12's second `\VUblancAlinea`, taken
    out.
  - Check 9, folio 12: 2 and 2 lines unmatched become 1 and 1. Its line
    11 reads -13 % where it read -12.
  - Check 9, folio 172: 3 and 4 become 2 and 3.
  - Check 9, folio 127: a new note, 1 line of each page unmatched. The
    run's notes go 839 -> 840.
  - Checks 8, 10, 11 and 12 print the same lines, word for word.
- **`note_white.py`:**
  - 190 pages have a scan figure, median 58.2 px (4.93 mm). The composed
    median is 58.5 over 192.
  - Composed minus scan is within 3.7 px everywhere (folio 102), as
    before.
  - The eight whites #98 set from the scan read within 0.3 px of it, as
    measured here before the merge: folio 139 +0.3, 159 +0.1, 161 -0.2,
    165 +0.0, 171 +0.2, 175 -0.3, 185 -0.2, 187 -0.3.
  - Folios 145 and 195, kept, read -0.0 and -0.2.
  - Folios 169 and 173 have no scan figure, as expected.

### Folio 127's new note is the folio

Check 9 runs here on `scan/cache` and gives the Mac's output line for
line: 103 « unmatched » notes, folio 127's among them. Run again in
worktrees, the note is absent on d1c71e3 and present on `ed5383b`. That
commit set folio 127's note line on the scan (« One or two note
lines »). #96, #97 and #98 did not bring it.

**The two lines left alone are the folio.**
- The bands are the scan's 119-147, 105 px wide, and the composed page's
  221-249, 124 px wide.
- The 38 lines of text pair as on d1c71e3, each with its own.
- The note line went down 11 px, its top from 1890 to 1901. The fit was
  made again, and it put the folio's band more than `MAX_GAP`, 16 px,
  from the composed one.
- Check 9 drops the folio's pair before it compares weights. What it
  compares on the page did not change: line 6 at -15 %, as before.

**The folio's band is not a line to compare.**
- The composed band takes in the folio's two rules. Check 11 leaves the
  folio out for that reason, its comment says: « its detected top
  depends on the rule, not on an ascender ».
- Measured centre to centre over 214 pages, the composed folio stands
  16 px nearer the first line than the scan's (median, 10 % to 90 %:
  -22.4 to -14.0 px). That is the two detections, not the folio's place.
  The place is set by `\VUfolioY`, from the calibration's 221 px, and
  the composed band's top stands at 221 on folios 12, 127 and 172.
- Of check 9's 103 « unmatched » notes, the folio is among the lines
  left alone on 53 pages and the only one on 40. Folio 127 is one of
  the 40.

**Tried and not kept: leaving the folio out of check 9's matching,** as
`_pair_lines` leaves it out of check 11's. Measured here over 216
pages, those whose composed bands count the transcription's lines:
- The « unmatched » notes would go 103 -> 66.
- But the text lines would pair differently on 7 pages.
  - Six lose one pair. The test on the scan's side -- a first band under
    a quarter of the widest -- takes a short first line for the folio.
    - Leaves 8, 9 and 15 have no folio.
    - On folios 18, 122 and 168 the cache has no folio band. Their first
      bands are 185, 122 and 252 px wide. The composed page's second
      bands, under its folio, are 185, 122 and 250.
  - On folio 230 all 25 pairs move.
- It is `_pair_lines`' own test, which check 11 uses. Telling the folio
  apart on both sides would be work of its own, and not this entry's.

### And

- **The status table at the head of this journal** said three things no
  longer true:
  - that check 11 fails, on 7 pages and then 5;
  - that the transcription runs to 227 pages;
  - that the front matter and the endpapers are left to do.
  Each is corrected in brackets where it is written, with `komp.mk` and
  the old names of two tools.
- Nothing produced moves, and no witness: this is the journal alone.

## Check 10 reads the ink the mask leaves out, 7 December 2026

### The « = » that `glyph_mask` does not keep

**Check 10 has failed at folio 136 on every run on the scan.** It reads
the first line of the body, « = *stofo ek silko*; … », +60 px from the
margin on the facsimile and +10 in the composed page. That is the width
of an indent, and a missing `\VUcontinue`. Measured on the photographed
spread on 5 December, the line is flush (« The first line of folio 136
is flush »). The flag stayed until the check could be changed and tested.

**Why the cache puts the line 60 px in.**
- The line detector, `page.lines_of`, reads the scan through
  `page.glyph_mask`.
- The mask keeps a component only if it is:
  - 3 to 70 px high;
  - 2 to 90 px wide;
  - 8 to 3000 px in area;
  - less than twelve times as wide as it is high.
- The thin bars of a lightly printed « = » can fail the first test or the
  last. The line then begins at « stofo ». [Not lightly printed: see
  « Not lightly printed » below. At norm < 185 they pass both tests;
  whether they fail one at the mask's own threshold, or `text_region`
  drops them after it, is not measured yet.] [Measured: the mask, by the
  last test. See « The mask drops the « = » for its length ».]
- The mask is not changed. It reads every leaf, and `scan/cache/`
  records what it read: a change there is a new cache and a new run of
  every check on the scan.

**The photograph cannot show the failure.**
- Its « = » is thicker, two bars 39 x 5 px, and the mask keeps them.
- On the stand-in for leaf 140 the line detector puts the line at
  x 272, the margin being 274.
- Only the scan has the bars the mask drops.

### The gap read again

Where check 10 finds the facsimile's first line further in than the
composed page's, `_opening_ink` reads the gap again on the scan's
image, from 12 px left of the margin to the line's detected edge.
- **Darkness:** norm < 185, as `_fold` and `_core_x0` read the image. No
  test of shape.
- **A mark counts if:**
  - it is at least 8 px wide (folio 29's specks are 2 and 6 px);
  - it lies within the rows of the line's own letters, which a
    descender from the line above does not reach.
- **The leftmost mark is where the line begins.**
- **If that edge is within the check's 24 px of the composed page's,**
  the page gets a NOTE that gives each mark. Otherwise it fails as
  before, and says what the gap holds.
- **Without the image,** nothing is read, and the failure says so: « the
  gap not read again: no image of the scan ». In this container check
  10 still fails at folios 79 and 136 on the cache, as before.
- The function is only called on a first line that would otherwise
  fail. On the scan that is folio 136, and no other page.

### Tried on the stand-ins

**Check 10, with the stand-ins in place of the scan's pages.**
- Folio 136 is a NOTE: « -2 px on the scan's ink, as composed (+10) ».
  Its two marks are 39 x 5 px, darkest 57 and 58.
- Folio 79 still fails. Its fold is the scan's, and on the scan check 10
  notes it.

**`_opening_ink` on every line the cache reads as indented,** 36 to
84 px in. That is 1909 lines on 221 stand-ins.
- 124 lines hold a mark in the gap. That says little about the scan:
  - The photograph is not registered on the scan to the pixel. On folio
    47 the stand-in puts the « - » of « -ez » at +27. The cache and the
    composed page put the line at +61 and +59.
  - On the scan itself, a letter the mask keeps sets the line's edge, so
    it cannot lie in the gap.
- **Twelve of the 124 open on a « = »:** folios 13, 28, 119, 128, 136
  (twice), 143 (twice), 146, 150, 155 and 186. The cache reads all
  twelve 54 to 72 px in.

**Which first lines open on such a mark,** counted from the
transcription: eight pages.
- Folio 136, on a « = ».
- Seven on a hyphen or a dash: folios 47, 149, 154, 161, 162, 194 and
  231.
  - Each stands in from the margin. The cache and the composed page agree within
    22 px (folio 231: +56 and +34).
  - Check 10 does not read their gap again.

### To be run on the Mac

    cd ~/gramatiko
    git fetch origin claude/check-10-folio-136
    git checkout claude/check-10-folio-136
    source ~/.venvs/gramatiko/bin/activate
    python3 tools/checks.py 10 > ~/Desktop/check-10.txt 2>&1

**What decides it is the scan.**
- If its « = » is darker than 185 and 8 px wide, check 10 notes folio
  136 and passes. Then CLAUDE.md and `verify` read « check 10 passes ».
- If not, the failure says what the gap holds, and the threshold is
  measured from that.

[Run the same evening: the first. See « The Mac's run ».]

### The Mac's run

The commissioner ran check 10 on the scan, on the branch at a43a3ea, the
same evening.
- **Folio 136 is a NOTE:** « +60 px from the margin on the line detector,
  -3 px on the scan's ink, as composed (+10) ». The gap holds two marks:
  - -3 px, 39 x 4 px, darkest 0;
  - -2 px, 38 x 4 px, darkest 0.
- **Nothing else moved.** Against the run on `main` after #98 (« The
  scan's run on main, after #98 »):
  - folio 136's FAILED is now that NOTE;
  - the OK line « the 8368 line openings are at the margin, indented or
    centred, and the endings agree with the facsimile » appears, now that
    nothing fails;
  - 0 failures, 254 notes, where there were 253.
- **CLAUDE.md reads « check 10 passes »**, and `verify` holds it there.
  Its pattern takes either form, as it does for check 11: on the Mac's
  output it says « check 10 passes », and on the run on `main` it fails.

### Not lightly printed

**The « = » is as dark as any letter on the scan.** Its darkest pixel is
0. This entry called it lightly printed, and « The first line of folio
136 is flush » called it the palest glyph on the line: that was the
photograph (darkest 40, and 57-58 on the stand-in), not the scan.
Corrected where written:
- this entry and « The first line of folio 136 is flush »;
- the « 8 quatervicies » entry and the status table at the head;
- the comment on `_opening_ink` in `tools/checks.py`;
- leaf 140's note in `content/20-part2.tex`;
- CLAUDE.md.

**And at norm < 185 the bars pass every test of the mask.** 39 x 4 px is
4 px high and 9.75 times as wide as high, under 12. [After the deskew,
where check 10 read them. Before it, where the mask reads, one of the two
is 39 x 3 px at 185, 13 times as wide as high: see « The mask drops the
« = » for its length ».] The mask does not
read the leaf at 185:
- `page.glyph_mask` thresholds at Otsu's level, one per leaf;
- it reads the leaf before deskewing, and check 10 measured after.

And the mask is not the last step. The lines are read on what
`page.text_region` keeps of it, which cuts at the text column's edge and
drops what it cannot weld to a line. So the bars are dropped in one of
two places:
- by the mask, failing a test of shape at Otsu's level before the deskew
  (a bar 3 px high there is 13 times as wide as high, or the bars break
  up);
- or by `text_region`.

Which, is not measured: only the scan can say. [Measured the same night:
the mask, and not `text_region`. See « The mask drops the « = » for its
length ».] Until it is, check 10's
NOTE says « ink the line detector leaves out », which is certain, and
not « the glyph mask », which a43a3ea wrote. This entry's title keeps
« the mask »: seven places cite it.

**`tools/opening_ink.py` measures it.** For a leaf (140 by default), it
prints:
- Otsu's threshold and the deskew angle;
- in check 10's gap, the glyph mask's pixels, and how many of them
  `text_region` keeps: the mask has dropped the bars if the first is
  near 0, `text_region` if only the second is;
- each component 8 px wide or more in that gap, at Otsu's level and at
  norm < 185, as the mask sees it, before deskewing;
- the test of the mask each component fails.

On the stand-in for leaf 140:
- Otsu's threshold is 148;
- the bars are 38 x 4 px at that level, darkest 61 and 53;
- the mask keeps them, 185 px of mask in the gap, and `text_region`
  all 185;
- the line detector puts the line at the margin.

To be run on the Mac, if the commissioner wants the cause measured:

    cd ~/gramatiko
    git fetch origin claude/check-10-folio-136
    git checkout claude/check-10-folio-136
    git pull
    source ~/.venvs/gramatiko/bin/activate
    python3 tools/opening_ink.py > ~/Desktop/opening-ink.txt 2>&1

Check 10 does not depend on the answer: it reads the gap at 185.

### And

- **The message of a43a3ea is wrong on one point.** It says « Tried and
  not kept: changing glyph_mask itself ». That change was weighed, not
  tried. It was set aside because the mask reads every leaf, and
  `scan/cache/` records what it read.
- **In this container check 10 still fails at folio 136,** on the cache
  without the scan's image: « the gap not read again: no image of the
  scan ». Folio 136 joins folios 29, 79, 161 and 171 in CLAUDE.md and in
  `verify`'s docstring, as a page the checks accuse without the image.
- One witness, 411 -> 412: `verify` reads « check 10 passes ».
- The checks here: 1 to 7; 8 raises without the scan's pages, 9 to 12
  not held to the figures.

## The mask drops the « = » for its length, 7 December 2026

**`page.glyph_mask` drops folio 136's « = », by its last test.** The
commissioner ran `python3 tools/opening_ink.py` on the scan, on `main`
after #100. Leaf 140, folio 136:

    leaf 140: Otsu threshold 132, deskew -0.45 deg; first line y 204-235, detected edge +60 px; in the gap, glyph mask 0 px, kept by text_region 0 px (its column's left edge +0 px)
      at Otsu   -2 px: 38 x 3 px, area   68, darkest   0: the mask drops it, 12.67 times as wide as high
      at Otsu   -2 px: 37 x 3 px, area   77, darkest   0: the mask drops it, 12.33 times as wide as high
      at 185    -2 px: 38 x 4 px, area   83, darkest   0: the mask keeps it
      at 185    -3 px: 39 x 3 px, area   99, darkest   0: the mask drops it, 13.00 times as wide as high

- **The mask, not `text_region`.** The glyph mask holds 0 px in check
  10's gap, so `text_region` had nothing to cut.
- **The last test, not the height.**
  - Otsu's level on this leaf is 132; on the stand-in it is 148.
  - At that level, before the deskew, the bars are 38 x 3 and 37 x 3 px.
  - 3 px passes the height test (3 to 70). 38 / 3 = 12.67 and 37 / 3 =
    12.33 fail « less than twelve times as wide as high ».
- **The same test dropped folio 42's em dashes** (« 8 nonies »): flat and
  wide, rejected as more than twelve times as wide as high. A « = » of
  this book, 3 px thick at Otsu's level and 37-38 px long, stands just past
  that limit on the scan. On the photograph its bars are 4 px thick at
  148, 9.5 times as wide as high, and the mask keeps them.
- **Before and after the deskew.** Check 10 read 39 x 4 and 38 x 4 px at
  185, after the deskew. Before it, at 185, one bar is 38 x 4 and the
  other 39 x 3. The rotation is -0.45 degrees, and its cubic resampling
  spreads a 3 px bar over four rows.

**Corrected where written:**
- **cf22a0b's message and « Not lightly printed » above** say that at
  norm < 185 the bars pass every test of the mask. That holds after the
  deskew only. The message cannot be amended; the entry has its bracket.
- **a43a3ea's comment in `tools/checks.py`** says the bars are « neither »
  3 to 70 px high nor under the ratio. They fail the ratio alone. The
  comment now has its bracket, as do:
  - `tools/opening_ink.py`'s docstring;
  - the witness comment;
  - the « not measured yet » brackets of the entry above.

**Nothing else changes.**
- The mask stays as it is, weighed and not tried. A ratio of 13 would keep
  this « = » and change what every leaf's mask keeps: a new `scan/cache/`,
  and a new run of every check on the scan, for one page that check 10
  already reads right.
- Check 10's NOTE keeps « ink the line detector leaves out ». It is true
  here, and on another page `text_region` could be the one that drops the
  ink.
- The cache reads the twelve other lines that open on « = » 54 to 72 px in
  (« Tried on the stand-ins »). Very likely the same test, but it is
  measured on leaf 140 alone. Check 10 compares the facsimile's opening
  with the composed page's on a page's first line only, so these raise
  nothing.

Here: 1 to 7; 8 raises without the scan's pages, 9 to 12 not held to the
figures. No witness: nothing is fixed.

## The scan's run on main, after #101, 7 December 2026

**Checks 8 to 12 on the whole scan: 0 failures, 841 notes.** The
commissioner ran `python3 tools/checks.py 8 9 10 11 12` on `main` at
9e41d16, on their Mac, after #100 and #101. It is the first run of the
five on the scan without a failure.

**Against the run after #98** (« The scan's run on main, after #98 »),
three lines of the output differ, and all three are folio 136:
- its FAILED is the NOTE « +60 px from the margin on the line detector,
  -3 px on the scan's ink, as composed (+10): it opens on ink the line
  detector leaves out (-3 px, 39x4 px, darkest 0; -2 px, 38x4 px, darkest
  0) »;
- check 10's OK line, « the 8368 line openings are at the margin, indented
  or centred, and the endings agree with the facsimile », appears, now
  that nothing fails;
- 1 failure and 840 notes become 0 and 841.

**Each check, as it stands:**
- **8:** 236 juxtapositions at 300 dpi.
- **9:** no failure. Its 566 notes are as before:
  - 305 « emphasis probably forgotten »;
  - 144 « emphasis probably in excess »;
  - 103 pages with lines of the facsimile or the composed page unmatched;
  - 13 pages whose bands cannot be told apart;
  - 1 blank page.
- **10:** no failure, 254 notes.
- **11:** worst drift 14 px (1.14 mm), folio 32, over 220 pages, 70 of
  them paired with lines left alone. 16 pages not measured.
- **12:** 123 pages of notes, each with as many paragraphs as indented
  lines. 5 not judged, folios 29, 139, 159, 161 and 171, for a speck in
  the margin of the notes.

**`verify`'s expectations, read from CLAUDE.md and fed this output by
hand,** all hold:
- checks 8, 9 and 12 pass;
- check 10 passes;
- check 11 passes.

Nothing else changes. Here: 1 to 7; 8 raises without the scan's pages,
9 to 12 not held to the figures.

## Check 9 past a ruled line, and the TABELO's dots, 7 December 2026

**The 20 strongest notes of check 9 on the scan hide no misread weight.**
The commissioner asked for them to be looked at. They are from the run on
`main` after #101 (566 notes, 449 of them on a line's weight). Each pair
was replayed. Its scan band was cut from the photographed spread and laid
above its composed band, and measured. They are of four kinds.

- **Six lines paired with the wrong line.**
  - Folio 16's lines 32, 33, 38 and 41 (-42 %, +64 %, +52 %, -61 %).
    The ruled line « satûr- / dio (3). » adds a line to the composed
    page. Under it, the pairing slipped one line, the notes included.
    Lines 33 and 41 were seen on the crops; 32 and 38 were matched by
    their widths.
  - Folio 230's lines 23 and 24 (+161 %, +209 %). The whole page was one
    line off: the scan's bold « Prefixi teknikala » against the composed
    « Prepozicioni prefixa », and « Prepozicioni prefixa » against
    « Sufixi : ».
- **Nine rows of the TABELO judged against its dots: folio 231's lines 30
  to 38** (+39 % to +62 %), « 1e Substantivo kun substantivo …… 168 ».
  They are paired right. The page's median, 0.458, is set by its affix
  rows, which are mostly leader dots. Measured in the middle of the line,
  photograph against composition, the dots give 1.16 and the letters
  3.70.
- **Two bands of the scan that hold two lines.** Leaf 15's line 30
  (+116 %) is a band 65 px high, and folio 93's line 43 (+77 %) one of
  57 px. The weights of both printed lines agree with the transcription.
- **Three real differences of ink, the weights agreeing.**
  - Folio 96's line 42 (+40 %), « (Progreso, II, 353). », with « 353 »
    bold as ruled on 28 November. Mean stroke, ink over skeleton:
    « 353 » 5.82 px, the line's roman words 5.41, « (Progreso, » 5.14,
    the italic 5.13, « II » 4.86.
  - Folio 126's line 41 (+45 %) and folio 123's line 43 (+40 %). Both
    are page feet, heavily inked and speckled on the photograph.

**Two marks for the book.** Both were found on those page feet. Like the
comma after « puêri », the photograph cannot settle them. Both are
recorded in their leaves' notes and put to the commissioner; nothing is
changed.

- **Folio 123, the end of note (2), « (ex. : propr-amo). ».** It is read
  with a full stop. Enlarged eight times, the mark has a head at the
  baseline and a thin tail.

  | | size | ink | under the baseline | darkest |
  |---|---|---|---|---|
  | the mark | 7 x 10 px | 47 px | 4 px | 22 |
  | the page's commas | 7-9 x 11-13 px | 47-59 px | 5-7 px | — |
  | the page's full stops | 6-7 x 7 px | 29-37 px | 0-2 px | — |

  If the book prints a comma, the note ends on one, like folio 74's
  note (1), ruled corrected. [It prints a full stop, as transcribed:
  seen on the book by the commissioner, 8 December 2026. See « Two full
  stops, seen on the book ».]
- **Folio 126, the last line, « … dicar gepatri. E same pri frato, kuzo,
  onklo e. c. ».** The mark after « gepatri » has a comma's shape, 7 x
  11 px, 49 px of ink, reaching 6 px under the baseline. It is pale,
  darkest 42, where the commas after « frato » and « kuzo » are darkest
  0. But the full stops of « e. c. » are as pale (45). The capital « E »
  after it reads as a full stop's. Those two commas look like semicolons
  at four times; it is specks above them, darkest 70 to 113. [A full
  stop, as transcribed: seen on the book by the commissioner, 8 December
  2026.]

**Check 9, corrected, in three places.** All are in `tools/checks.py`.

- **A line added by ruling.**
  - `read_transcription()` now marks the lines of a `\VUcorrige` whose
    second argument holds more line breaks than its first.
    - Each line it touches is `reset`: its words are not 1925's.
    - Each line after an extra break is `added`: it has no line of 1925.
    - Folio 16's is the only such correction: « satûr- » is re-set and
      « dio (3). » is added. Every other line of the 236 pages reads as
      before.
  - On the scan, folio 16's lines stand 49-50 px above the composed ones
    down to « satûr- », and 90-93 px under it. No one scale and offset
    fits both.
  - Check 9 now leaves the added band out of the pairing. It raises the
    bands under it by its pitch, 40.5 px centre to centre: the composed
    page as 1925 sets it. Folio 16 then pairs line for line, its 42
    lines of text with 1925's.
  - The re-set line is not judged. « satûr- » holds « merkûrdio » and not
    « dio (3). », and came out at -14 %.
- **The TABELO's rows, measured left of their page numbers.**
  - The scan's line band never holds the number. It stands in its own
    column, `\VUindexColonne`, 8.99 mm (106 px), past the column the
    line detector cuts at. On the six TABELO pages paired, the composed
    band is 100 to 111 px wider than the scan's at the median.
  - The leader dots are measured apart, from the « . » words of the
    PDF's text layer. Left of the numbers, folio 231's rows fit
    ink = 0.77 x text + 0.58 x dots.
  - A row whose composed ink is more than half dots is not judged, and
    check 9 says so.
    - Half follows from the threshold: a forgotten weight is +24 % on
      the line it covers (folio 11), and 12 % is half of that.
    - Against their own median, the dot rows run from -22 % (folio 227's
      « tra …… 224 ») to +19 % (folio 228's « certe …… 94 »). 22 of them
      fall past the threshold, two being lines the detection half lost.
  - The rows left are judged among themselves, a size of their own
    (`\VUindexCorps`, 8.26 pt). Folio 231's rows of text then run from
    -3 % to +7 %.
- **Folio 230 paired one line off.**
  - The detection kept 26 of the page's 40 lines.
  - Its two heads, « Prefixi » and « Sufixi : », are 126 and 113 px wide
    on the scan's band. The composed bands, the number included, ran the
    whole measure.
  - Their widths cost the right pairing 70 and the pairing one line off
    68, and the matching kept the second.
  - Measured left of the number, the heads are 114 and 100 px. The page
    pairs as 1925 sets it, « ri- » and the 13 lines the scan lost left
    alone.

**What moves, run here on the repository's `scan/cache/`.** Check 9
reads nothing else of the scan, and here it gave the Mac's 566 notes
before the change. [And the Mac's run of the branch, before it merged,
gives the figures below note for note: the same 520 notes, the same 401
weight notes, each with the same folio, line and figure.]
- Its weight notes go from 449 to 401.
- Its notes go from 566 to 520. Two of the 520 are new: they say what is
  set apart. One counts 131 TABELO rows (folios 226 to 231); the other,
  folio 16's two re-set lines.
- No page changes but folios 16 and 226 to 231. Folio 16 loses its six
  notes; « 2 of the facsimile and 3 of the composed page unmatched »
  becomes 1 and 1, the folios.
- TABELO rows flagged over folios 226 to 231: 47 before, 5 now.
- Checks 1 to 7 unchanged: 1 failure, check 4's false alarm at folio
  174, and 15 notes.

**Still flagged in the TABELO: five bold heads with dots.**
- Folio 229's « Elementi di vorto », « Procedi di vortifado »,
  « Nemediata derivado » and « Mediata derivado », +21 % to +28 %.
- Folio 230's « Prefixi teknikala (equi-, ko-, mono-) », +16 %.

They are bold in both editions, as the photograph shows. Their dots are
the roman rows' size: 20 to 22 px of ink each on the photograph, after
bold and roman heads alike. Their x-height on the photograph is 19 px
against 17 for the composed bold. Folio 229's « Tempi e modi : », a bold
head without dots, shows much the same, 18.5 px against 16, and its ink
agrees within 1 % (too short a line for check 9 to judge it). Why 1925's
heads with dots are heavier is not settled.

**Tried and not kept.**
- Setting each row's ratio against a line in its leader share, fitted to
  its page by Theil and Sen's median of slopes, every row judged. Folio
  231 came within 15 %, but folio 227's affix rows still ran from -22 %
  to +15 %, eight flagged. The dots' scatter stays, whatever line is
  drawn through it.
- Least squares on ink = a x text + b x dots did no better: folio 227,
  -21 % to +17 %.
- Judging the dot rows among themselves: 22 past the threshold. A
  forgotten weight could not show on them.

**Witnesses: 412 -> 415.** Three are new: the `added` mark, the bands
raised under it, and the TABELO's cut at its numbers. Two are repointed,
check 9's widths given to the matcher and its « long enough on both
pages ».

Here: 1 to 7; 8 raises without the scan's pages, 9 to 12 not held to the
figures. Check 9 run whole on the cache, as above.

## Two full stops, seen on the book, 8 December 2026

**BOTH MARKS PUT TO THE BOOK ON 7 DECEMBER ARE FULL STOPS, AS
TRANSCRIBED.** The commissioner saw them on the book. Folio 123's note
(2) ends « (ex. : propr-amo). », and folio 126's last line reads
« … dicar gepatri. E same pri frato, kuzo, onklo e. c. ». The
transcription read them right. Nothing is corrected, and no figure
moves.

What the photograph had shown, measured enlarged eight times (« Check 9
past a ruled line, and the TABELO's dots »):

| | size | ink | under the baseline | darkest |
|---|---|---|---|---|
| folio 123's mark | 7 x 10 px | 47 px | 4 px | 22 |
| folio 126's mark | 7 x 11 px | 49 px | 6 px | 42 |
| folio 123's commas | 7-9 x 11-13 px | 47-59 px | 5-7 px | — |
| folio 123's full stops | 6-7 x 7 px | 29-37 px | 0-2 px | — |

On these two page feet, heavily inked and speckled, the photograph gave
two full stops a tail 4 and 6 px deep. Folio 126's has a comma's size
and depth. What pointed the right way was the capital after each mark
and, on folio 126, the mark's paleness, like the full stops of « e. c. »
on the same line. The comma after « puêri » went the other way: hidden
by a crease on the photograph, printed in the book. Either way, the
shape of a mark on the photograph does not decide a comma against a
full stop. The book does.

The two leaves' notes say so, in brackets after the doubt
(`content/20-part2.tex`, leaves 127 and 130).

**And check 9 on the Mac.** The commissioner ran it on the branch of
#103, before it merged. It gives 0 failures and 520 notes. Compared here
note by note, they match the container's run: the 401 weight notes with
the same folio, line and figure, the unmatched lines, the composed line
counts, and the two notes on what is set apart. Recorded in that entry's
« What moves ».

## Check 9's notes at 20 % or more, 8 December 2026

**FOUR OF THE 71 WERE THE TRANSCRIPTION'S. Three examples read roman
are bold in 1925, and a citation read italic is printed bold italic.**
The commissioner ruled all four: the three examples bold, corrected in
the transcription; the citation a wrong fount, set italic by
`\VUcorrige`. The other notes hide no misread weight. [One does:
folio 160's line 3, passed below among « weights agreeing », is bold
in 1925 with the line after it, ruled the same day -- see « Check 9's
single-line notes, 12 to 20 % ».]

### What was looked at

The run of #103 gave 520 notes, 401 of them on weight. Of those, 71
read 20 % or more from their page's median. Five were among the 20
strongest, triaged on 7 December (« Check 9 past a ruled line, and the
TABELO's dots »). Each of the other 66 was looked at on the
photographed spread, enlarged 1.8 to 4 times, against the lines around
it.

### The four

A whole line whose bold was read roman reads about +24 % (folio 11's
calibration).

| folio | line(s) | check 9 | lines around | ruled |
|---|---|---|---|---|
| 143 | l8, « cindrea, orea, arjentea, kuprea, plombea; tigrea, zebrea felo; » | +35.6 % | +2.0 to +5.9 % | the whole line bold |
| 165 | l26-28, « konstrukturo » … « skriburo, e. c., la kozo » | +25.6, +19.5, +25.7 % | +3.2 to +9.7 % | bold to « skriburo, »; « e. c., la kozo » roman |
| 166 | l10-12, « Ex. : Multa / insuli esas emersuri … / … madrepori. » | +3.5, +21.8, +10.5 % (a short line) | -5.7 % | bold from « Multa » |
| 163 | note l42, « *Progr.*, VI, 595. » | +35.2 % | +13.5 % | bold italic in the print; set italic |

Enlarged, each reads against its own neighbours:
- **Folio 143:** line 8 is as heavy as « kastanea », « oranjea » on
  line 7.
- **Folio 165:** the list is heavier than the same stems set roman on
  line 29, « konstruktir, piktir, skultir ».
- **Folio 166:** « emersuri » is heavier than the roman « emersar »,
  printed three times on the two lines above.
- **Folio 163:** « Progr. » is heavier than the italic « gibo-hava! »
  before it. It is the only bold italic of the text, but for the title
  page's « (Luxemburgia) ».

The stroke points the same way, measured as ink area over skeleton
length at 4x, in px on the spread:

| folio | the words in question | bold on the page | roman on the page |
|---|---|---|---|
| 143 | line 8: 3.11-3.48 | heads of lines 6-7: 3.12-3.53 | long words of lines 5 and 9: 2.76-3.06 |
| 165 | the list: 3.12-3.52 | — | the same stems on line 29: 3.04-3.32 |
| 166 | « emersuri » 3.09, « produktesis » 3.60 | — | « emersar » x 3: 2.65-2.86 |

On these photographs it separates bold from roman by only 10 to 15 %,
so it supports the readings without making them.

**Folio 165 contradicts the survey.** Its leaf's note recorded the list
in -uro as « ROMAN and not bold … settled this time ». Leaf 166's -izar
examples, the same kind of doubt, were ruled bold on 27 November. The
note is corrected where it is written, in brackets.

### The 61 others

| count | what |
|---|---|
| 16 | the last note line of a page [passed on the place alone, not enlarged; looked at on the spreads the same day, the weights agree -- see « The 22 notes passed on their place »] |
| 6 | the first body line of a page [the same: looked at since, the weights agree] |
| 10 | speckled page feet (folios 99, 102, 123, 125, 126) and two stains (49, 190) |
| 8 | negative, on a line with nothing set bold: a missing bold reads positive; 7 of them first note lines with short bands |
| 8 | set bold and bold in 1925: 6 positive, four of them set bold throughout, which a missing bold cannot explain, and folio 78's lines 31-32, whose roman words are roman on the spread; 2 negative, folios 169 and 100, short bands (0.7 of the median), bold on the spread |
| 4 | the TABELO's bold heads on folio 229, known and not settled |
| 9 | other lines, enlarged, the weights agreeing: folios 30, 66, 89, 96, 154, 155, 160, 168, 217 [not folio 160: its line 3, « ta formo esas variiva o variebla; mea sentimenti », +24.4 %, is bold in 1925 with the line after it, ruled the same day; the other eight, enlarged again, agree -- see « Check 9's single-line notes, 12 to 20 % »] |

The position on the page is check 9's own systematic. Over the 7388
lines it judges:

| lines | median | flagged |
|---|---|---|
| a note group's last line | +9.9 % | 48 of 116, all but one positive |
| a page's first body line | +5.6 % | 34 of 206, all positive |
| a first note line, band under 0.95 of the median height | -8.2 % | 13 of 43, all negative |
| bands under 0.8 of the median height | -4.7 % | 79 of 1312 negative, 7 positive |
| bands over 1.3 | +4.7 % | 57 of 398 positive, 2 negative |
| lines mostly bold | -0.4 % | — |
| lines mostly italic | +1.7 % | — |

### Not ruled, to be seen on the book

- **Folio 143, « cindreo, sangeo. », which opens line 9.** It looks
  roman on the photograph, and its line reads +5.9 %. But the stroke
  does not separate the weights on this page: « cindreo » measures 3.23,
  « sangeo » 2.83. Left roman, as transcribed.
- **Folio 113, « Ma en : » before a bold example.** Seen in passing; it
  is not among the 71, its line reads +6.9 %. Its stem measures 3.90 and
  3.74 px, against 3.2-3.8 roman and 3.7-4.2 bold on the next lines. But
  the leaf's fold darkens that side of the page, the fold that its note
  says makes `tools/weight.py` unusable there. Left roman.
- **Folio 166, « Multa ».** Alone at the end of its line, it is the
  least certain of the four on the photograph. It is bold by the
  ruling, with the sentence it opens.

### Tried, and abandoned

- **The median horizontal run as the stem.** At 3x it moves in steps of
  a third of a pixel, too coarse. It was replaced by the interquartile
  mean of the runs in the middle third of the x-height. That reads short
  words and punctuation high (« e. c., la kozo » on folio 165): it was
  used on long words only, with the same letters compared by eye.
- **The idea that bold lines read high on the scan.** Measured, lines
  mostly bold read -0.4 % in the median. A positive note on a line set
  bold throughout is not a weight.
- **Folio 166's line 11 at actual size.** It was first passed as
  « uniform »; enlarged, it is bold. Every line with roman words in it
  was then enlarged: the lesson of the nine first readings, once more.

### What moves

**The volume:**
- `gramatiko.md`: 495,517 → 495,541 bytes, six bold runs of four
  asterisks each.
- `afixi/`: 133,596 → 133,620 bytes, under « -e- » and « -ur- ».
- `temi/index.md`'s unnumbered blocks: 247,493 → 247,517 characters.
- `temi/`'s topics, the anchors, paragraphs, notes and blocks:
  unchanged.
- The PDF: one line of page 145 and three each of pages 167 and 168,
  justified, no new overfull box. Page 165 is pixel-identical: the
  ruling sets what was there.

**Check 9**, run here on `scan/cache`:
- notes: 520 → 515; weight notes: 401 → 396;
- the five gone are folio 143 l8, folio 165 l26-28 and folio 166 l11;
- no other note moved by more than a point;
- folio 163's line stays at +35 %, as folio 96's « 353 » does: a ruling
  sets what 1925 does not print.

**Witnesses:** 415 → 419.

Here: 1 to 7; 8 raises without the scan's pages, 9 to 12 not held to
the figures.

## Check 9's notes in runs, 12 to 20 %, 8 December 2026

**NONE OF THE 14 HIDES A MISREAD WEIGHT.** Enlarged on the photographed
spreads, every word in these lines has the weight the transcription
gives it. Nothing is put to the commissioner, and nothing changes.

### Why these 14

The three passages ruled bold that morning (« Check 9's notes at 20 %
or more ») were each a run of consecutive lines, one of them at
+19.5 %. The next place to look was therefore the band under 20 %.
After #105, check 9 gives:

- 396 weight notes;
- 329 of them between 12 and 20 %;
- 214 of those positive, the direction a misread bold gives;
- 101 of those on lines mostly roman, and not a page's first line or a
  note group's last, which read high for their place alone;
- **14 of those in runs of two or more consecutive lines.**

### The 14

| folio | lines | check 9 | what it is |
|---|---|---|---|
| 38 | 31, 32, 34, 35 | +14, +16, +14, +19 % | **Tall bands**, 25 px against 17-19 for lines 29, 30, 36 and 37 (1.33-1.39 of the median): these lines read high whatever their weights. On the spread, the weights of lines 34 and 35 agree word for word, « **qua vu vidas**, on dubus, kad **qua** vidas **vu** ». |
| 43 | 40, 41 | +16, +18 % | The weights agree. Stems: roman 2.6-3.0 px, the bold run « ne esas propre neutra, ma exter » 3.2-3.7. These lines sit at the foot of the page, and its last note line reads +18 % too. |
| 108 | 40, 41 | +16, +17 % | Roman throughout, tall bands (1.32, 1.37). Stems 2.3-3.2 px, like the roman lines above (2.5-3.1). The photograph is slightly doubled across this page, each stroke with a ghost. |
| 126 | 37, 38 | +15, +17 % | The speckled page foot, whose lines 39 and 40 were among the 71. |
| 152 | 4, 5 | +16, +12 % | The roman definition after the bold head « -et- », as under every head of the chapter. At 2.6x, « Ta sufixo » has the weight of the roman « segun » above it, not of the bold « chefo, ». |
| 162 | 24, 25 | +17, +13 % | Roman. Stems 2.5-3.2 px, like the roman lines around them (2.5-3.0). The whole note group reads +10 to +17 %. |

### Folio 38, line 32: the transcription stands

The line reads « **yuna, afabla od acerba?** Me vidis lu apene, do me
ne povas dicar », and the next « **quala il esas.** ». Is the roman
middle really roman? At 2.6x the photograph does not settle it, and the
stem does not either:

| words | stem, px |
|---|---|
| long roman words on the page | 2.4-2.9 |
| long bold words on the page | 3.0-3.6 |
| « afabla », « acerba? », set bold | 2.69, 2.90 |
| « vidis », « apene, », « povas », « dicar », set roman | 2.89, 2.99, 3.03, 3.11 |

Line 31's first word, the roman « esas », measures 3.47, in the bold
range. The line's ratio does settle it:
- a whole line whose bold was read roman reads about +24 % (folio 11);
- line 32 has nine roman words of thirteen, so set roman and printed
  bold throughout, it would read about +17 % above its neighbours,
  near +30 %;
- it reads +15.9 %, among neighbours at +13.6 to +18.6 % whose weights
  agree.

The ratio of a whole line is the measure calibrated on this volume, and
it agrees with the transcription.

### Tried, and abandoned

- **Check 9 word by word.** Each word's ink on the spread was paired in
  order with its ink on the composed page, and normalised by the
  median of the lines measured. On lines whose weights are known it ran
  from 0.7 to 1.4 for words of one weight, rising or falling steadily
  across the line: the photograph is lit unevenly from one margin to
  the other. Taking the paper's light around each word, rather than
  across the line, left the slope where it was. Not usable.
- **The stem, with the paper's light taken around each word.** It
  barely moved the figures on folio 38 (0.0 to 0.14 px). It separates
  roman from bold cleanly on folio 89 (2.6-3.0 px against 3.1-4.2).
  On folio 38 it separates the long words of known weight, but leaves
  line 32's in between. On folio 152 it does not separate them: the
  roman measures 3.2-3.4, the bold 3.3-3.8.

### What is left in the band

The other 87 of the 101 notes stand alone, one line each. These 14
were the ones most like the passages found that morning, and they hold
nothing. The 87 have not been looked at. [Looked at the same day: one
is the transcription's, folio 160's example, ruled bold -- see « Check
9's single-line notes, 12 to 20 % ».]

Nothing moves: no file of the volume, no figure, no witness. Here: 1
to 7; 8 raises without the scan's pages, 9 to 12 not held to the
figures.

## Check 9's single-line notes, 12 to 20 %, 8 December 2026

**ONE OF THE 87 IS THE TRANSCRIPTION'S, AND THE 71 HAD PASSED ITS
FIRST LINE.** Folio 160 prints the example « **ta formo esas variiva o
variebla; mea sentimenti / esas nun tote nechanjiva o chanjebla.** »
bold. It also prints bold the suffixes « **ebl** » and « **iv** », cited
at the ends of the two lines above it, as folio 159 sets them
(« \VUgras{iv} », « \VUgras{ebl} »). All of it was transcribed roman.
The example's second line is one of the 87, at +17.6 %. Its first, at
+24.4 %, was among the 71 that morning and was passed among « weights
agreeing » (« Check 9's notes at 20 % or more »). The commissioner
ruled all three bold, 8 December 2026: misreadings, corrected in the
transcription. The other 86 agree with the transcription.

### What was looked at

These are the 87 of the 101 positive notes from 12 to 20 % on mostly
roman lines that stand alone. The other 14 stand in runs and were looked
at first (« Check 9's notes in runs, 12 to 20 % »). Each of the 87 was
looked at on the photographed spread, the line with two above and two
below, enlarged 1.8 times. Folio 8 has no stand-in among the pages
here; its spread, 007, was fetched for this. Lines that looked heavy,
or whose stem read high, were enlarged 2.6 to 5 times and measured.

### By place

| count | where | what the place gives, over the 7388 lines judged |
|---|---|---|
| 20 | bands over 1.3 of the median height | +4.7 % in the median; 57 of 398 over +12 % |
| 21 | the last three lines of a page, all note lines, none a group's last | +3.8 % in the median; 47 of 324 over +12 % |
| 46 | elsewhere | mostly roman lines away from these places: -0.3 %, 44 of 4395 over +12 % |

The page foot is a systematic not measured before. A note group's last
line reads +9.9 % in the median, and the one or two lines above it
read high too, less. None of the 41 notes whose place explains them
hides a weight on the spread.

### Folio 160

Stroke, ink area over skeleton length at 4x, in px on the spread:

| words | stroke |
|---|---|
| the roman of lines 1, 2 and 5 | 2.65-2.84 |
| the example, lines 3-4 | 2.70-3.38, mostly 2.9-3.2 |
| the bold lists lower on the page | 2.93-3.34 |
| « ebl », « iv » | 2.95, 3.07 |

Enlarged, the example is heavier than « segun l'ideo expresenda »
above it, and its letters have the bold's shapes, as in the -ism- list
under it. « ebl » and « iv » are less certain on the photograph than the
sentence: they are heavier than « recevas » and « segun » beside them,
and they are the same suffixes folio 159 sets bold at its foot, in the
sentence this one continues.

Folio 160 was passed among « weights agreeing » in the 71. The other
eight lines of that row were therefore looked at again, enlarged 2.6
to 4 times: folios 30, 66, 89, 96, 154, 155, 168 and 217. All eight
agree. Folio 154's « ier » is bold, as set (3.25 px, its line's roman
2.6-2.9). Folio 217's example « L'infanto aquiras la savo » is roman,
as set (2.3-2.8 px, the page's roman). The 71's row is corrected in
brackets where it is written.

### Measured, and agreeing

Stroke in px, the median of the line's upright roman words of three
letters or more:

| folio | line | check 9 | the line | the lines around it | on the spread |
|---|---|---|---|---|---|
| 57 | 19 | +18.3 % | 3.06 | 3.00-3.04; bold 3.38 | « 52. --- *Adverbi di quanteso.* On ja konocas ti, qui uzesas »: the italic is line 18's italic and the roman line 17's roman, a little heavier (« quanteso » 2.93 against 2.79 on line 17). The 137 lines that open on a paragraph number read +0.5 % in the median: the number does not make a line read high |
| 64 | 18 | +17.7 % | 3.20 | 2.93; bold 3.33-3.37 | « Ultre ta primitiv adverbi di maniero », roman between the bold lines 15-16 and 20, the shapes not the bold's |
| 68 | 37 | +18.6 % | 2.84 | 2.57-2.69 | near the page's foot, roman |
| 70 | 39 | +19.2 % | 2.73 | 2.59-2.66 | a tall band (1.33), roman |
| 126 | 26 | +12.0 % | 2.90 | 2.74-3.08; bold 3.33-3.50 | roman, a tall band (1.41) |
| 199 | 38 | +17.5 % | 2.51-3.29 by word, the middle highest | 2.69 | roman: « senco dil radiko indikas, ka » the same widths as on line 37, to the pixel (79, 38, 98, 118 against 79, 38, 98, 119), and the same shapes |
| 200 | 25 | +12.9 % | 2.99 | 2.98-3.00 | roman |
| 203 | 26 | +17.8 % | 3.00 | 2.66-2.93 | roman |
| 216 | 2 | +12.7 % | 2.87 | 2.77-2.80 | roman |

Folio 30's last note line, « la rezultajo esus *Lio*, ne *Ilo*. », is
too short for check 9 to judge, but it looked heavy on the montage. It
is roman, with its counters filled with ink. « la » is 29 px wide,
against 26-30 for the roman « la » of the page. « esus » is 64 px,
against 62 on line 28. « la » and « rezultajo » read 3.69 and 3.50,
the blots included; « esus » 3.03 and « ne » 2.71, the page's roman.

### Tried, and abandoned

- **Width as the measure of weight.** On folio 199 the same words have
  the same widths on lines 37 and 38, which says roman only if the bold
  is wider. Calibrated on the same word set in both weights on the same
  page, over folios 159, 160, 173, 186, 198 and 199, it found one pair:
  « beleso », 90 px bold against 88 roman, 1.023. One word does not
  calibrate a measure, and a run over the whole book was stopped
  unfinished. The shapes decided folio 199.
- **The stem, z between the page's roman and bold.** Folio 64's line 18
  reads z 0.4 to 1.1, folio 203's 0.2 to 1.1: it leaves roman lines
  between the weights. The stem and the stroke both count the
  photograph's ink, and the ink is uneven down a page. The letters'
  shapes, enlarged, decide.

### What moves

- `gramatiko.md`: 495,541 -> 495,557 bytes.
- `temi/`: 179,037 -> 179,053 (under « pasivo »).
- `afixi/`: 133,620 -> 133,636 (under « -ind- »).
- `temi/index.md`'s unnumbered blocks: 247,517 -> 247,533 characters.
- Anchors, paragraphs, notes and blocks: unchanged.
- Witnesses: 419 -> 421.
- The PDF: four lines of page 162; every other page renders identical.
- Check 9: 515 -> 513 notes, folio 160's lines 3 and 4 gone; its other
  two, lines 14 and 33, read -15 and -13 % as before.

Here: 1 to 7; 8 raises without the scan's pages, 9 to 12 not held to
the figures.

## The 22 notes passed on their place, 8 December 2026

**NONE OF THE 22 HIDES A MISREAD WEIGHT.** In the 71 (« Check 9's
notes at 20 % or more »), 16 lines that end a note group and 6 that open
a page were passed on their place alone, without being enlarged. Both
places read high in the median over the 7388 lines judged: a note
group's last line +9.9 %, a page's first body line +5.6 %. The same
triage passed folio 160 wrongly (« Check 9's single-line notes, 12 to
20 % »), so all 22 were looked at again. Each was looked at on the
photographed spread, enlarged 1.8 times, against the two lines above
it (a group's last) or below it (a page's first). Every word has the
weight the transcription gives it. Nothing is put to the commissioner,
and nothing changes.

### The 22

| place | folio (line) | check 9 |
|---|---|---|
| a page's first line | 56, 104, 109, 113, 121, 213 (line 1 each) | +19.7 to +23.0 % |
| a note group's last line | 27 (37), 35 (41), 59 (42), 69 (44), 89 (45), 109 (38), 119 (43), 153 (39), 154 (43), 156 (39), 162 (44), 167 (41), 168 (40), 185 (43), 188 (39), 191 (43) | +20.0 to +32.6 % |

The other six last lines of the 71 were triaged otherwise and were seen
then:
- folio 163's « *Progr.* », ruled;
- folios 99 and 125, speckled page feet;
- folios 49 and 190, stains;
- folio 42, set bold and bold in 1925.

Four of the 22 are tall bands as well: folios 89, 121, 154 and 156,
1.32 to 1.42 of the median height.

On the spread:
- The bold that is set is bold: folio 59's « **en la dio kande il
  mortis.** », folio 109's « **se me esus.** », folio 119's
  « **automobilo** », folio 153's « **ier** ».
- The italics are italic, the same face as in the lines beside them.
  This holds for the French of folios 104 and 188, for folio 69's
  « *Kelka tempo ante nun* » under the German « *vor einiger Zeit* »,
  and for folio 185's Ido, italic like the Esperanto above it.
- The roman is roman.

### Folio 27, line 37

One line looked heavier than its neighbours: « Radiko esas *nomala*,
se, pro sua signifiko e natural valoro, ol », at +29.2 %. Two lines
above, the note opens « (3) Plu exakte : a radiko *nomala* on
adjuntas **-a** por igar lu », at -2.6 %. The two share their words, so
each can be compared with itself. Stroke, ink area over skeleton length
at 4x, in px on the spread:

| word | line 37 | line 35 |
|---|---|---|
| « Radiko » / « radiko » | 2.84 | 2.89 |
| « *nomala*, » / « *nomala* » | 2.73 | 2.64 |
| « pro » / « por » | 2.76 | 2.57 |

The heavy part is the right half of the line: « signifiko » 3.09,
« natural » 3.50, « valoro, » 3.17. Enlarged three times, the counters
of its a and o are filled with ink there, and the letters keep the
roman's hairlines. A line printed bold would be heavier from its first
word on. It is roman, as set.

Nothing moves: no file of the volume, no figure, no witness. Here: 1
to 7; 8 raises without the scan's pages, 9 to 12 not held to the
figures.

## Check 9's negative notes, 12 to 20 %, 8 December 2026

**ONE OF THE 115 IS THE TRANSCRIPTION'S: FOLIO 144'S « E. C. », READ
INSIDE THE BOLD.** Folio 144 ends its two lists of -ed- examples on
« e. c. »: « **…manuedo de sablo, tero,** e. c. » and « **…brakiedo,
kruchedo, potedo,** e. c., e. c. ». Both are roman, as the book prints
« e. c. » after a bold list everywhere else. Both had been transcribed
inside the bold. The second line is one of the 115, at -13.2 %. The
first, line 8, reads -4.7 %, under the band, and was found beside it.
The commissioner ruled both roman, 8 December 2026: misreadings,
corrected in the transcription. The other 114 agree with the
transcription.

### What was looked at

The band from 12 to 20 % holds 329 weight notes (« Check 9's notes in
runs, 12 to 20 % »). 214 are positive. These are the other 115, with
less ink on the spread than composed: the direction of an emphasis
transcribed where the print has none. Each was looked at on the
photographed spread, the line with two above and two below, enlarged
1.8 times. Folio 7 has no stand-in among the pages here; its spread,
006, was fetched for this. Lines in doubt were enlarged 3.5 to 6 times
and measured.

| count | what | on the spread |
|---|---|---|
| 41 | lines with 5 % or more of their letters set bold | All but folio 144 agree: the bold is bold and the roman around it roman. 31 of the 41 have bands under 0.9 of the median height. |
| 53 | lines with almost nothing set bold, the band under 0.9 of its group's median height | All agree. A short band reads low: of the 7388 lines judged, the 349 roman upright lines whose band is 0.7 of the median read -5.8 % in the median. |
| 5 | first note lines | All agree, roman and italic as set. |
| 16 | the rest: little or nothing set bold, bands 0.9 to 1.33, nine of them note lines | All agree, roman and italic as set. Their neighbours read -12.1 to +5.3 %. |

### Folio 144

Stem (twice the median of the distance transform on the skeleton, 4x,
px on the spread), word by word:

| | stem, px |
|---|---|
| line 8, « e. », « c. » | 2.32, 2.39 |
| line 11, « e. », « c., », « e. », « c. » | 2.53, 2.39, 2.05, 2.53 |
| the bold words of lines 8 and 11 | 2.87-3.34 |
| the page's roman words of four letters or more, lines 3, 4, 7, 9 and 14 | 2.39-2.87, but « altri, » 3.28 |

Enlarged 3.5 times, the e's have the open counter and thin bar of the
roman « exempli » on line 9. The comma after « tero » and « potedo »
stays inside the bold, as the transcription sets it after the last
bold word of a list (folios 153, 160).

The transcription sets « e. c. » inside a bold run in only three places:
these two, and folio 67's note (2), « *kredebla, videbla* **e. c.** ».
That one is bold in 1925. Its « e. » has a stem of 3.69 px and a
counter 0.05 of its box, against 0.12-0.39 for the letters with one
counter measured on lines 37 to 39. Its « c. » is 13 px wide with a
stem of 3.01, against 2.1-2.7 for the words of lines 36 to 38. Its line reads +16.7 %, as the last line of a
note group does.

### Measured, and agreeing

- **Folio 56, line 28, « dezinenco -e, ».** Its hyphen is long and
  thin, 10.8 x 3.2 px, like a roman hyphen. Its e is bold. Over folios
  55 to 58, the e's of bold words fill 0.484 of their box in the median
  (0.456 at the tenth percentile), with a counter of 0.090 (0.104 at
  the ninetieth). The e's of roman words fill 0.406, with a counter of
  0.142 (0.117 at the tenth). Folio 56's « -e » fills 0.45, with a
  counter of 0.10: bold by its counter, between the two by its ink.
  Enlarged six times beside folios 57's and 58's bold « -e », whose
  hyphens are short, it first looked roman by its long hyphen; the
  counter decides.
- **Folio 56, line 31, « super- ».** Seen at six times, it looked thin.
  At 3.5 times beside « nokte », set bold on its own line, and « vere »
  on the line above, it is bold.
- **Folio 108, line 11, « skribez. Memorez bone ».** Seen above folio
  108's line 12, « Memorez bone » looked bold. Enlarged 3.5 times,
  « Memorez » has the roman's hairline M and open e's. Its stems are
  2.87 and 2.39 px, against 3.22 for « skribez. ». Roman, as set.
- **Folio 156, line 6, « mo da Ioannes ».** Its stems, 2.80, 2.53
  and 2.53 px, fall where the bold (2.74-3.22) and the roman
  (2.32-2.87) of lines 4 to 8 overlap: the stem does not decide.
  Enlarged 3.5 times, it has the shapes of the
  bold « me vidigis » above it and « instruktigas mea filii » below it.
  The line is pale: it is the line whose o lost its left hairline on
  the photograph and read « Icannes » (« The second typo list »).
- **Folio 185, line 9.** Its -16.6 % is the ruling of 27 November:
  « décès, procès », printed italic, are set bold like the rest of the
  list. The cited « x » after « 2e », set bold, has the thick diagonal
  of the bold x of « émaux » on the next line.

### Tried, and abandoned

- **The hyphen's length as the weight of a cited ending.** 85 lines
  hold a single hyphen that could be measured.
  - The body's roman and italic hyphens: 10.5-12.3 px long and
    2.2-3.8 thick, on 33 lines.
  - The body's bold hyphens: 8.5-10.0 px long and 3.7-4.6 thick, on
    19 lines; but 10.5-12.2 px long and 2.9-3.6 thick, the roman's,
    on 12 others. One more, folio 131's at a line's end, 6.2 x 1.3 px,
    is not a hyphen's shape. The 20 in notes are smaller type.
  - On those 12, folio 56's among them, enlarged three times, the
    letters of the ending are bold.
  The hyphen of a bold ending is sometimes the roman's: it says
  nothing of the letters.
- **The stem alone, on single letters and short words.** Folio 56's
  « -e » reads 2.80 px; the roman words of its own line read 2.39 to
  3.34. The counter of the e, and the letters' shapes enlarged,
  decide.

### What moves

- `gramatiko.md`, `chapitri/sufixi.md`, `afixi/-ed-.md`: the
  asterisks move before « e. c. ». The size does not move: 495,557
  bytes, and 133,636 in `afixi/`.
- `temi/`, `temi/index.md`, the anchors, paragraphs, notes and blocks:
  unchanged.
- The PDF: the two lines of page 146, both the last line of their
  paragraph. Every other page renders identical, at 100 dpi.
- Check 9, on `scan/cache`: 513 → 512 notes. Folio 144's line 11 is
  gone, and no other note moves.
- Witnesses: 421 → 423.

Here: 1 to 7; 8 raises without the scan's pages, 9 to 12 not held to
the figures.

## Til p. 82, 8 December 2026

**FOLIO 224'S « TIL » IS BOLD, AND HAD BEEN READ ROMAN.** The commissioner
saw it. The page opens on Beaufront's notice that he gives two
prepositions here:

> *Hike ni pozas la du prepozicioni* **tra** e **trans** *omisita* pos
> **til** p. 82.

« til » is the preposition after which the two were left out, cited like
them. Folio 82's note (2), which points the other way, sets the same
word bold: « Videz, p. 224, **tra** e **trans**, omisita pos **til.** ».
A misreading of weight, corrected in the transcription,
`\VUgras{til} p. 82.`, by the commissioner's ruling.

### Measured

On the photographed spread, enlarged 4 times, px on the stand-in. The
line, three words, is not among those check 9 judges.

| | stem (twice the median distance transform on the skeleton) |
|---|---|
| « til » | 3.34 |
| « p. » | 3.01 |
| the page's 12 roman words, lines 3 and 5 | 2.80-3.01 |
| its 31 bold words, lines 3 to 6 | 2.87-3.76, median 3.07 |

The stem alone overlaps, the page's ink being heavy. The t decides
better: the ink over the letter's height, each letter cut at 0.25 of
the line's darkest ink -- at 0.5 where 0.25 merges two letters, as in
« til » -- and its pixels counted over 0.5.

| ink over height, px | t | i | l |
|---|---|---|---|
| « til » | 4.80 | 4.50 | 4.65 |
| roman: « latero », « extremajo » (line 3) | 2.98, 3.16 | none cut | 3.68 |
| bold: « tra », « trans », « Li », « sinkis », « ilua », « irez », « la », « olu », « lago, » (lines 4 to 6) | 4.30-4.95 (4) | 4.23-4.98 (5) | 3.29-4.72 (6) |

The t is the one that decides: it stands with the bold four and well
clear of the two roman. The i and the l, inside the bold range, would
not decide alone; only one roman l could be cut, and no roman i.

Enlarged beside « latero », « l'altra, », « interne. » and the bold
« Li », « tra », « ilua », it has the bold's heavy stems. « p. 82. »
is roman.

### Tried, and abandoned

- **Letters cut at the stem threshold.** At 0.5 of the line's darkest
  ink, the roman words of lines 3 and 5 fall apart into more pieces
  than they have letters, « latero » into 11, their hairlines broken;
  « til » holds together, in three. Cut at 0.25 instead, and measured
  at 0.5 within each letter; there « til »'s t and i touch, so its
  figures are from the cut at 0.5. Thirteen words of the page, « l'altra »
  and « interne. » among them, give neither cut one piece per letter, and
  are left out.

### What moves

- `gramatiko.md` and `chapitri/prepozicioni.md`: « pos **til** p. 82. ».
  495,557 → 495,561 bytes, the four asterisks.
- `temi/`, `afixi/`, `temi/index.md`: unchanged. In `chapitri/` the
  notice stands inside § 95, after « Til », so it is not in the
  unnumbered count.
- The anchors, paragraphs, notes and blocks: unchanged.
- The PDF: the one line of page 226, « **til** p. 82. ». Every other
  page renders identical, at 100 dpi.
- Witnesses: 423 → 424.

Here: 1 to 7; 8 raises without the scan's pages, 9 to 12 not held to
the figures.

## Soit que... soit que..., 8 December 2026

**FOLIO 89 PRINTS THE FRENCH « SOIT... QUE... SOIT QUE », THE FIRST
« QUE » AFTER ITS ELLIPSIS.** The commissioner asked whether it should be
« soit que... soit que... ». The entry for « Sive... sive » gives, in
each language, a bare pair and then the pair with the conjunction:

> **Sive... sive** = D. *ob... ob..., sei es* (dass)... *sei es*
> (dass)...; E. *either... or, whether... or whether, be it that... be it
> that;* I. *sia... sia...*; F. *soit... soit, soit... que... soit que*;
> S. *bien... bien, sea que... sea que* (4).

French has « soit que... soit que », as Spanish has « sea que... sea
que » on the next line; it has no « soit... que... ». The photographed
spread, enlarged 2.5 times, reads « soit... que... soit que » as
transcribed: a typo of the print, not a misreading.

Ruled by the commissioner, between « soit que... soit que », the
ellipsis moved and 1925's end kept, and « soit que... soit que... »:
the second, the closing ellipsis as the Italian « sia... sia... » and
the German « sei es (dass)... » end. Set by
`\VUcorrige{soit... que... soit que}{soit que... soit que...}`, inside
the italic, and recorded in leaf 93's note.

### What moves

- `gramatiko.md` and `chapitri/konjuncioni.md`: « *soit... soit, soit
  que... soit que...* ». The size does not move, 495,561 bytes: the same
  characters, an ellipsis moved.
- `temi/`, `afixi/`, `temi/index.md`: unchanged. No topic quotes the
  entry, and the unnumbered count, in characters, keeps its length.
- The anchors, paragraphs, notes and blocks: unchanged.
- The PDF: the one line of page 91. Every other page renders identical,
  at 100 dpi.
- Witnesses: 424 → 425. No figure of `CLAUDE.md` moves but that one,
  so no new « time » is written there.

Here: 1 to 7; 8 raises without the scan's pages, 9 to 12 not held to
the figures.
