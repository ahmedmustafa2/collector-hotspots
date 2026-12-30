"""
Where are America's collectors?

Reads the three small files in data/, scores every state, and writes:
  results/state_scores.csv
  images/map.png
  images/georgia_vs_washington.png

Run it with:  python hotspots.py      (needs: pip install pandas matplotlib)
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

HERE = Path(__file__).parent
INK, SOFT, COOL, MID, HOT = "#191919", "#666666", "#257de0", "#efefef", "#ec4647"
SMALL_STATE = 1_500_000   # below this, Google has fewer searches to sample, so scores jump around

# Where each state sits on a simple grid map: (column, row)
GRID = {"AK":(0,0),"ME":(10,0),"VT":(9,1),"NH":(10,1),"WA":(0,2),"ID":(1,2),"MT":(2,2),"ND":(3,2),"MN":(4,2),
"IL":(5,2),"WI":(6,2),"MI":(7,2),"NY":(8,2),"RI":(9,2),"MA":(10,2),"OR":(0,3),"NV":(1,3),"WY":(2,3),"SD":(3,3),
"IA":(4,3),"IN":(5,3),"OH":(6,3),"PA":(7,3),"NJ":(8,3),"CT":(9,3),"CA":(0,4),"UT":(1,4),"CO":(2,4),"NE":(3,4),
"MO":(4,4),"KY":(5,4),"WV":(6,4),"VA":(7,4),"MD":(8,4),"DE":(9,4),"AZ":(1,5),"NM":(2,5),"KS":(3,5),"AR":(4,5),
"TN":(5,5),"NC":(6,5),"SC":(7,5),"DC":(8,5),"OK":(3,6),"LA":(4,6),"MS":(5,6),"AL":(6,6),"GA":(7,6),"HI":(0,7),
"TX":(3,7),"FL":(8,7)}


def score_states(trends, people, volume, year):
    """100 = the average American. 120 = collectors search 20% more than average."""
    table = trends[trends.year == year].pivot(index="state", columns="search_term", values="interest_0_to_100")
    population = people.population_2025.reindex(table.index)
    us_average = table.mul(population, axis=0).sum() / population.sum()
    weights = volume / volume.sum()           # popular searches count for more
    return ((table / us_average) * weights).sum(axis=1) * 100


def draw_map(result):
    fig, ax = plt.subplots(figsize=(11, 8.6), facecolor="white")
    colors = LinearSegmentedColormap.from_list("cool_to_hot", [COOL, MID, HOT])
    norm = TwoSlopeNorm(vmin=65, vcenter=100, vmax=135)
    for state, (col, row) in GRID.items():
        value = result.loc[state, "score_2026"]
        ax.add_patch(plt.Rectangle((col + .03, -row + .03), .94, .94, color=colors(norm(value)), lw=0))
        star = "*" if result.loc[state, "small_state"] else ""
        ax.text(col + .5, -row + .62, state + star, ha="center", va="center", fontsize=13, weight="bold", color=INK)
        ax.text(col + .5, -row + .28, f"{value:.0f}", ha="center", va="center", fontsize=11, color=INK)
    ax.set(xlim=(0, 11), ylim=(-7.75, 1.05)); ax.set_aspect("equal"); ax.axis("off")
    fig.text(.05, .925, "Interest in collecting is strongest on the West Coast\nand weakest in the Deep South", fontsize=20, weight="bold", color=INK)
    fig.text(.05, .885, "How often people in each state search for collectibles. 100 is the US average.", fontsize=13, color=SOFT)
    bar = fig.add_axes([.36, .76, .3, .016])
    fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=colors), cax=bar, orientation="horizontal", ticks=[65, 100, 135])
    bar.set_xticklabels(["Less", "Average", "More"], fontsize=11, color=SOFT); bar.tick_params(length=0)
    for side in bar.spines.values(): side.set_visible(False)
    fig.text(.05, .035, "* Fewer than 1.5 million people, so the score is less reliable.\n"
             "Source: Google Trends, Dec 28, 2025 to Dec 27, 2026. Population from the US Census Bureau, 2025.", fontsize=10.5, color=SOFT)
    fig.subplots_adjust(left=.05, right=.95, top=.86, bottom=.08)
    fig.savefig(HERE / "images/map.png", dpi=150); plt.close(fig)


def draw_comparison(result):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), facecolor="white")
    pair = result.loc[["WA", "GA"]]
    panels = [("People", pair.population_2025 / 1e6, "{:.1f} million"),
              ("Share of US collector searches (estimate)", pair.share_of_demand_2026, "{:.1f}%")]
    for ax, (title, values, label) in zip(axes, panels):
        ax.barh(["Washington", "Georgia"], values, height=.5, color=[HOT, COOL])
        for i, value in enumerate(values):
            ax.text(value + values.max() * .02, i, label.format(value), va="center", fontsize=13, color=INK)
        ax.set_title(title, loc="left", fontsize=13, color=SOFT, pad=8)
        ax.set_xlim(0, values.max() * 1.4); ax.set_xticks([])
        ax.tick_params(axis="y", length=0, labelsize=13, labelcolor=INK)
        for side in ax.spines.values(): side.set_visible(False)
    fig.text(.03, .92, "Georgia has 3.3 million more people. Washington searches for collectibles just as much.",
             fontsize=15.5, weight="bold", color=INK)
    fig.text(.03, .04, "Source: Google Trends, Dec 28, 2025 to Dec 27, 2026. US Census Bureau, 2025.", fontsize=10.5, color=SOFT)
    fig.subplots_adjust(left=.12, right=.98, top=.75, bottom=.14, wspace=.35)
    fig.savefig(HERE / "images/georgia_vs_washington.png", dpi=150); plt.close(fig)


def main():
    trends = pd.read_csv(HERE / "data/google_trends_by_state.csv")
    people = pd.read_csv(HERE / "data/state_population_2025.csv").set_index("state")
    volume = pd.read_csv(HERE / "data/national_search_volume.csv").set_index("search_term")["relative_us_search_volume"]

    result = people.copy()
    result["score_2026"] = score_states(trends, people, volume, 2026)
    result["score_2025"] = score_states(trends, people, volume, 2025)
    result["share_of_population"] = result.population_2025 / result.population_2025.sum() * 100
    result["share_of_demand_2026"] = result.share_of_population * result.score_2026 / 100
    result["share_of_demand_2025"] = result.share_of_population * result.score_2025 / 100
    result["small_state"] = result.population_2025 < SMALL_STATE

    big = result[~result.small_state]
    hot = big[(big.score_2026 >= 110) & (big.score_2025 >= 110)].sort_values("score_2026", ascending=False)
    cold = big[(big.score_2026 <= 85) & (big.score_2025 <= 85)].sort_values("score_2026")

    # Checks: every state is present and the shares add up
    assert len(result) == 51 and result.notna().all().all()
    assert abs(result.share_of_demand_2026.sum() - 100) < 1e-6

    result.sort_values("score_2026", ascending=False).round(2).to_csv(HERE / "results/state_scores.csv")
    draw_map(result); draw_comparison(result)

    cols = ["name", "score_2026", "score_2025"]
    print("Strong both years:\n", hot[cols].round(0).to_string(index=False))
    print("\nWeak both years:\n", cold[cols].round(0).to_string(index=False))
    print("\nWA vs GA:\n", result.loc[["WA", "GA"], ["population_2025", "share_of_demand_2026", "share_of_demand_2025"]].round(2))
    print("\nWA per person vs GA: 2026 +%.0f%%, 2025 +%.0f%%" % tuple(
        (result.loc["WA", c] / result.loc["GA", c] - 1) * 100 for c in ("score_2026", "score_2025")))
    print("Do the two years agree? Rank correlation:", round(result.score_2026.corr(result.score_2025, method="spearman"), 2))


if __name__ == "__main__":
    main()
