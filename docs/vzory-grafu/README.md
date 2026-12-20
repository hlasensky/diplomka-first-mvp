# Vzory grafů časových řad (Vega-Lite)

Rozhodnuto 2026-12-20: ilustrační grafy do práce (kap. 3, obrázek `obr:vizualizace-ukazky`) se dělají
ve Vega-Lite (porovnání s matplotlibem vyšlo pro Vega-Lite). Stejné grafy slouží jako vzory pro šablony
grafů agenta (6.5.7, `assemble_chart`).

Generuje je `scripts/grafy_casove_rady/vega_grafy.py` (umělá data `data.py`, vše znovu `run.sh`):
vzory sem, PDF do `thesis/obrazky-figures/vizualizace-*.pdf` (vzor `dve-osy` jen jako vzor).

## Jak vzor použít

Vzor je specifikace Vega-Lite **bez dat a bez stylu**:

- data jsou pojmenovaná (`"data": {"name": "rada"}`); seznam jmen a sloupců s typy je v `usermeta.data`;
- při vykreslení se doplní top-level `"datasets": {"rada": [ {...}, ... ]}` (záznamy z výsledku dotazu,
  datum jako ISO text, chybějící hodnota jako `null`);
- styl (písmo, velikost textu, mřížka) přidává až vykreslení: pro práci `styl()` ve skriptu
  (Latin Modern, 8 pt, česká lokalizace přes `format_locale` / `time_format_locale` ve vl-convert),
  v platformě vlastní téma UI.

Vzory **nepoužívají transformace** (`aggregate`, `bin`, `timeUnit`, `calculate` …), takže projdou
pravidlem validátoru „žádné výpočty v grafu“. Co je potřeba spočítat, počítá předem kód
(v agentovi engine). `labelExpr` se používá jen na popisky os (české zkratky měsíců a dnů).

Některé hodnoty jsou ve vzoru zapečené z ukázkových dat a šablona je musí spočítat z výsledku:
doména pásem u horizontového grafu, poloměr spirály, pozice měsíců u cyklického grafu
a týdny začátků měsíců u kalendářních mřížek.

Popisky jsou česky kvůli práci. Platforma odpovídá anglicky, takže titulky a názvy os
v šablonách agenta vezme ze sémantické vrstvy.

## Přehled

| Vzor | Data (jméno: sloupce) | Co spočítat předem | Využití v agentovi |
|---|---|---|---|
| `carovy` | `rada`: datum, hodnota; `mezery`: od, do; `odlehle`: datum, hodnota | souvislé úseky bez dat; odlehlé body | šablona anomálie: čára + pás očekávaného rozsahu z enginu; mezery v datech nespojovat |
| `horizontovy` | `pasma`: datum, rada, pasmo, y | rozklad hodnot na pásma (`data.horizontove_pasma`) | srovnání mnoha řad (např. úlů nebo lokalit) na malé ploše |
| `gantt` | `intervaly`: uloha, od, do; `okamziky`: uloha, datum, nazev | — | období a události z kontextu (kvetení, zásahy) |
| `cyklicky` | `pozice`: hodnota, rok, mesic, x; `prumery`: mesic, hodnota, x0, x1 | pozice bodů, průměr měsíce (`data.cyklicky`) | srovnání let po měsících (scénář srovnání) |
| `sezonni` | `obdobi`: hodnota, rok, mesic | měsíční průměry | srovnání sezón mezi roky |
| `kalendarni` | `profily`: hodina, shluk, hodnota; `dny`: datum, shluk, den, tyden | shlukování denních průběhů (`data.shluky_dnu`) | hledání neobvyklých dnů |
| `dlazdicova` | `mrizka`: datum, hodnota, den, tyden | den v týdnu a týden (`data.kalendar_mrizka`) | šablona denního cyklu; v agentovi den × hodina |
| `spiralovy` | `spirala_28`, `spirala_24`: datum, pocet, x, y, cyklus | souřadnice spirály podle délky cyklu (`data.spirala`) | průzkum periody; spíš ilustrace do práce než šablona |
| `dve-osy` | `rady`: datum, teplota, srazky | — | řada z úlu a kontext: varianta „grafy pod sebou“; varianta se dvěma osami Y je příklad toho, co validátor nahradí |

Teorie k jednotlivým grafům: práce, sekce 3.1 (tabulka `tab:vizualizace-pristupy`, Aigner kap. 7;
sezónní grafy Hyndman §2.4–2.5; dvě osy Y Knaflic C1).
