"""Draw the relational schema defined in crtbl.sql (tables, columns, foreign keys).

Usage: python docs/plot_schema.py [output.png]   (run from the repository root)
"""
import sqlite3, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

con = sqlite3.connect(":memory:")
sql = open("crtbl.sql", encoding="utf-8").read()
con.executescript("\n".join(l for l in sql.splitlines() if not l.strip().startswith(".")))
tables = [r[0] for r in con.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%'")]

POS = {"Anime": (0.5, 6.4), "Saison": (4.6, 6.4), "Studio": (8.7, 7.4), "Production": (8.7, 4.0),
       "Personne": (0.5, 2.2), "Participants": (4.6, 2.2), "Personnel": (8.7, 0.6), "Personnage": (12.6, 3.4)}
W, ROW = 3.3, 0.36
fig, ax = plt.subplots(figsize=(16, 9), dpi=120)
ax.set_xlim(0, 16.2); ax.set_ylim(-0.6, 9.4); ax.axis("off")
anchor = {}
for t in tables:
    cols = con.execute(f"pragma table_info({t})").fetchall()
    fks = {r[3] for r in con.execute(f"pragma foreign_key_list({t})")}
    x, ytop = POS.get(t, (0, 0))
    h = ROW * (len(cols) + 1)
    ax.add_patch(FancyBboxPatch((x, ytop - h), W, h, boxstyle="round,pad=0.05", fc="#f7f7f7", ec="#444"))
    ax.add_patch(FancyBboxPatch((x, ytop - ROW), W, ROW, boxstyle="round,pad=0.05", fc="#2f6f9f", ec="#444"))
    ax.text(x + W / 2, ytop - ROW / 2, t, color="white", ha="center", va="center", weight="bold", fontsize=11)
    for i, c in enumerate(cols):
        name, pk = c[1], c[5]
        label = ("PK " if pk else "FK " if name in fks else "    ") + name
        ax.text(x + 0.12, ytop - ROW * (i + 1.5), label, va="center", fontsize=9, family="DejaVu Sans Mono",
                weight="bold" if pk else "normal", color="#b5442c" if name in fks else "#222")
    anchor[t] = (x, ytop - h / 2, x + W)
for t in tables:
    for fk in con.execute(f"pragma foreign_key_list({t})"):
        dst = fk[2]
        if dst not in anchor:
            continue
        xs, ys, xs2 = anchor[t]; xd, yd, xd2 = anchor[dst]
        p = (xs if xd < xs else xs2, ys); q = (xd2 if xd < xs else xd, yd)
        ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color="#b5442c", lw=1.2,
                    connectionstyle="arc3,rad=0.08"))
ax.text(8.1, 9.15, "Studio Mappa database: relational schema (SQLite)", ha="center", fontsize=14, weight="bold")
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else "schema.png", bbox_inches="tight")
