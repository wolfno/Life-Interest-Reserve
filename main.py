"""
Einfluss des Rechnungszinses auf die Deckungsrückstellung
einer Risikolebensversicherung

Dieses Projekt veranschaulicht, wie unterschiedliche Rechnungszinssätze
die Nettoprämie und den Verlauf der prospektiven Netto-Deckungsrückstellung
einer Risikolebensversicherung beeinflussen.

Anhand eines Modellvertrags mit Eintrittsalter 40 Jahre, einer Laufzeit
von 30 Jahren und einer Versicherungssumme von 100.000 EUR werden
Rechnungszinssätze miteinander verglichen. Die Berechnungen basieren auf
der Sterbetafel DAV 2008 T und erfolgen nach dem Äquivalenzprinzip. Für
jeden Rechnungszinssatz werden die Nettoprämie und die jährliche
prospektive Netto-Deckungsrückstellung neu berechnet.

Ausgabe:
  1. Tabelle: Nettoprämie und höchste DR für verschiedene Zinssätze
  2. Tabelle: Deckungsrückstellung V_k(i) zu ausgewählten
     Versicherungsjahren k für die Zinssätze in TABLE_RATES
  3. Plot: DR-Verläufe V_k für verschiedene Zinssätze
  4. Plot: höchste DR über die Laufzeit für versch. Zinssätze

Ergebnis:
Ein niedrigerer Rechnungszins führt zu einer höheren Nettoprämie, da
zukünftige Versicherungsleistungen weniger stark abgezinst werden. In den
frühen und mittleren Versicherungsjahren führt dies auch zu einer höheren
DR. Gegen Ende der Laufzeit kehrt sich der Zusammenhang um: Die Kurven
der DR-Verläufe schneiden sich, und dort ist die DR bei höherem
Rechnungszins etwas größer (siehe Tabelle 2). Die höchste DR über die
Laufzeit sinkt dennoch mit steigendem Rechnungszins (siehe Plot 4).
"""


import csv
import numpy as np
import matplotlib.pyplot as plt



# ------------------------------- Parameter ----------------------------------

MORTALITY_CSV = "dav2008t.csv"

X0 = 40
N_TERM = 30
SUM_INS = 100_000

# Rechnungszinssätze für Tabelle 1 und den Verlaufsplot (aufsteigend)
INTEREST_RATES = [0.0025, 0.01, 0.035]

# Rechnungszinssätze i und Jahre k für Tabelle 2
TABLE_RATES = [0.0025, 0.01, 0.02, 0.035]
TABLE_YEARS = [10, 20, 25, 27, 29]

# Rechnungszinssätze für den Plot der höchsten DR: 0,5 % bis 5 % in 0,5-pp-Schritten
MAX_DR_RATES = np.round(np.arange(0.005, 0.050001, 0.005), 4)


# -----------------------------------------------------------------------------
# 1. Sterbetafel laden
# -----------------------------------------------------------------------------

def load_table(path: str) -> tuple[np.ndarray, np.ndarray]:
    """Liest Alter und Sterbewahrscheinlichkeiten qx aus einer CSV-Datei."""

    ages, qxs = [], []

    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.reader(fh, delimiter=",")

        for row in reader:
            if not row:
                continue

            try:
                age = int(row[0])
                qx = float(row[1])
            except (ValueError, IndexError):
                continue

            ages.append(age)
            qxs.append(qx)

    ages = np.asarray(ages)
    qxs = np.asarray(qxs)

    if len(ages) == 0:
        raise ValueError("Keine gültigen Sterbetafelwerte gefunden.")

    order = np.argsort(ages)

    ages = ages[order]
    qxs = qxs[order]

    if ages[0] != 0 or np.any(np.diff(ages) != 1):
        raise ValueError(
            "Die Sterbetafel muss bei Alter 0 beginnen und lückenlos sein."
        )

    if np.any((qxs < 0) | (qxs > 1)):
        raise ValueError(
            "Sterbewahrscheinlichkeiten müssen zwischen 0 und 1 liegen."
        )

    return ages, qxs


# -----------------------------------------------------------------------------
# 2. Versicherungsmathematische Rechnungsgrundlagen
# -----------------------------------------------------------------------------

class Basis:
    """
    Stellt die versicherungsmathematischen Rechnungsgrundlagen
    für die Berechnung der Nettoprämie und Deckungsrückstellung
    einer Risikolebensversicherung bereit.

    Enthalten sind:
    - Sterbewahrscheinlichkeiten qx
    - Überlebenswahrscheinlichkeiten px
    - Rechnungszins i und Diskontierungsfaktor v
    - Kumulative Überlebenswahrscheinlichkeiten
    """

    def __init__(self,
                 ages: np.ndarray,
                 qx: np.ndarray,
                 i: float):

        self.ages = ages
        self.qx = qx

        # Diskontierungsfaktor
        self.v = 1.0 / (1.0 + i)

        # Einjährige Überlebenswahrscheinlichkeit
        self.px = 1.0 - qx

        # Kumulative Überlebenswahrscheinlichkeiten ab Alter 0
        self.survival_prefix = np.concatenate(
            [[1.0], np.cumprod(self.px)]
        )

    def q(self, age: int) -> float:
        """Liefert die Sterbewahrscheinlichkeit qx für ein bestimmtes Alter."""

        if age < 0 or age >= len(self.qx):
            raise ValueError(
                f"Alter {age} nicht in der Sterbetafel vorhanden."
            )

        return float(self.qx[age])

    def kpx_at(self, age: int, k: int) -> float:
        """
        Wahrscheinlichkeit, dass eine Person im Alter age
        noch mindestens k weitere Jahre überlebt.
        """

        if k < 0 or age < 0 or age + k >= len(self.survival_prefix):
            raise ValueError(
                "Ungültige Überlebensdauer oder fehlende Sterbetafelwerte."
            )

        return float(
            self.survival_prefix[age + k]
            / self.survival_prefix[age]
        )


# -----------------------------------------------------------------------------
# 3. Barwert der Prämienzahlungen
# -----------------------------------------------------------------------------

def annuity(b: Basis, age: int, n: int) -> float:
    """
    Barwert einer n-jährigen vorschüssigen Beitragszahlung.
    Die Beitragszahlung erfolgt nur bei Überleben.
    """

    ks = np.arange(n)

    surv = np.array([
        b.kpx_at(age, k) for k in ks
    ])

    # Skalarprodukt aus Diskontierungsfaktoren und
    # Überlebenswahrscheinlichkeiten
    # sum_k (v^k * kpx)
    return float(np.dot(b.v ** ks, surv))


# -----------------------------------------------------------------------------
# 4. Barwert der Versicherungsleistungen
# -----------------------------------------------------------------------------

def insurance(b: Basis, age: int, n: int, S: float) -> float:
    """
    Barwert der Todesfallleistungen einer Risikolebensversicherung.
    Die Auszahlung erfolgt am Ende des Todesfalljahres.
    """

    ks = np.arange(n)

    surv = np.array([
        b.kpx_at(age, k) for k in ks
    ])

    qks = np.array([
        b.q(age + k) for k in ks
    ])

    return S * float(
        np.sum(b.v ** (ks + 1) * surv * qks)
    )


# -----------------------------------------------------------------------------
# 5. Nettoprämie und Deckungsrückstellung für einen Rechnungszins
# -----------------------------------------------------------------------------

def rate_key(rate: float) -> float:
    """Einheitlicher Dictionary-Schlüssel für einen Zinssatz (Rundung)."""
    return round(float(rate), 6)


def premium_and_reserve(
            ages: np.ndarray,
            qx: np.ndarray,
            interest_rate: float) -> tuple[float, np.ndarray]:
    """
    Berechnet für einen Rechnungszins die Nettoprämie (Äquivalenzprinzip)
    und den Verlauf der prospektiven Netto-Deckungsrückstellung V_0, ..., V_n.
    """

    b = Basis(ages, qx, interest_rate)

    # Nettoprämie nach dem Äquivalenzprinzip
    a_xn = annuity(b, X0, N_TERM)
    A_xn = insurance(b, X0, N_TERM, SUM_INS)

    P = A_xn / a_xn

    # Prospektive Netto-Deckungsrückstellung
    V = np.empty(N_TERM + 1)

    for k in range(N_TERM + 1):
        rest = N_TERM - k
        if rest == 0:
            V[k] = 0.0
        else:
            V[k] = (
                insurance(b, X0 + k, rest, SUM_INS)
                - P * annuity(b, X0 + k, rest)
            )
    return P, V


# -----------------------------------------------------------------------------
# 6. Ergebnisausgabe
# -----------------------------------------------------------------------------

def print_summary(premiums: dict, reserves: dict) -> None:
    """Tabelle 1: Nettoprämie und höchste DR für INTEREST_RATES."""

    print(
        "Nettoprämie und maximale Deckungsrückstellung "
        "zu ausgewählten Zinssätzen\n"
    )
    print(
        f"{'Zins':>7} "
        f"{'Nettoprämie':>19} "
        f"{'Max. DR':>16} "
        f"{'Jahr':>10}"
    )

    for rate in INTEREST_RATES:

        key = rate_key(rate)
        V = reserves[key]

        print(
            f"{rate:>7.2%} "
            f"{premiums[key]:>15,.2f} EUR "
            f"{V.max():>15,.2f} EUR "
            f"{V.argmax():>7}"
        )


def print_reserve_table(reserves: dict) -> None:
    """Tabelle 2: DR V_k(i) für TABLE_YEARS (Zeilen) und TABLE_RATES (Spalten)."""

    print("\n\n")
    print("Netto-Deckungsrückstellung V_k(i) zu ausgewählten Jahren\n")
    print(
        f"{'k':>4} "
        + " ".join(f"{rate:>13.2%}" for rate in TABLE_RATES)
    )

    for k in TABLE_YEARS:
        print(
            f"{k:>4} "
            + " ".join(
                f"{reserves[rate_key(rate)][k]:>13,.2f}"
                for rate in TABLE_RATES
            )
        )
    print()


# -----------------------------------------------------------------------------
# 7. Grafische Darstellung
# -----------------------------------------------------------------------------


# Farben der DR-Verläufe
COLORS = {
    0.0025: "#27ae60",
    0.01: "#2980b9",
    0.035: "#e74c3c",
}

def plot_reserve_paths(reserves: dict) -> None:
    """Plot 3: DR-Verläufe V_k für INTEREST_RATES."""

    years = np.arange(N_TERM + 1)

    fig, ax = plt.subplots(figsize=(10, 6))

    for rate in INTEREST_RATES:

        ax.plot(
            years,
            reserves[rate_key(rate)],
            lw=2,
            color=COLORS[rate],
            label=f"Rechnungszins {rate:.2%}"
        )

    ax.axhline(0, color="grey", lw=0.8)
    ax.set_xlabel("Versicherungsjahr k")
    ax.set_ylabel("Netto-Deckungsrückstellung (EUR)")
    ax.set_title(
        "Einfluss des Rechnungszinses auf die "
        "Netto-Deckungsrückstellung"
    )
    ax.legend()
    ax.grid(alpha=0.3)

    fig.tight_layout()


def plot_max_reserve(reserves: dict) -> None:
    """Plot 4: höchste DR über die Laufzeit in Abhängigkeit vom Zins."""

    max_dr = np.array([reserves[rate_key(r)].max() for r in MAX_DR_RATES])
    max_dr_year = np.array([reserves[rate_key(r)].argmax() for r in MAX_DR_RATES])

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.plot(
        MAX_DR_RATES * 100,
        max_dr,
        lw=2,
        marker="o",
        color="#8e44ad"
    )

    # Jahr des Maximums an jedem Punkt vermerken
    for rate, m, yr in zip(MAX_DR_RATES, max_dr, max_dr_year):

        ax.annotate(
            f"k = {yr}",
            (rate * 100, m),
            textcoords="offset points",
            xytext=(0, 8),
            ha="center",
            fontsize=8
        )

    ax.set_xlabel("Rechnungszins (%)")
    ax.set_ylabel("Höchste Netto-Deckungsrückstellung (EUR)")
    ax.set_title(
        "Höchste Deckungsrückstellung über die Laufzeit "
        "in Abhängigkeit vom Rechnungszins"
    )
    ax.set_xticks(MAX_DR_RATES * 100)
    ax.grid(alpha=0.3)

    fig.tight_layout()


# -----------------------------------------------------------------------------
# 8. Hauptprogramm
# -----------------------------------------------------------------------------

def main():

    # Auf gültige Tabellenwerte überprüfen
    if any(not 0 <= k <= N_TERM for k in TABLE_YEARS):
        raise ValueError(f"TABLE_YEARS muss Werte zwischen 0 und {N_TERM} enthalten.")

    ages, qx = load_table(MORTALITY_CSV)

    # Alle benötigten Zinssätze genau einmal berechnen
    all_rates = sorted(
        {rate_key(r) for r in (*INTEREST_RATES, *MAX_DR_RATES, *TABLE_RATES)}
    )

    # Alle Prämienwerte und DR über die gesamte Laufzeit in Dictionarys speichern
    premiums, reserves = {}, {}

    # Berechne die Werte für verschiedene Zinssätze
    for rate in all_rates:
        premiums[rate], reserves[rate] = premium_and_reserve(ages, qx, rate)

    # Ausgabe
    print_summary(premiums, reserves)
    print_reserve_table(reserves)

    plot_reserve_paths(reserves)
    plot_max_reserve(reserves)

    plt.show()


if __name__ == "__main__":
    main()
