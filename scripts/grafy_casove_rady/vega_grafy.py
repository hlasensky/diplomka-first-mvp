"""Ilustrační grafy časových řad ve Vega-Lite (Altair) a jejich vzory.

Každý graf odkazuje na pojmenovaná data (alt.NamedData), takže z něj vzniknou dva výstupy:
- thesis/obrazky-figures/vizualizace-<nazev>.pdf: graf s daty a stylem pro práci
  (Latin Modern 8 pt, česká lokalizace; velikost na polovinu šířky textu),
- docs/vzory-grafu/<nazev>.vl.json: vzor bez dat a bez stylu; data se doplní
  do top-level "datasets" pod jménem z "usermeta.data" (tak je použije i agent).

Spuštění (z kořene repozitáře):
    uv run --with altair --with vl-convert-python python scripts/grafy_casove_rady/vega_grafy.py
"""

from __future__ import annotations

import json
from pathlib import Path

import altair as alt
import pandas as pd
import vl_convert as vlc

import data as D

KOREN = Path(__file__).resolve().parents[2]
OUT = KOREN / "thesis" / "obrazky-figures"
VZORY = KOREN / "docs" / "vzory-grafu"
LM_DIR = "/usr/share/texmf-dist/fonts/opentype/public/lm"
FONT = "Latin Modern Roman"
W, H = 165, 68  # plocha grafu v pt; celý graf vyjde zhruba na polovinu šířky textu
MODRA, ORANZOVA, CERVENA = "#4c78a8", "#f58518", "#d62728"
CZ_FORMAT = {"decimal": ",", "thousands": " ", "grouping": [3], "currency": ["", " Kč"]}
CZ_CAS = {
    "dateTime": "%A %e. %B %Y, %X", "date": "%-d. %-m. %Y", "time": "%H:%M:%S",
    "periods": ["dop.", "odp."],
    "days": ["neděle", "pondělí", "úterý", "středa", "čtvrtek", "pátek", "sobota"],
    "shortDays": ["ne", "po", "út", "st", "čt", "pá", "so"],
    "months": ["leden", "únor", "březen", "duben", "květen", "červen", "červenec",
               "srpen", "září", "říjen", "listopad", "prosinec"],
    "shortMonths": D.MESICE,
}

Data = dict[str, pd.DataFrame]


def nd(nazev: str) -> alt.NamedData:
    return alt.NamedData(name=nazev)


def styl(ch: alt.TopLevelMixin) -> alt.TopLevelMixin:
    """Styl pro tisk v práci. Vzory jsou bez stylu, platforma použije vlastní téma."""
    return (
        ch.configure(font=FONT)
        .configure_axis(labelFontSize=8, titleFontSize=8, titleFontWeight="normal",
                        gridColor="#e6e6e6", domainColor="#555", tickColor="#555",
                        labelColor="#222", titleColor="#222")
        .configure_legend(labelFontSize=8, titleFontSize=8, titleFontWeight="normal",
                          symbolSize=60, orient="right")
        .configure_header(labelFontSize=8, titleFontSize=8, labelFont=FONT, titleFont=FONT)
        .configure_title(fontSize=8, fontWeight="normal", anchor="start", font=FONT)
        .configure_view(stroke=None)
    )


def zaznamy(df: pd.DataFrame) -> list[dict]:
    """DataFrame -> záznamy pro Vega (datum jako ISO text, NaN jako null)."""
    return json.loads(df.to_json(orient="records", date_format="iso"))


def sloupce(df: pd.DataFrame) -> dict[str, str]:
    typy = {"datetime64": "temporal", "float": "quantitative", "int": "quantitative"}
    return {c: next((v for k, v in typy.items() if str(t).startswith(k)), "nominal") for c, t in df.dtypes.items()}


def uloz(nazev: str, ch: alt.TopLevelMixin, data: Data, popis: str, do_prace: bool = True) -> None:
    vzor = ch.to_dict(validate=False)
    vzor.pop("config", None)  # jen výchozí velikost pohledu z Altairu
    vzor = {"$schema": vzor.pop("$schema"), "description": popis,
            "usermeta": {"data": {k: {"columns": sloupce(v)} for k, v in data.items()}}, **vzor}
    (VZORY / f"{nazev}.vl.json").write_text(json.dumps(vzor, ensure_ascii=False, indent=1) + "\n")

    if not do_prace:
        print("vzor:", nazev)
        return
    spec = styl(ch).to_dict(validate=False)
    spec["datasets"] = {k: zaznamy(v) for k, v in data.items()}
    pdf = vlc.vegalite_to_pdf(spec, format_locale=CZ_FORMAT, time_format_locale=CZ_CAS)
    (OUT / f"vizualizace-{nazev}.pdf").write_bytes(pdf)
    print("vega:", nazev)


def mesicni_osa(krok: int = 2, **kw) -> alt.Axis:
    return alt.Axis(format="%b", labelAngle=0, title=None, tickCount={"interval": "month", "step": krok}, **kw)


def carovy() -> tuple[alt.LayerChart, Data]:
    d = D.denni_rok()
    data = {
        "rada": d,
        "mezery": pd.DataFrame({"od": [D.MEZERA[0]], "do": [D.MEZERA[1]]}),
        "odlehle": d[d["datum"] == D.ODLEHLY_DEN],
    }
    mezera = alt.Chart(nd("mezery")).mark_rect(color="#eeeeee").encode(x="od:T", x2="do:T")
    mezera_txt = alt.Chart(nd("mezery")).mark_text(
        text="chybí data", align="left", dx=3, dy=6, fontSize=7, color="#777", baseline="top").encode(
        x="do:T", y=alt.value(0))
    cara = alt.Chart(nd("rada")).mark_line(strokeWidth=1, color=MODRA).encode(
        x=alt.X("datum:T", axis=mesicni_osa()),
        y=alt.Y("hodnota:Q", title="hodnota", scale=alt.Scale(zero=False)))
    bod = alt.Chart(nd("odlehle")).mark_point(color=CERVENA, size=40, strokeWidth=1.2).encode(
        x="datum:T", y="hodnota:Q")
    return alt.layer(mezera, mezera_txt, cara, bod).properties(width=W, height=H), data


def horizontovy() -> tuple[alt.FacetChart, Data]:
    p, vyska = D.horizontove_pasma()
    barvy = alt.Scale(domain=["+1", "+2", "−1", "−2"], range=["#9ecae1", "#2171b5", "#fdae6b", "#d94801"])
    ch = alt.Chart(nd("pasma")).mark_area(interpolate="monotone").encode(
        x=alt.X("datum:T", axis=mesicni_osa(krok=3)),
        y=alt.Y("y:Q", stack=None, axis=None, scale=alt.Scale(domain=[0, vyska])),
        color=alt.Color("pasmo:N", scale=barvy, title="pásmo"),
    ).properties(width=W - 60, height=8).facet(
        row=alt.Row("rada:N", title=None, header=alt.Header(labelAngle=0, labelAlign="right", labelPadding=4)),
        spacing=2)
    return ch, {"pasma": p}


def gantt() -> tuple[alt.LayerChart, Data]:
    u, m = D.gantt()
    y = alt.Y("uloha:N", sort=D.PORADI_ULOH, title=None, axis=alt.Axis(ticks=False, domain=False))
    pruhy = alt.Chart(nd("intervaly")).mark_bar(height=9, color=MODRA, cornerRadius=1).encode(
        x=alt.X("od:T", axis=mesicni_osa(grid=True)), x2="do:T", y=y)
    body = alt.Chart(nd("okamziky")).mark_point(shape="diamond", filled=True, size=55, color=ORANZOVA,
                                                opacity=1).encode(x="datum:T", y=y)
    popisky = alt.Chart(nd("okamziky")).mark_text(dy=-9, fontSize=7, color="#444").encode(
        x="datum:T", y=y, text="nazev:N")
    return alt.layer(pruhy, body, popisky).properties(width=W - 25, height=H), {"intervaly": u, "okamziky": m}


def cyklicky() -> tuple[alt.LayerChart, Data]:
    m, prumer, krok = D.cyklicky()
    n = m["rok"].nunique()
    stred = (n - 1) / 2
    mesice = json.dumps(D.MESICE, ensure_ascii=False)
    osa = alt.Axis(values=[i * krok + stred for i in range(0, 12, 2)],
                   labelExpr=f"{mesice}[round((datum.value - {stred}) / {krok})]",
                   title=None, grid=False, labelAngle=0, ticks=False, labelOverlap=False)
    cary = alt.Chart(nd("pozice")).mark_line(strokeWidth=1, color=MODRA,
                                             point=alt.OverlayMarkDef(size=6, color=MODRA)).encode(
        x=alt.X("x:Q", axis=osa, scale=alt.Scale(domain=[-1, 12 * krok - 2], nice=False)),
        y=alt.Y("hodnota:Q", title="hodnota"), detail="mesic:N")
    prumery = alt.Chart(nd("prumery")).mark_rule(color=ORANZOVA, strokeWidth=1.2).encode(
        x=alt.X("x0:Q", axis=osa), x2="x1:Q", y="hodnota:Q")
    return alt.layer(prumery, cary).properties(width=W, height=H), {"pozice": m, "prumery": prumer}


def sezonni() -> tuple[alt.Chart, Data]:
    mesice = json.dumps(D.MESICE, ensure_ascii=False)
    osa = alt.Axis(values=list(range(1, 13)), labelExpr=f"{mesice}[datum.value - 1]", title=None, labelAngle=0)
    ch = alt.Chart(nd("obdobi")).mark_line(strokeWidth=1).encode(
        x=alt.X("mesic:Q", axis=osa, scale=alt.Scale(domain=[1, 12], nice=False)),
        y=alt.Y("hodnota:Q", title="hodnota"),
        color=alt.Color("rok:O", scale=alt.Scale(scheme="viridis"), title="rok"),
    ).properties(width=W - 45, height=H)
    return ch, {"obdobi": D.mesicni()}


def kalendar_osy(d: pd.DataFrame) -> tuple[alt.X, alt.Y]:
    """Sloupce = týdny; popisek měsíce u týdne, ve kterém měsíc začíná."""
    prvni = d[d["datum"].dt.day == 1]
    popisky = {int(t): D.MESICE[mm - 1] for t, mm in zip(prvni["tyden"], prvni["datum"].dt.month)}
    x = alt.X("tyden:O", title=None, axis=alt.Axis(
        values=list(popisky), labelExpr=f"{json.dumps(popisky, ensure_ascii=False)}[datum.value]",
        labelAngle=0, ticks=False, domain=False, labelFontSize=7))
    dny = json.dumps(D.DNY, ensure_ascii=False)
    y = alt.Y("den:O", title=None, axis=alt.Axis(labelExpr=f"{dny}[datum.value]", ticks=False, domain=False,
                                                 labelFontSize=7))
    return x, y


def kalendarni() -> tuple[alt.HConcatChart, Data]:
    dny, profily = D.shluky_dnu()
    dny["shluk"] = dny["shluk"].fillna("bez dat")
    barvy = alt.Scale(domain=["pracovní den", "volný den", "bez dat"], range=[MODRA, ORANZOVA, "#e0e0e0"])
    legenda = alt.Legend(orient="right")
    prof = alt.Chart(nd("profily")).mark_line(strokeWidth=1.2).encode(
        x=alt.X("hodina:Q", title="hodina", scale=alt.Scale(domain=[0, 23], nice=False),
                axis=alt.Axis(values=[0, 6, 12, 18])),
        y=alt.Y("hodnota:Q", title="odchylka"),
        color=alt.Color("shluk:N", scale=barvy, title=None, legend=legenda),
    ).properties(width=60, height=52, title="průměrné průběhy")
    x, y = kalendar_osy(dny)
    kal = alt.Chart(nd("dny")).mark_rect(stroke="white", strokeWidth=0.6).encode(
        x=x, y=y, color=alt.Color("shluk:N", scale=barvy, title=None, legend=legenda),
    ).properties(width=230, height=52, title=f"kalendář {D.ROK}")
    return alt.hconcat(prof, kal, spacing=12), {"profily": profily, "dny": dny}


def dlazdicova() -> tuple[alt.Chart, Data]:
    d = D.kalendar_mrizka(D.denni_rok()).dropna()
    x, y = kalendar_osy(d)
    ch = alt.Chart(nd("mrizka")).mark_rect(stroke="white", strokeWidth=0.4).encode(
        x=x, y=y, color=alt.Color("hodnota:Q", scale=alt.Scale(scheme="viridis"), title="hodnota",
                                  legend=alt.Legend(gradientLength=50, gradientThickness=8)),
    ).properties(width=300, height=52)
    return ch, {"mrizka": d}


def spiralovy() -> tuple[alt.HConcatChart, Data]:
    r = 1 + len(D.pripady()) / 24 + 0.3
    barva = alt.Color("pocet:Q", scale=alt.Scale(scheme="viridis"), title="počet",
                      legend=alt.Legend(gradientLength=50, gradientThickness=8))
    sc = alt.Scale(domain=[-r, r], nice=False)

    def jedna(delka: int) -> alt.Chart:
        return alt.Chart(nd(f"spirala_{delka}")).mark_circle(size=7, opacity=1).encode(
            x=alt.X("x:Q", axis=None, scale=sc), y=alt.Y("y:Q", axis=None, scale=sc), color=barva,
        ).properties(width=76, height=76, title=f"délka cyklu {delka} dní")

    ch = alt.hconcat(jedna(28), jedna(24), spacing=8).resolve_scale(color="shared")
    return ch, {"spirala_28": D.spirala(28), "spirala_24": D.spirala(24)}


def dve_osy() -> tuple[alt.HConcatChart, Data]:
    x = alt.X("datum:T", axis=alt.Axis(format="%-d. %-m.", labelAngle=0, tickCount=4, title=None))
    teplota = alt.Chart(nd("rady")).mark_line(strokeWidth=1, color=MODRA).encode(
        x=x, y=alt.Y("teplota:Q", title="teplota (°C)", scale=alt.Scale(zero=False),
                     axis=alt.Axis(titleColor=MODRA)))
    srazky = alt.Chart(nd("rady")).mark_bar(color=ORANZOVA, opacity=0.8, width=1.2).encode(
        x=x, y=alt.Y("srazky:Q", title="srážky (mm)", axis=alt.Axis(orient="right", titleColor=ORANZOVA)))
    spolecny = alt.layer(srazky, teplota).resolve_scale(y="independent").properties(
        width=100, height=H, title="dvě osy Y")
    t2 = teplota.encode(y=alt.Y("teplota:Q", title="teplota (°C)", scale=alt.Scale(zero=False)),
                        x=alt.X("datum:T", axis=alt.Axis(labels=False, ticks=False, title=None))).properties(
        width=100, height=H / 2 - 5, title="grafy pod sebou")
    s2 = srazky.encode(y=alt.Y("srazky:Q", title="srážky (mm)")).properties(width=100, height=H / 2 - 5)
    return alt.hconcat(spolecny, alt.vconcat(t2, s2, spacing=4), spacing=30), {"rady": D.dve_veliciny()}


GRAFY = {
    "carovy": (carovy, "Čárový graf: průběh v čase, mezera v datech (pás bez čáry) a zvýrazněná odlehlá hodnota."),
    "horizontovy": (horizontovy, "Horizontový graf: srovnání mnoha řad na malé ploše; pásma spočítaná předem."),
    "gantt": (gantt, "Ganttův diagram: intervaly (od, do) a okamžiky (milníky) po řádcích."),
    "cyklicky": (cyklicky, "Cyklický graf / graf sezónních podřad: vývoj napříč roky pro každý měsíc a průměr měsíce."),
    "sezonni": (sezonni, "Sezónní graf: každé období (rok) jako čára nad polohou v cyklu (měsíc)."),
    "kalendarni": (kalendarni, "Kalendářní zobrazení: průměrné průběhy shluků dnů a kalendář obarvený podle shluku."),
    "dlazdicova": (dlazdicova, "Dlaždicová mapa: hodnota dne v mřížce den v týdnu × týden, hodnotu nese barva."),
    "spiralovy": (spiralovy, "Spirálový graf: stejná data při dvou délkách cyklu; souřadnice spirály spočítané předem."),
    "dve-osy": (dve_osy, "Dvě veličiny s různými jednotkami: dvě osy Y (nevhodné) vs. grafy pod sebou se sdílenou osou X."),
}
JEN_VZOR = {"dve-osy"}  # v obrázku v práci není (nevejde se do poloviny šířky textu)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    VZORY.mkdir(parents=True, exist_ok=True)
    alt.data_transformers.disable_max_rows()
    vlc.register_font_directory(LM_DIR)
    for nazev, (f, popis) in GRAFY.items():
        ch, data = f()
        uloz(nazev, ch, data, popis, do_prace=nazev not in JEN_VZOR)
