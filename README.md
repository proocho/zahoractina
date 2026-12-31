# Záhoráčtina

Skill pre Claude, ktorý píše, prekladá a rozpráva sa po záhorácky.

> Já nic, já sem byl u babky na objedze.

Jazykové modely záhoráčtinu bežne zamieňajú s češtinou, alebo v slovenčine prepíšu každé `l` na `u`.
Tento skill vznikol opačne: Claude napísal vetu, rodený hovoriaci zo Záhoria ju opravil, oprava sa zapísala.

## Inštalácia

```bash
git clone https://github.com/proocho/zahoractina ~/.claude/skills/zahoractina
```

Potom stačí Claudovi napísať napríklad: *napíš po záhorácky prianie k narodeninám pre suseda*.

## Čo je vnútri

| súbor | obsah |
|---|---|
| `SKILL.md` | pravidlá: hlásky, tvary, slovosled, oslovovanie a čo sa nehovorí |
| `oblasti.md` | čím sa líši Malacko, Senicko a Skalica |
| `slovnik.tsv` | slovensko-záhorácky slovník, v stĺpci `inde` tvary z iných oblastí |
| `texty.md` | dvojjazyčné vety na rôzne témy, od zabíjačky po výpadok servera |
| `hladaj.py` | hľadanie v slovníku aj vo vetách, `python hladaj.py zemiak` |

## Na čo si dať pozor

- Na Záhorí sa nehovorí všade rovnako. Základ opravoval **zatiaľ jeden hovoriaci**, rozdiely oblastí sú z literatúry a slovníkov
  a hovoriaci z tých oblastí ich ešte nekontroloval.
- Stĺpec `stav` v slovníku: `potvrdené` je tvar, ktorý hovoriaci sám napísal alebo ním opravil chybu.
  `prešlo` znamená, že ho videl a neopravil, čo je slabšie.
- Hovoriaci píše bez diakritiky. Dĺžne a mäkčene sú doplnené a môžu byť nepresné.
- Vety zložil Claude, nie sú to nahrávky ani zapísané rozprávanie.

## Ako prispieť

Opravy sú vítané, najlepšie od ľudí, ktorí záhoráčtinou naozaj hovoria. Ak sa u vás povie inak,
pridaj tvar aj s obcou do stĺpca `inde` a pôvodný neprepisuj. Rozdiely medzi dedinami nie sú chyby.

## Zdroje

Rozdiely medzi oblasťami sú zhrnuté z [Atlasu slovenského jazyka](https://digiasj4.juls.savba.sk/),
[článku K. Palkoviča](https://www.juls.savba.sk/ediela/sr/1993/6/sr1993-6-lq.pdf), [štúdie S. Habijanca](https://inslav.ru/sites/default/files/isd21-22-habijanec.pdf)
a [rozhovorov v Denníku N](https://dennikn.sk/4637285/zahoraci-vravia-ze-maju-najkratsie-slovo-na-svete-kto-vlastne-su-a-akou-recou-hovoria/).

Nárečové slová, na ktoré sa hovoriaci dostal otázku, či ich pozná, boli vybrané pomocou slovníkov
[zahorie.eu](https://zahorie.eu) a [narecie.sk](https://www.narecie.sk). Obsah týchto slovníkov tu nie je, len slová, ktoré prešli.

## Licencia

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.sk). Môžeš to používať, šíriť aj upravovať, stačí uviesť zdroj:
„Záhoráčtina, proocho, https://github.com/proocho/zahoractina“.
