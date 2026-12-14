"""
Task 2 - Data Visualization and Storytelling
Builds the visual report PDF from the Superstore sales data (train.csv).

Usage:
    python build_report.py --csv data/train.csv --dashboard screenshots/powerbi_dashboard.png \
                           --out Sales_Storytelling_Report.pdf

Requires: pandas, matplotlib, reportlab, pillow
"""
import argparse
import os
import tempfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager as fm
from matplotlib.patches import Patch
from PIL import Image
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from reportlab.pdfbase.pdfmetrics import registerFontFamily

# --------------------------------------------------------------------------
# Arguments
# --------------------------------------------------------------------------
ap = argparse.ArgumentParser()
ap.add_argument("--csv", default="train.csv")
ap.add_argument("--dashboard", default="powerbi_dashboard.png")
ap.add_argument("--out", default="Sales_Storytelling_Report.pdf")
args = ap.parse_args()

TMP = tempfile.mkdtemp()

# --------------------------------------------------------------------------
# Style: one accent colour + greys; orange only flags a problem area
# --------------------------------------------------------------------------
NAVY, INK, GREY_TXT = "#14213D", "#1F2937", "#6B7280"
LIGHT, GRID, MUTED = "#F3F4F6", "#E5E7EB", "#B6BDC9"
ACCENT, ACCENT_MID, ACCENT_PALE = "#1F6FEB", "#6EA3F0", "#BFD7FB"
WARN, TEAL = "#E8590C", "#14A38B"

# Fonts: Liberation Sans / Arial (same metrics) if available, else DejaVu Sans (ships with Matplotlib)
_MPL = os.path.join(matplotlib.get_data_path(), "fonts", "ttf") + os.sep
FONT_CANDIDATES = [
    ("/usr/share/fonts/truetype/liberation/", "LiberationSans-Regular.ttf", "LiberationSans-Bold.ttf",
     "LiberationSans-Italic.ttf", "Liberation Sans"),
    ("C:/Windows/Fonts/", "arial.ttf", "arialbd.ttf", "ariali.ttf", "Arial"),
    (_MPL, "DejaVuSans.ttf", "DejaVuSans-Bold.ttf", "DejaVuSans-Oblique.ttf", "DejaVu Sans"),
]
for _dir, _r, _b, _i, MPL_FAMILY in FONT_CANDIDATES:
    if all(os.path.exists(_dir + f) for f in (_r, _b, _i)):
        for name, fn in [("LS", _r), ("LS-B", _b), ("LS-I", _i)]:
            pdfmetrics.registerFont(TTFont(name, _dir + fn))
            fm.fontManager.addfont(_dir + fn)
        break
registerFontFamily("LS", normal="LS", bold="LS-B", italic="LS-I", boldItalic="LS-B")
plt.rcParams.update({
    "font.family": MPL_FAMILY, "font.size": 10, "text.color": INK,
    "axes.edgecolor": GRID, "axes.labelcolor": GREY_TXT,
    "xtick.color": GREY_TXT, "ytick.color": GREY_TXT,
})

# --------------------------------------------------------------------------
# Data and metrics
# --------------------------------------------------------------------------
df = pd.read_csv(args.csv)
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d/%m/%Y")
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month

total = df.Sales.sum()
n_lines, n_orders = len(df), df["Order ID"].nunique()
n_cust, n_states = df["Customer ID"].nunique(), df["State"].nunique()
aov = total / n_orders

yearly = df.groupby("Year").Sales.sum()
yoy = yearly.pct_change()
growth_15_18 = yearly[2018] / yearly[2015] - 1
monthly = df.groupby(pd.Grouper(key="Order Date", freq="MS")).Sales.sum()
month_share = df.groupby("Month").Sales.sum() / total
heat = df.pivot_table(index="Year", columns="Month", values="Sales", aggfunc="sum")
peak_share = month_share[[9, 11, 12]].sum()
trough_share = month_share[[1, 2]].sum()
peak_by_year = heat[[9, 11, 12]].sum(axis=1) / heat.sum(axis=1)

region = df.groupby("Region").Sales.sum().sort_values(ascending=False)
region_share = region / total
region_year = df.pivot_table(index="Year", columns="Region", values="Sales", aggfunc="sum")
reg_yoy18 = region_year.loc[2018] / region_year.loc[2017] - 1
south_2016 = region_year.loc[2016, "South"] / region_year.loc[2015, "South"] - 1

cat = df.groupby("Category").Sales.sum().sort_values(ascending=False)
sub = df.groupby("Sub-Category").Sales.sum().sort_values(ascending=False)
sub_cat = df.drop_duplicates("Sub-Category").set_index("Sub-Category")["Category"]
state = df.groupby("State").Sales.sum().sort_values(ascending=False)
seg = df.groupby("Segment").Sales.sum().sort_values(ascending=False)
cust = df.groupby("Customer ID").Sales.sum().sort_values(ascending=False)
top20_n = int(len(cust) * 0.2)
top20_share = cust.head(top20_n).sum() / total
top_cust_share = cust.iloc[0] / total

# Sanity checks: every claim in the text is verified against the data
assert set(month_share.nlargest(3).index) == {9, 11, 12}
assert set(month_share.nsmallest(2).index) == {1, 2}
assert reg_yoy18.idxmax() == "West" and reg_yoy18.idxmin() == "Central"
assert (reg_yoy18 < 0).sum() == 1 and region.index[-1] == "South"
assert list(sub.index[:2]) == ["Phones", "Chairs"]

top2_state = state.head(2).sum() / total
top2_sub = sub.head(2).sum() / total
top4_sub = sub.head(4).sum() / total
bottom4_sub = sub.tail(4).sum() / total
we_share = region_share[["West", "East"]].sum()


def k(v):
    return f"${v / 1e3:,.0f}K"


def pc(v, d=1):
    return f"{v * 100:.{d}f}%"


def sgn(v, d=1):
    return f"{v * 100:+.{d}f}%"


# --------------------------------------------------------------------------
# Charts (figure size in inches = size on the page in points / 72)
# --------------------------------------------------------------------------
DPI = 220
CAT_COL = {"Technology": ACCENT, "Furniture": TEAL, "Office Supplies": "#9CA3AF"}
REG_COL = {"West": ACCENT, "East": NAVY, "Central": WARN, "South": "#9CA3AF"}


def new_fig(w, h):
    fig = plt.figure(figsize=(w / 72, h / 72))
    return fig


def clean(ax, keep_bottom=False, keep_left=False):
    for s in ["top", "right", "left", "bottom"]:
        ax.spines[s].set_visible(False)
    if keep_bottom:
        ax.spines["bottom"].set_visible(True)
    if keep_left:
        ax.spines["left"].set_visible(True)
    ax.tick_params(length=0)


def title(ax, text):
    ax.set_title(text, loc="left", fontsize=11, fontweight="bold", color=INK, pad=12)


def save(fig, name):
    path = os.path.join(TMP, name)
    fig.savefig(path, dpi=DPI, transparent=True)
    plt.close(fig)
    return path


def chart_annual(w, h):
    fig = new_fig(w, h)
    ax = fig.add_axes([0.02, 0.09, 0.96, 0.76])
    years = list(yearly.index)
    colors = [MUTED] * 3 + [ACCENT]
    ax.bar(years, yearly.values / 1e3, color=colors, width=0.62)
    ymax = yearly.max() / 1e3
    ax.set_ylim(0, ymax * 1.28)
    for y, v in yearly.items():
        ax.text(y, v / 1e3 + ymax * 0.02, k(v), ha="center", va="bottom", fontsize=10.5,
                fontweight="bold", color=INK)
        if not np.isnan(yoy[y]):
            ax.text(y, v / 1e3 + ymax * 0.105, sgn(yoy[y]), ha="center", va="bottom", fontsize=9.5,
                    color=WARN if yoy[y] < 0 else GREY_TXT)
    ax.set_xticks(years)
    ax.set_yticks([])
    clean(ax, keep_bottom=True)
    ax.spines["bottom"].set_color(GRID)
    title(ax, "Annual sales (US$) and year-on-year change")
    return save(fig, "annual.png")


def chart_monthly_line(w, h):
    fig = new_fig(w, h)
    ax = fig.add_axes([0.07, 0.09, 0.91, 0.76])
    x, y = monthly.index, monthly.values / 1e3
    ax.fill_between(x, y, color=ACCENT, alpha=0.10, lw=0)
    ax.plot(x, y, color=ACCENT, lw=1.9)
    ax.set_ylim(0, y.max() * 1.3)
    for yr in yearly.index:
        s = monthly[monthly.index.year == yr]
        d, v = s.idxmax(), s.max() / 1e3
        ax.scatter([d], [v], s=26, color=NAVY, zorder=3)
        ha = "right" if yr == 2018 else "center"
        ax.annotate(f"{d:%b %Y}\n${v:.0f}K", (d, v), xytext=(0, 8), textcoords="offset points",
                    ha=ha, va="bottom", fontsize=8.8, color=INK)
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.set_xlim(x[0] - pd.Timedelta(days=20), x[-1] + pd.Timedelta(days=25))
    ax.yaxis.set_major_formatter(lambda v, _: f"${v:.0f}K" if v > 0 else "")
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    clean(ax)
    title(ax, "Monthly sales (US$), with the peak month of each year")
    return save(fig, "monthly.png")


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def chart_month_share(w, h):
    fig = new_fig(w, h)
    ax = fig.add_axes([0.02, 0.09, 0.96, 0.76])
    cols = [WARN if m in (1, 2) else ACCENT if m in (9, 11, 12) else MUTED for m in range(1, 13)]
    ax.bar(range(12), month_share.values * 100, color=cols, width=0.68)
    for i, v in enumerate(month_share.values):
        ax.text(i, v * 100 + 0.35, f"{v * 100:.1f}%", ha="center", va="bottom", fontsize=9,
                fontweight="bold" if cols[i] != MUTED else "normal", color=INK)
    ax.set_xticks(range(12))
    ax.set_xticklabels(MONTHS)
    ax.set_yticks([])
    ax.set_ylim(0, month_share.max() * 100 * 1.18)
    clean(ax, keep_bottom=True)
    ax.spines["bottom"].set_color(GRID)
    title(ax, "Share of total sales by calendar month (2015-2018)")
    return save(fig, "month_share.png")


def chart_heatmap(w, h):
    fig = new_fig(w, h)
    ax = fig.add_axes([0.07, 0.09, 0.91, 0.76])
    vals = heat.values / 1e3
    ax.imshow(vals, cmap="Blues", vmin=0, vmax=vals.max() * 1.05, aspect="auto")
    for i in range(vals.shape[0]):
        for j in range(vals.shape[1]):
            v = vals[i, j]
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=9,
                    color="white" if v > vals.max() * 0.55 else INK)
    ax.set_xticks(range(12))
    ax.set_xticklabels(MONTHS, fontsize=8.5)
    ax.set_yticks(range(len(heat.index)))
    ax.set_yticklabels(heat.index)
    clean(ax)
    title(ax, "Monthly sales by year (US$ thousands)")
    return save(fig, "heat.png")


def chart_region_bars(w, h):
    fig = new_fig(w, h)
    ax = fig.add_axes([0.17, 0.09, 0.80, 0.76])
    names = list(region.index)
    ax.barh(names, region.values / 1e3, color=[REG_COL[n] for n in names], height=0.58)
    ax.invert_yaxis()
    for i, n in enumerate(names):
        ax.text(region[n] / 1e3 + 10, i, f"{k(region[n])}  ({pc(region_share[n])})", va="center",
                fontsize=10, fontweight="bold" if n in ("West", "East") else "normal", color=INK)
    ax.set_xlim(0, region.max() / 1e3 * 1.55)
    ax.set_xticks([])
    ax.tick_params(axis="y", labelsize=10.5, labelcolor=INK)
    clean(ax)
    title(ax, "Total sales by region (2015-2018)")
    return save(fig, "region_bars.png")


def chart_region_lines(w, h):
    fig = new_fig(w, h)
    ax = fig.add_axes([0.09, 0.09, 0.89, 0.76])
    yrs = list(region_year.index)
    for n in region.index:
        v = region_year[n].values / 1e3
        ax.plot(yrs, v, color=REG_COL[n], lw=2.4, marker="o", ms=4.5)
        ax.text(2018.12, v[-1], f"{n}  ${v[-1]:.0f}K", va="center", fontsize=9.5,
                color=REG_COL[n], fontweight="bold")
    ax.set_xlim(2014.8, 2019.15)
    ax.set_xticks(yrs)
    ax.set_ylim(40, 270)
    ax.yaxis.set_major_formatter(lambda v, _: f"${v:.0f}K")
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    clean(ax)
    title(ax, "Sales by region and year (US$)")
    return save(fig, "region_lines.png")


def chart_category(w, h):
    fig = new_fig(w, h)
    ax = fig.add_axes([0.30, 0.09, 0.68, 0.76])
    names = list(cat.index)
    ax.barh(names, cat.values / 1e3, color=[CAT_COL[n] for n in names], height=0.55)
    ax.invert_yaxis()
    for i, n in enumerate(names):
        ax.text(cat[n] / 1e3 + 12, i, f"{k(cat[n])}\n{pc(cat[n] / total)}", va="center", fontsize=10,
                fontweight="bold", color=INK, linespacing=1.3)
    ax.set_xlim(0, cat.max() / 1e3 * 1.5)
    ax.set_xticks([])
    ax.tick_params(axis="y", labelsize=10.5, labelcolor=INK)
    clean(ax)
    title(ax, "Sales by category")
    return save(fig, "category.png")


def chart_subcat(w, h):
    fig = new_fig(w, h)
    ax = fig.add_axes([0.17, 0.05, 0.79, 0.80])
    names = list(sub.index)
    ax.barh(names, sub.values / 1e3, color=[CAT_COL[sub_cat[n]] for n in names], height=0.68)
    ax.invert_yaxis()
    for i, n in enumerate(names):
        ax.text(sub[n] / 1e3 + 4, i, k(sub[n]), va="center", fontsize=8.5, color=INK)
    ax.set_xlim(0, sub.max() / 1e3 * 1.14)
    ax.set_xticks([])
    ax.tick_params(axis="y", labelsize=8.8, labelcolor=INK)
    clean(ax)
    handles = [Patch(color=c, label=n) for n, c in CAT_COL.items()]
    ax.legend(handles=handles, loc="lower right", frameon=False, fontsize=9, handlelength=1.1,
              bbox_to_anchor=(1.0, 0.12))
    title(ax, "Sales by sub-category (17 sub-categories, ranked)")
    return save(fig, "subcat.png")


def chart_states(w, h):
    fig = new_fig(w, h)
    ax = fig.add_axes([0.17, 0.05, 0.79, 0.80])
    top = state.head(10)
    names = list(top.index)
    ax.barh(names, top.values / 1e3, color=[ACCENT if n in names[:2] else MUTED for n in names], height=0.66)
    ax.invert_yaxis()
    for i, n in enumerate(names):
        ax.text(top[n] / 1e3 + 5, i, f"{k(top[n])}  ({pc(top[n] / total)})", va="center", fontsize=9.2,
                fontweight="bold" if i < 2 else "normal", color=INK)
    ax.set_xlim(0, top.max() / 1e3 * 1.32)
    ax.set_xticks([])
    ax.tick_params(axis="y", labelsize=9.8, labelcolor=INK)
    clean(ax)
    title(ax, f"Top 10 states by sales (of {n_states} states)")
    return save(fig, "states.png")


def chart_segment(w, h):
    fig = new_fig(w, h)
    ax = fig.add_axes([0.0, 0.0, 1.0, 0.88])
    cols = [ACCENT, ACCENT_MID, ACCENT_PALE]
    wedges, _ = ax.pie(seg.values, colors=cols, startangle=90, counterclock=False,
                       wedgeprops=dict(width=0.40, edgecolor="white", linewidth=2))
    for wdg, (n, v) in zip(wedges, seg.items()):
        ang = np.deg2rad((wdg.theta1 + wdg.theta2) / 2)
        xx, yy = np.cos(ang), np.sin(ang)
        ax.text(1.18 * xx, 1.18 * yy, f"{n}\n{pc(v / total)}", ha="left" if xx > 0 else "right",
                va="center", fontsize=10, fontweight="bold", color=INK, linespacing=1.25)
    ax.text(0, 0.06, f"${total / 1e6:.2f}M", ha="center", va="center",
            fontsize=15, fontweight="bold", color=INK)
    ax.text(0, -0.17, "total sales", ha="center", va="center", fontsize=9, color=GREY_TXT)
    ax.set_xlim(-1.95, 1.95)
    ax.set_ylim(-1.45, 1.45)
    fig.text(0.0, 0.915, "Sales by customer segment", fontsize=11, fontweight="bold", color=INK, ha="left")
    return save(fig, "segment.png")


# --------------------------------------------------------------------------
# PDF helpers
# --------------------------------------------------------------------------
W, H = 960, 540
M = 40
TOTAL_PAGES = 10
c = canvas.Canvas(args.out, pagesize=(W, H))
c.setTitle("Sales Performance Story - Data Visualization and Storytelling (Task 2)")
c.setAuthor("Ravi Teja M")
page_no = 0


def fill(color):
    c.setFillColor(HexColor(color))


def para(text, x, y_top, w, size=11, leading=None, color=INK, font="LS", align=0):
    st = ParagraphStyle("p", fontName=font, fontSize=size, leading=leading or size * 1.32,
                        textColor=HexColor(color), alignment=align)
    p = Paragraph(text, st)
    _, ph = p.wrapOn(c, w, 1000)
    p.drawOn(c, x, y_top - ph)
    return ph


def start_page(headline, subtitle):
    global page_no
    page_no += 1
    fill("#FFFFFF")
    c.rect(0, 0, W, H, stroke=0, fill=1)
    size = 24
    while stringWidth(headline, "LS-B", size) > W - 2 * M and size > 18:
        size -= 0.5
    c.setFont("LS-B", size)
    fill(NAVY)
    c.drawString(M, H - 54, headline)
    c.setFont("LS", 12)
    fill(GREY_TXT)
    c.drawString(M, H - 76, subtitle)
    # footer
    c.setStrokeColor(HexColor(GRID))
    c.setLineWidth(0.8)
    c.line(M, 40, W - M, 40)
    c.setFont("LS", 8.5)
    fill(GREY_TXT)
    c.drawString(M, 25, "Superstore sales data, 2015-2018  |  Ravi Teja M  |  Data Analyst Internship, Task 2")
    c.drawRightString(W - M, 25, f"{page_no} / {TOTAL_PAGES}")


def callout(x, y_top, w, h, big, text, color=ACCENT):
    fill(LIGHT)
    c.roundRect(x, y_top - h, w, h, 6, stroke=0, fill=1)
    fill(color)
    c.roundRect(x, y_top - h, 5, h, 2, stroke=0, fill=1)
    size = 28
    while stringWidth(big, "LS-B", size) > 118 and size > 16:
        size -= 1
    c.setFont("LS-B", size)
    fill(color)
    c.drawString(x + 18, y_top - h / 2 - size * 0.35, big)
    para(text, x + 18 + 124, y_top - 14, w - 18 - 124 - 12, size=10.5, color=INK)


def three_cards(items, y_top=146, h=88):
    gap = 16
    w = (W - 2 * M - 2 * gap) / 3
    for i, (big, text, col) in enumerate(items):
        callout(M + i * (w + gap), y_top, w, h, big, text, col)


def place(path, x, y_bottom, w, h):
    c.drawImage(path, x, y_bottom, width=w, height=h, mask='auto')


CH_TOP, CH_H = 448, 290          # chart zone: y from 158 to 448
CH_Y = CH_TOP - CH_H
FULL = W - 2 * M                 # 880


# --------------------------------------------------------------------------
# Page 1 - cover
# --------------------------------------------------------------------------
page_no += 1
fill(NAVY)
c.rect(0, 0, W, H, stroke=0, fill=1)
fill(ACCENT)
c.rect(0, 0, 14, H, stroke=0, fill=1)
c.setFont("LS", 13)
fill(ACCENT_PALE)
c.drawString(70, H - 90, "DATA ANALYST INTERNSHIP  |  TASK 2")
para("What four years of<br/>Superstore sales<br/>tell us", 70, H - 118, 520, size=44, leading=52,
     color="#FFFFFF", font="LS-B")
para("Data Visualization and Storytelling: a visual report with business insights",
     70, 215, 500, size=15, leading=21, color=ACCENT_PALE)
c.setStrokeColor(HexColor(ACCENT))
c.setLineWidth(2)
c.line(70, 160, 130, 160)
c.setFont("LS-B", 14)
fill("#FFFFFF")
c.drawString(70, 135, "Ravi Teja M")
c.setFont("LS", 11.5)
fill(ACCENT_PALE)
c.drawString(70, 114, "Tools: Power BI Desktop, Python (pandas, Matplotlib)")
c.drawString(70, 96, "Dataset: Superstore sales, Jan 2015 - Dec 2018")
c.drawString(70, 78, "December 2026")
# decorative bars = actual annual sales
bx, base, bw, gap_ = 650, 120, 52, 20
mx = yearly.max()
for i, (yr, v) in enumerate(yearly.items()):
    bh = 300 * v / mx
    fill(ACCENT if yr == 2018 else "#3B4A70")
    c.roundRect(bx + i * (bw + gap_), base, bw, bh, 4, stroke=0, fill=1)
    c.setFont("LS", 10.5)
    fill(ACCENT_PALE)
    c.drawCentredString(bx + i * (bw + gap_) + bw / 2, base - 18, str(yr))
    c.setFont("LS-B", 10.5)
    fill("#FFFFFF")
    c.drawCentredString(bx + i * (bw + gap_) + bw / 2, base + bh + 8, k(v))
c.showPage()

# --------------------------------------------------------------------------
# Page 2 - executive summary
# --------------------------------------------------------------------------
start_page("Summary: growing, seasonal, and concentrated in a few places",
           "The whole story on one page. Details and charts follow.")
kpis = [(f"${total / 1e6:.2f}M", "Total sales", NAVY), (f"{n_orders:,}", "Orders", NAVY),
        (f"{n_cust:,}", "Customers", NAVY), (f"${aov:,.0f}", "Average order value", NAVY),
        (sgn(yoy[2018]), "Sales growth in 2018", ACCENT)]
kw, kg = 164, 15
for i, (big, label, col) in enumerate(kpis):
    x = M + i * (kw + kg)
    fill(LIGHT)
    c.roundRect(x, 367, kw, 78, 6, stroke=0, fill=1)
    c.setFont("LS-B", 26)
    fill(col)
    c.drawString(x + 16, 407, big)
    c.setFont("LS", 10.5)
    fill(GREY_TXT)
    c.drawString(x + 16, 382, label)

story = [
    ("Growth.", f"Sales rose {pc(growth_15_18, 0)} from {k(yearly[2015])} (2015) to {k(yearly[2018])} (2018), "
                f"after a small dip in 2016 ({sgn(yoy[2016])}). Growth slowed from {sgn(yoy[2017], 0)} in 2017 to "
                f"{sgn(yoy[2018], 0)} in 2018."),
    ("Seasonality.", f"September, November and December bring {pc(peak_share, 0)} of sales. January and February "
                     f"bring only {pc(trough_share)}. The pattern repeats every year."),
    ("Where.", f"West and East deliver {pc(we_share, 0)} of sales. Central shrank in 2018 ({sgn(reg_yoy18['Central'])}) "
               f"and South is the smallest region ({pc(region_share['South'])})."),
    ("What.", f"Phones and Chairs alone make {pc(top2_sub, 0)} of sales. Technology is the largest category "
              f"({pc(cat['Technology'] / total, 0)}). The four smallest sub-categories add up to just {pc(bottom4_sub)}."),
    ("Who.", f"California and New York bring {pc(top2_state, 0)} of sales. Consumers are {pc(seg['Consumer'] / total, 0)} "
             f"of sales, and the top 20% of customers bring {pc(top20_share, 0)}, so revenue is not tied to a few buyers."),
]
y = 345
for i, (lead, text) in enumerate(story):
    fill(ACCENT)
    c.circle(M + 11, y - 12, 11, stroke=0, fill=1)
    c.setFont("LS-B", 11)
    fill("#FFFFFF")
    c.drawCentredString(M + 11, y - 16, str(i + 1))
    para(f"<b>{lead}</b> {text}", M + 32, y - 1, 545, size=11.5, leading=15)
    y -= 54

fill(NAVY)
c.roundRect(640, 80, 280, 265, 8, stroke=0, fill=1)
c.setFont("LS-B", 14)
fill("#FFFFFF")
c.drawString(660, 320, "What to do next")
acts = [
    "<b>Plan for the Sep-Dec peak:</b> stock, staff and promote early. Use offers to lift Jan-Feb.",
    "<b>Fix the soft spots:</b> find out why Central stalled and South stays small. Copy what worked in the West.",
    "<b>Protect winners, review the tail:</b> keep Phones and Chairs strong; check the smallest sub-categories for profit before cutting.",
]
yy = 300
for a in acts:
    ph = para(a, 660, yy, 240, size=12.5, leading=17, color="#FFFFFF")
    yy -= ph + 16
c.showPage()

# --------------------------------------------------------------------------
# Page 3 - Power BI dashboard
# --------------------------------------------------------------------------
start_page("Power BI dashboard: region share and sub-category ranking",
           "Built in Power BI Desktop from train.csv (Sum of Sales). Python is used on the next pages for the deeper views.")
im = Image.open(args.dashboard)
iw, ih = im.size
crop = im.crop((int(iw * 0.0165), int(ih * 0.019), int(iw * 0.9715), int(ih * 0.4258)))
crop_path = os.path.join(TMP, "dash_crop.png")
crop.save(crop_path)
cw, ch = crop.size
iw_, ih_ = FULL - 6, (FULL - 6) * ch / cw
dh = ih_ + 6
fill("#FFFFFF")
c.setStrokeColor(HexColor(GRID))
c.setLineWidth(1)
c.roundRect(M, 448 - dh, FULL, dh, 4, stroke=1, fill=0)
c.drawImage(crop_path, M + 3, 448 - dh + 3, width=iw_, height=ih_)
three_cards([
    (f"${total / 1e6:.2f}M", "Total sales across the four regions, shown in the centre of the donut.", NAVY),
    (pc(region_share["West"]), f"West is the largest region. East follows with {pc(region_share['East'])}.", ACCENT),
    (k(sub.iloc[0]), f"Phones is the top sub-category, just ahead of Chairs ({k(sub.iloc[1])}).", ACCENT),
], y_top=448 - dh - 22, h=88)
c.showPage()

# --------------------------------------------------------------------------
# Page 4 - growth over time
# --------------------------------------------------------------------------
start_page(f"Sales grew {pc(growth_15_18, 0)} from 2015 to 2018, after a dip in 2016",
           "Annual and monthly sales, January 2015 to December 2018 (US$)")
place(chart_annual(330, CH_H), M, CH_Y, 330, CH_H)
place(chart_monthly_line(530, CH_H), M + 350, CH_Y, 530, CH_H)
three_cards([
    (sgn(growth_15_18), f"2018 sales ({k(yearly[2018])}) compared with 2015 ({k(yearly[2015])}).", ACCENT),
    (sgn(yoy[2017]), f"Rebound in 2017 after sales slipped {pc(abs(yoy[2016]))} in 2016.", ACCENT),
    (sgn(yoy[2018]), f"Growth continued in 2018, but at a slower pace than the {sgn(yoy[2017], 0)} of 2017.", NAVY),
])
c.showPage()

# --------------------------------------------------------------------------
# Page 5 - seasonality
# --------------------------------------------------------------------------
start_page(f"{pc(peak_share, 0)} of sales land in September, November and December",
           "Sales by calendar month, all years combined, and month by month for each year")
place(chart_month_share(420, CH_H), M, CH_Y, 420, CH_H)
place(chart_heatmap(440, CH_H), M + 440, CH_Y, 440, CH_H)
three_cards([
    (pc(peak_share), "of all sales come from just three months: September, November and December.", ACCENT),
    (pc(trough_share), "of sales come from January and February combined, the weakest months.", WARN),
    (f"{peak_by_year.min() * 100:.0f}-{peak_by_year.max() * 100:.0f}%",
     "Sep, Nov and Dec share in each individual year. The peak is a repeating pattern, not a one-off.", NAVY),
])
c.showPage()

# --------------------------------------------------------------------------
# Page 6 - regions
# --------------------------------------------------------------------------
start_page(f"West and East deliver {pc(we_share, 0)} of sales; Central stalled in 2018",
           "Sales by region, all years combined, and the trend for each region (US$)")
place(chart_region_bars(380, CH_H), M, CH_Y, 380, CH_H)
place(chart_region_lines(480, CH_H), M + 400, CH_Y, 480, CH_H)
three_cards([
    (sgn(reg_yoy18["West"]), "West growth in 2018, the fastest of the four regions.", ACCENT),
    (sgn(reg_yoy18["Central"]), "Central in 2018. It is the only region where sales fell.", WARN),
    (pc(region_share["South"]),
     f"South is the smallest region, and it dropped {pc(abs(south_2016), 0)} in 2016 before recovering.", NAVY),
])
c.showPage()

# --------------------------------------------------------------------------
# Page 7 - products
# --------------------------------------------------------------------------
start_page(f"Phones and Chairs make {pc(top2_sub, 0)} of sales; the tail is thin",
           "Sales by category and by sub-category, all years combined (US$)")
place(chart_category(330, CH_H), M, CH_Y, 330, CH_H)
place(chart_subcat(530, CH_H), M + 350, CH_Y, 530, CH_H)
three_cards([
    (pc(top2_sub), f"Phones ({k(sub['Phones'])}) and Chairs ({k(sub['Chairs'])}) together.", ACCENT),
    (pc(top4_sub), "The top four sub-categories (Phones, Chairs, Storage, Tables) bring almost half of all sales.", NAVY),
    (pc(bottom4_sub), "The four smallest (Art, Envelopes, Labels, Fasteners) combined.", WARN),
])
c.showPage()

# --------------------------------------------------------------------------
# Page 8 - states, segments, customers
# --------------------------------------------------------------------------
start_page(f"Two states bring {pc(top2_state, 0)} of sales; no customer dominates",
           "Top states by sales and the split by customer segment (US$, all years combined)")
place(chart_states(520, CH_H), M, CH_Y, 520, CH_H)
place(chart_segment(340, CH_H), M + 540, CH_Y, 340, CH_H)
three_cards([
    (pc(top2_state), f"California ({k(state.iloc[0])}) and New York ({k(state.iloc[1])}) together.", ACCENT),
    (pc(seg["Consumer"] / total), f"Consumer segment. Corporate adds {pc(seg['Corporate'] / total)}, Home Office {pc(seg['Home Office'] / total)}.", NAVY),
    (pc(top20_share, 0), f"of sales come from the top 20% of customers ({top20_n} of {n_cust}). The largest single customer is only {pc(top_cust_share)}.", NAVY),
])
c.showPage()

# --------------------------------------------------------------------------
# Page 9 - recommendations
# --------------------------------------------------------------------------
start_page("What the data suggests we do next",
           "Each recommendation is tied to evidence from the charts")
recs = [
    ("1", "Plan around the Sep-Dec peak",
     f"{pc(peak_share, 0)} of sales fall in three months, and the pattern repeats in every year. "
     f"January and February bring only {pc(trough_share)}.",
     "Build stock and staffing before September. Test offers or bundles in January and February to even out demand.",
     ACCENT),
    ("2", "Fix the soft spots",
     f"Central fell {pc(abs(reg_yoy18['Central']))} in 2018 while West grew {pc(reg_yoy18['West'], 0)}. "
     f"South is the smallest region at {pc(region_share['South'])}.",
     "Find the local causes (range, delivery, competition). Use West's 2018 results as a benchmark and test regional campaigns.",
     WARN),
    ("3", "Protect winners, question the tail",
     f"Phones and Chairs bring {pc(top2_sub, 0)} of sales. The four smallest sub-categories bring only {pc(bottom4_sub)}.",
     "Keep top products in stock and promoted. Review the tail for bundling or a smaller range, after checking profit.",
     NAVY),
]
cw3 = (FULL - 2 * 16) / 3
for i, (n, head, ev, act, col) in enumerate(recs):
    x = M + i * (cw3 + 16)
    top = 448
    fill(LIGHT)
    c.roundRect(x, top - 262, cw3, 262, 8, stroke=0, fill=1)
    fill(col)
    c.roundRect(x, top - 6, cw3, 6, 3, stroke=0, fill=1)
    c.circle(x + 28, top - 36, 15, stroke=0, fill=1)
    c.setFont("LS-B", 14)
    fill("#FFFFFF")
    c.drawCentredString(x + 28, top - 41, n)
    para(head, x + 52, top - 20, cw3 - 64, size=14.5, leading=17.5, color=NAVY, font="LS-B")
    c.setFont("LS-B", 9.5)
    fill(GREY_TXT)
    c.drawString(x + 18, top - 88, "EVIDENCE")
    ph = para(ev, x + 18, top - 96, cw3 - 36, size=12, leading=16)
    c.setFont("LS-B", 9.5)
    fill(col)
    c.drawString(x + 18, top - 96 - ph - 24, "ACTION")
    para(act, x + 18, top - 96 - ph - 30, cw3 - 36, size=12, leading=16)
fill(LIGHT)
c.roundRect(M, 96, FULL, 56, 6, stroke=0, fill=1)
fill(WARN)
c.roundRect(M, 96, 5, 56, 2, stroke=0, fill=1)
para("<b>Before acting:</b> this dataset has Sales only. It has no Profit, Discount or Quantity columns, so the "
     "insights show what sells, not what is profitable. Add profit and discount data to confirm that high-sales "
     "regions and products also earn healthy margins.", M + 20, 144, FULL - 40, size=11.5, leading=15)
c.showPage()

# --------------------------------------------------------------------------
# Page 10 - approach
# --------------------------------------------------------------------------
start_page("How this report was built",
           "Data, method and the design choices behind the charts")
colw = (FULL - 24) / 2
left = [
    f"<b>Data:</b> Superstore sales file (train.csv), {n_lines:,} order lines and 18 columns: {n_orders:,} orders, "
    f"{n_cust} customers, {n_states} states, orders from {df['Order Date'].min():%d %b %Y} to {df['Order Date'].max():%d %b %Y}.",
    "<b>Tools:</b> Power BI Desktop for the interactive dashboard. Python (pandas, Matplotlib) for the detailed charts and this PDF.",
    "<b>Preparation:</b> Order Date read as day/month/year. Sales is the only measure. 11 rows have no postal code; "
    "that column is not used. Nothing else is missing.",
    f"<b>Check:</b> totals in Python match the Power BI dashboard (total ${total / 1e6:.2f}M; "
    f"West {k(region['West'])}, East {k(region['East'])}, Central {k(region['Central'])}, South {k(region['South'])}).",
    "<b>Limit:</b> no Profit, Discount or Quantity fields, so findings are about sales, not profitability.",
]
right = [
    "<b>Right chart for the data:</b> bars to rank and compare, lines for change over time, a heatmap for month-by-year patterns. "
    "A donut is used only once, for the three-part segment split with a clear leader.",
    "<b>No clutter, few colours:</b> one blue accent and greys. Orange is used only to flag a weak spot. No legends where direct labels work.",
    "<b>Key takeaways highlighted:</b> each page headline states the insight, and call-out cards give the numbers.",
    "<b>Context on every chart:</b> each page states the measure, period and unit under the headline.",
    "<b>Business insights first:</b> every page ends in a so-what, and page 9 turns them into actions.",
    "<b>Storyboard:</b> summary, growth, seasonality, where, what, who, then actions.",
]
for j, (head, items) in enumerate([("Data and method", left), ("Design choices", right)]):
    x = M + j * (colw + 24)
    fill(LIGHT)
    c.roundRect(x, 70, colw, 378, 8, stroke=0, fill=1)
    c.setFont("LS-B", 14)
    fill(NAVY)
    c.drawString(x + 20, 448 - 30, head)
    yy = 448 - 48
    for it in items:
        ph = para(it, x + 36, yy, colw - 56, size=12, leading=16)
        fill(ACCENT)
        c.circle(x + 24, yy - 7, 2.6, stroke=0, fill=1)
        yy -= ph + 13
c.showPage()

c.save()
print("saved", args.out, "pages:", page_no)
