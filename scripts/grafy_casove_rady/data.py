"""Umělá data pro ilustrační grafy časových řad (kap. 3, tabulka přístupů).

Grafy do práce i vzory pro agenta (vega_grafy.py) berou data odsud.
Data jsou obecná, ne z úlů: hodinová řada s trendem, roční a denní
sezónností, pracovními/volnými dny, mezerou a odlehlým dnem.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

SEED = 7
ROK = 2023  # rok pro grafy jednoho roku
MESICE = ["led", "úno", "bře", "dub", "kvě", "čvn", "čvc", "srp", "zář", "říj", "lis", "pro"]
DNY = ["po", "út", "st", "čt", "pá", "so", "ne"]

SVATKY = pd.to_datetime([
    f"{ROK}-01-01", f"{ROK}-04-07", f"{ROK}-04-10", f"{ROK}-05-01", f"{ROK}-05-08",
    f"{ROK}-07-05", f"{ROK}-07-06", f"{ROK}-09-28", f"{ROK}-11-17",
    f"{ROK}-12-25", f"{ROK}-12-26",
])
MEZERA = (pd.Timestamp(f"{ROK}-03-10"), pd.Timestamp(f"{ROK}-03-20"))
ODLEHLY_DEN = pd.Timestamp(f"{ROK}-08-15")


def hodinova() -> pd.DataFrame:
    """Hodinová řada 2019--2024: trend + roční + denní cyklus + pracovní doba."""
    rng = np.random.default_rng(SEED)
    cas = pd.date_range("2019-01-01", "2024-12-31 23:00", freq="h")
    dny = (cas - cas[0]) / pd.Timedelta(days=1)
    rocni = -8 * np.cos(2 * np.pi * (cas.dayofyear - 15) / 365.25)
    trend = 0.0015 * np.asarray(dny)
    denni = 3 * np.sin(2 * np.pi * (cas.hour - 9) / 24)
    datum = cas.normalize()
    pracovni = (cas.dayofweek < 5) & ~datum.isin(SVATKY)
    pracovni_doba = np.where(pracovni & (cas.hour >= 8) & (cas.hour < 17), 2.5, 0.0)
    hodnota = 15 + trend + rocni + denni + pracovni_doba + rng.normal(0, 0.8, len(cas))
    df = pd.DataFrame({"cas": cas, "hodnota": hodnota})
    df.loc[datum == ODLEHLY_DEN, "hodnota"] += 7
    df.loc[(datum >= MEZERA[0]) & (datum <= MEZERA[1]), "hodnota"] = np.nan
    return df


def denni() -> pd.DataFrame:
    """Denní průměry; dny v mezeře zůstanou NaN."""
    h = hodinova()
    d = h.set_index("cas")["hodnota"].resample("D").mean().reset_index()
    d.columns = ["datum", "hodnota"]
    return d


def denni_rok() -> pd.DataFrame:
    d = denni()
    return d[d["datum"].dt.year == ROK].reset_index(drop=True)


def mesicni() -> pd.DataFrame:
    """Měsíční průměry po letech (sezónní graf, graf sezónních podřad)."""
    d = denni()
    m = d.set_index("datum")["hodnota"].resample("MS").mean().reset_index()
    m["rok"] = m["datum"].dt.year
    m["mesic"] = m["datum"].dt.month
    return m


def cyklicky() -> tuple[pd.DataFrame, pd.DataFrame, int]:
    """Měsíční hodnoty rozložené po měsících: x = pozice měsíce + pořadí roku."""
    m = mesicni()
    roky = sorted(m["rok"].unique())
    krok = len(roky) + 2  # mezera mezi měsíci
    m["x"] = (m["mesic"] - 1) * krok + m["rok"].map({r: i for i, r in enumerate(roky)})
    prumer = m.groupby("mesic", as_index=False)["hodnota"].mean()
    prumer["x0"] = (prumer["mesic"] - 1) * krok
    prumer["x1"] = prumer["x0"] + len(roky) - 1
    return m, prumer, krok


def horizontove() -> pd.DataFrame:
    """Šest řad s odchylkami kolem nuly (jeden rok, denně)."""
    rng = np.random.default_rng(SEED + 1)
    datum = pd.date_range(f"{ROK}-01-01", f"{ROK}-12-31", freq="D")
    t = np.arange(len(datum))
    radky = []
    for k in range(6):
        sum_ = np.cumsum(rng.normal(0, 0.35, len(t)))
        sum_ -= np.linspace(sum_[0], sum_[-1], len(t))
        v = 2.2 * np.sin(2 * np.pi * (t - 40 * k) / 365) + sum_
        radky.append(pd.DataFrame({"datum": datum, "rada": f"řada {k + 1}", "hodnota": v}))
    return pd.concat(radky, ignore_index=True)


def horizontove_pasma(pasem: int = 2) -> tuple[pd.DataFrame, float]:
    """Rozklad na pásma: kladné i záporné hodnoty (zrcadlené) ve vrstvách."""
    h = horizontove()
    vyska = h["hodnota"].abs().max() / pasem
    radky = []
    for znak, nazev in [(1, "+"), (-1, "−")]:
        for b in range(pasem):
            v = np.clip(znak * h["hodnota"] - b * vyska, 0, vyska)
            radky.append(h.assign(pasmo=f"{nazev}{b + 1}", y=v.values))
    return pd.concat(radky, ignore_index=True), vyska


def gantt() -> tuple[pd.DataFrame, pd.DataFrame]:
    ulohy = pd.DataFrame([
        ("příprava", "01-05", "02-20"),
        ("instalace", "02-15", "03-31"),
        ("měření", "04-01", "10-31"),
        ("údržba", "06-10", "06-24"),
        ("údržba", "09-01", "09-12"),
        ("vyhodnocení", "10-15", "12-15"),
    ], columns=["uloha", "od", "do"])
    ulohy["od"] = pd.to_datetime(f"{ROK}-" + ulohy["od"])
    ulohy["do"] = pd.to_datetime(f"{ROK}-" + ulohy["do"])
    milniky = pd.DataFrame([
        ("měření", f"{ROK}-07-01", "kontrola"),
        ("vyhodnocení", f"{ROK}-12-20", "zpráva"),
    ], columns=["uloha", "datum", "nazev"])
    milniky["datum"] = pd.to_datetime(milniky["datum"])
    return ulohy, milniky


PORADI_ULOH = ["příprava", "instalace", "měření", "údržba", "vyhodnocení"]


def kalendar_mrizka(d: pd.DataFrame) -> pd.DataFrame:
    """Přidá den v týdnu (řádek) a týden v roce (sloupec)."""
    d = d.copy()
    d["den"] = d["datum"].dt.dayofweek
    zacatek = d["datum"].min() - pd.Timedelta(days=int(d["datum"].min().dayofweek))
    d["tyden"] = ((d["datum"] - zacatek).dt.days // 7).astype(int)
    return d


def shluky_dnu(k: int = 2, iteraci: int = 20) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Shlukování denních průběhů (k-means nad tvarem dne bez průměru dne)."""
    h = hodinova()
    h = h[h["cas"].dt.year == ROK].dropna()
    h["datum"] = h["cas"].dt.normalize()
    h["hodina"] = h["cas"].dt.hour
    p = h.pivot_table(index="datum", columns="hodina", values="hodnota").dropna()
    tvar = p.sub(p.mean(axis=1), axis=0).to_numpy()
    # deterministická inicializace: první pondělí a první neděle v roce
    idx = [int(np.argmax(p.index.dayofweek == 0)), int(np.argmax(p.index.dayofweek == 6))][:k]
    centra = tvar[idx]
    for _ in range(iteraci):
        stitky = np.argmin(((tvar[:, None, :] - centra[None]) ** 2).sum(axis=2), axis=1)
        centra = np.stack([tvar[stitky == j].mean(axis=0) for j in range(k)])
    # pojmenování: shluk s vyšší hodnotou v pracovní době = pracovní den
    prac = int(np.argmax(centra[:, 8:17].mean(axis=1)))
    nazvy = {prac: "pracovní den", 1 - prac: "volný den"}
    dny = pd.DataFrame({"datum": p.index, "shluk": [nazvy[s] for s in stitky]})
    profily = pd.DataFrame([
        {"hodina": hod, "shluk": nazvy[j], "hodnota": centra[j, hod]}
        for j in range(k) for hod in range(24)
    ])
    vse = pd.DataFrame({"datum": pd.date_range(f"{ROK}-01-01", f"{ROK}-12-31", freq="D")})
    dny = vse.merge(dny, on="datum", how="left")
    return kalendar_mrizka(dny), profily


def pripady() -> pd.DataFrame:
    """Denní počty s týdenním vzorem (o víkendu méně), pro spirálový graf."""
    rng = np.random.default_rng(SEED + 2)
    datum = pd.date_range(f"{ROK}-01-02", periods=7 * 32, freq="D")
    tyden = np.where(datum.dayofweek < 5, 1.0, 0.15)
    sezona = 1 + 0.1 * np.cos(2 * np.pi * np.arange(len(datum)) / len(datum))
    pocet = rng.poisson(40 * tyden * sezona)
    return pd.DataFrame({"datum": datum, "pocet": pocet})


def spirala(delka_cyklu: int) -> pd.DataFrame:
    p = pripady()
    i = np.arange(len(p))
    theta = 2 * np.pi * i / delka_cyklu
    r = 1 + i / delka_cyklu
    return p.assign(x=r * np.sin(theta), y=r * np.cos(theta), cyklus=f"délka cyklu {delka_cyklu} dní")


def dve_veliciny() -> pd.DataFrame:
    """Teplota a srážky za čtvrtletí (různé jednotky)."""
    rng = np.random.default_rng(SEED + 3)
    d = denni_rok()
    d = d[(d["datum"] >= f"{ROK}-04-01") & (d["datum"] <= f"{ROK}-06-30")].copy()
    d["teplota"] = d["hodnota"].interpolate()
    prsi = rng.random(len(d)) < 0.35
    d["srazky"] = np.where(prsi, rng.gamma(1.5, 4, len(d)), 0.0).round(1)
    return d[["datum", "teplota", "srazky"]].reset_index(drop=True)
