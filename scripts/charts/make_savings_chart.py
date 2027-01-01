# -*- coding: utf-8 -*-
"""Savings-needed chart for the purchase-costs guides (ES/EN).

Example: €200,000 resale home in Andalucía bought with an 80 % mortgage, not as a
main residence, so the general ITP rate applies (art. 41 Ley 5/2021: 6.75 % from
1 January 2027). Notary/registry/agency/valuation follow src/utils/purchase-costs.ts.
Output: public/img/{ahorro-necesario-comprar-casa,savings-needed-buy-home-spain}-2027.*
Usage: python3 scripts/charts/make_savings_chart.py
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image

PRICE = 200000
ITP_RATE = 6.75
ITP = round(PRICE * ITP_RATE / 100)
DEPOSIT = PRICE * 20 // 100
# purchase-costs.ts: notary 780, registry 330, agency 350, appraisal 400 → 1,860 ≈ 1,900
OTHER = 1900
TOTAL = DEPOSIT + ITP + OTHER
SHARE = round((ITP + OTHER) / PRICE * 100)

INK, INK2, MUTED, SURFACE, RULE = "#0b0b0b", "#52514e", "#898781", "#fcfcfb", "#e1e0d9"
BLUE, ORANGE, GREEN = "#2a78d6", "#eb6834", "#1fae7b"
OUT = Path(__file__).resolve().parents[2] / "public" / "img"


def eur(v, lang):
    return f"{v:,.0f} €".replace(",", ".") if lang == "es" else f"€{v:,.0f}"


def pct(v, lang):
    s = f"{v:g}"
    return (s.replace(".", ",") + " %") if lang == "es" else (s + " %")


TXT = {
    "es": dict(
        file="ahorro-necesario-comprar-casa-2027",
        title=f"Lo que necesitas ahorrar para comprar una casa de {eur(PRICE, 'es')}",
        sub=f"Vivienda de segunda mano en Andalucía (ITP {pct(ITP_RATE, 'es')}), con una hipoteca al 80 % del precio",
        price="Precio del anuncio",
        deposit="Entrada · el 20 % que el banco no financia",
        itp=f"ITP (Andalucía, {pct(ITP_RATE, 'es')})",
        other="Notaría, registro, gestoría y tasación",
        total="Ahorro total necesario",
        share="Gastos e impuestos sobre el precio:",
        note=("El ITP es la partida que más cambia: sobre estos mismos 200.000 € va de 6.000 € en Ceuta y Melilla a 20.000 € en Cataluña.\n"
              "Desde la Ley 5/2019 el banco paga notaría, registro, gestoría y AJD de la hipoteca; el comprador solo asume la tasación."),
        src="Fuente: hipotecalc.com/guias/gastos-compraventa · Aranceles de notaría y registro regulados; importes orientativos para una vivienda media · Enero de 2027",
    ),
    "en": dict(
        file="savings-needed-buy-home-spain-2027",
        title=f"What you need saved to buy a {eur(PRICE, 'en')} home in Spain",
        sub=f"Resale home in Andalusia ({pct(ITP_RATE, 'en')} transfer tax), with a mortgage covering 80 % of the price",
        price="Advertised price",
        deposit="Deposit · the 20 % the bank won't lend",
        itp=f"ITP transfer tax (Andalusia, {pct(ITP_RATE, 'en')})",
        other="Notary, registry, admin and valuation",
        total="Total savings required",
        share="Costs and taxes as a share of the price:",
        note=("Transfer tax is the line that varies most: on the same €200,000 it ranges from €6,000 in Ceuta and Melilla to €20,000 in Catalonia.\n"
              "Since Law 5/2019 the bank pays the mortgage's notary, registry, admin and stamp duty; the buyer only pays the valuation."),
        src="Source: hipotecalc.com/guias/gastos-compraventa · Notary and registry fees are regulated; figures are indicative for an average home · January 2027",
    ),
}


def build(lang):
    t = TXT[lang]
    fig = plt.figure(figsize=(12, 6), dpi=150, facecolor=SURFACE)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1200); ax.set_ylim(600, 0); ax.axis("off")
    L, R = 54, 1146
    ax.text(L, 38, t["title"], fontsize=16.5, fontweight="bold", color=INK, va="center")
    ax.text(R, 34, "hipotecalc.com", fontsize=11.5, fontweight="bold", color=INK, va="center", ha="right")
    ax.text(L, 75, t["sub"], fontsize=10.5, color=INK2, va="center")
    ax.plot([L, R], [83, 83], color=RULE, lw=0.8)
    ax.text(L, 108, f"{t['price']}   {eur(PRICE, lang)}", fontsize=10, color=MUTED, va="center")
    gap = 17
    usable = (R - L) - 2 * gap
    w1, w2, w3 = (usable * v / TOTAL for v in (DEPOSIT, ITP, OTHER))
    y0, h = 180, 90
    x = L
    for w, colour, value, label in ((w1, BLUE, DEPOSIT, t["deposit"]), (w2, ORANGE, ITP, t["itp"])):
        ax.add_patch(Rectangle((x, y0), w, h, facecolor=colour, edgecolor="none"))
        ax.text(x + w / 2, y0 + 35, eur(value, lang), fontsize=13.5, fontweight="bold", color="white", ha="center", va="center")
        ax.text(x + w / 2, y0 + 67, label, fontsize=8.6, color="white", ha="center", va="center")
        x += w + gap
    ax.add_patch(Rectangle((x, y0), w3, h, facecolor=GREEN, edgecolor="none"))
    ax.plot([x, x], [y0 - 22, y0 - 2], color=MUTED, lw=0.8)
    ax.text(x, y0 - 40, eur(OTHER, lang), fontsize=10.5, fontweight="bold", color=INK, ha="right", va="center")
    ax.text(x, y0 - 29, t["other"], fontsize=8.2, color=INK2, ha="right", va="center")
    yb = 292
    ax.plot([L, R], [yb, yb], color=INK, lw=1.1)
    for xx in (L, R):
        ax.plot([xx, xx], [yb - 6, yb + 6], color=INK, lw=1.1)
    ax.text(600, 329, t["total"], fontsize=10, color=INK2, ha="center", va="center")
    ax.text(600, 376, eur(TOTAL, lang), fontsize=27, fontweight="bold", color=INK, ha="center", va="center")
    ax.text(R, 425, f"{t['share']}  {SHARE} %", fontsize=10, color=MUTED, ha="right", va="center")
    ax.text(L, 542, t["note"], fontsize=8, color=INK2, va="center", linespacing=1.6)
    ax.text(L, 586, t["src"], fontsize=6.6, color=MUTED, va="center")
    out = OUT / f"{t['file']}.png"
    fig.savefig(out, dpi=150, facecolor=SURFACE)
    plt.close(fig)
    im = Image.open(out).convert("RGB")
    im.quantize(colors=256, method=Image.MEDIANCUT).save(out, optimize=True)
    for width in (800, 1200, 1800):
        im.resize((width, round(im.height * width / im.width)), Image.LANCZOS).save(
            str(out)[:-4] + f"-{width}.webp", "WEBP", quality=82, method=6)
    print("wrote", out, im.size)


if __name__ == "__main__":
    for lang in ("es", "en"):
        build(lang)
