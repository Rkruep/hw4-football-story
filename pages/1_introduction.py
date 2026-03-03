import streamlit as st

st.set_page_config(page_title="Introduction", layout="wide")

# ── Header ────────────────────────────────────────────────────────────────────

st.title("Promoted and Doomed: The Premier League's Newcomer Curse")

# ── Opening context ───────────────────────────────────────────────────────────

st.write(
    "In the last two Premier League seasons, six teams earned promotion from the "
    "Championship — English football's second tier — and fought for their place "
    "amongst the best clubs in the country. All six were relegated at the end of "
    "their first season back. Not one survived. This is not bad luck. It is a pattern."
)

st.write(
    "Before we explore why, let's take a closer look at who these teams were and "
    "how they performed across both seasons. Below are the key stats for each of "
    "the six promoted teams during their respective Premier League campaigns."
)

# ── 2023–24 Season ────────────────────────────────────────────────────────────

st.markdown("## 2023–24 Season")

st.markdown(
    "*Three teams were promoted ahead of the 2023–24 season: Burnley, Sheffield "
    "United, and Luton Town. All three were relegated in May 2024, finishing in "
    "the bottom three positions of the table.*"
)

st.markdown("### Burnley")
st.markdown(
    "- Final Record: 5 wins, 7 draws, 26 losses — **24 points** from 38 games\n"
    "- Home: 10 points from 19 games | Away: 14 points from 19 games\n"
    "- Goals Scored: 41 | Goals Conceded: 78 | Goal Difference: −37\n"
    "- Goals per game: 1.08 | Goals conceded per game: 2.05\n"
    "- Final League Position: **19th**"
)

st.markdown("### Sheffield United")
st.markdown(
    "- Final Record: 3 wins, 7 draws, 28 losses — **16 points** from 38 games\n"
    "- Home: 10 points from 19 games | Away: 6 points from 19 games\n"
    "- Goals Scored: 35 | Goals Conceded: 104 | Goal Difference: −69\n"
    "- Goals per game: 0.92 | Goals conceded per game: 2.74\n"
    "- Final League Position: **20th** — the worst record in the dataset across both seasons"
)

st.markdown("### Luton Town")
st.markdown(
    "- Final Record: 6 wins, 8 draws, 24 losses — **26 points** from 38 games\n"
    "- Home: 16 points from 19 games | Away: 10 points from 19 games\n"
    "- Goals Scored: 52 | Goals Conceded: 85 | Goal Difference: −33\n"
    "- Goals per game: 1.37 | Goals conceded per game: 2.24\n"
    "- Final League Position: **18th** — the highest-placed of the three, and still relegated"
)

# ── 2024–25 Season ────────────────────────────────────────────────────────────

st.markdown("## 2024–25 Season")

st.markdown(
    "*History repeated itself. Three new promoted sides — Southampton, Ipswich Town, "
    "and Leicester City — entered the Premier League for the 2024–25 season. By May "
    "2025, all three had been sent back down, once again occupying the bottom three "
    "positions.*"
)

st.markdown("### Southampton")
st.markdown(
    "- Final Record: 2 wins, 6 draws, 30 losses — **12 points** from 38 games\n"
    "- Home: 6 points from 19 games | Away: 6 points from 19 games\n"
    "- Goals Scored: 26 | Goals Conceded: 86 | Goal Difference: −60\n"
    "- Goals per game: 0.68 — the lowest of any team across either season\n"
    "- Final League Position: **20th**"
)

st.markdown("### Ipswich Town")
st.markdown(
    "- Final Record: 4 wins, 10 draws, 24 losses — **22 points** from 38 games\n"
    "- Home: 7 points from 19 games | Away: 15 points from 19 games\n"
    "- Goals Scored: 36 | Goals Conceded: 82 | Goal Difference: −46\n"
    "- Goals per game: 0.95 | Goals conceded per game: 2.16\n"
    "- Final League Position: **19th**"
)

st.markdown("### Leicester City")
st.markdown(
    "- Final Record: 6 wins, 7 draws, 25 losses — **25 points** from 38 games\n"
    "- Home: 15 points from 19 games | Away: 10 points from 19 games\n"
    "- Goals Scored: 33 | Goals Conceded: 80 | Goal Difference: −47\n"
    "- Goals per game: 0.87 | Goals conceded per game: 2.11\n"
    "- Final League Position: **18th**"
)

# ── Q1 Visualization ──────────────────────────────────────────────────────────

st.divider()

st.markdown(
    "*The chart below shows the final league position of every team across both "
    "seasons (left) and their total points tally (right). The six promoted teams — "
    "highlighted in blue for 2023–24 and orange for 2024–25 — are locked to the "
    "very bottom of both charts across every metric. Every other team fades into "
    "the background, making the structural isolation of the newcomers impossible to miss.*"
)

from pathlib import Path
ROOT = Path(__file__).parent.parent
st.image(str(ROOT / "images" / "Q1_Viz.jpg"), use_column_width=True)


st.caption(
    "Takeaway: In both seasons, the three promoted teams finished in positions 18, 19, "
    "and 20 — a clean sweep of the relegation places. Their points totals cluster "
    "between 12 and 26, while the survival line sat at 36–38 points. The visual "
    "gap between the promoted teams and the rest of the league is not marginal. It is a chasm."
)

st.divider()

# ── How Far Were They From Safety? ───────────────────────────────────────────

st.markdown("## How Far Were They From Safety?")

st.write(
    "The numbers above tell individual stories, but the scale of the failure only "
    "becomes clear when we compare these teams to the survival line — the points "
    "total of the 17th-placed team, the last side to avoid relegation each season."
)

st.write(
    "In 2023–24, Nottingham Forest finished 17th with 36 points. In 2024–25, "
    "Tottenham Hotspur finished 17th with 38 points. Across six promoted teams "
    "and two seasons, not one came within 11 points of safety. The average points "
    "gap between a promoted team and the survival line was 18.3 points — nearly "
    "half a season's worth of results."
)

st.markdown(
    "*To put that in perspective: 18 points is the equivalent of six wins. "
    "No promoted team was ever six wins away from safety at the final whistle. "
    "Most were that far behind before the halfway point of the season.*"
)

st.divider()

# ── The Aim ───────────────────────────────────────────────────────────────────

st.markdown("## The Aim of This Analysis")

st.write(
    "This story is not simply about six teams having a bad season. It is about a "
    "structural pattern — one that has now played out in identical fashion across "
    "two consecutive years. Our analysis has three goals:"
)

st.markdown(
    "- To understand what went wrong for these teams and identify the common areas "
    "in which all six consistently struggled.\n"
    "- To explain why promoted teams fall so far below even the mid-table Premier "
    "League sides — teams that are by no means elite, yet finish nearly 30 points "
    "clear of the newcomers.\n"
    "- To look beyond individual seasons and ask: how cyclical is this trend? "
    "Is survival as a newly promoted side becoming rarer, or has the Premier League "
    "always been this unforgiving to its newcomers?"
)

st.write(
    "Using two seasons of match-level data and the interactive tools built for this "
    "analysis, we explore two distinct areas where promoted teams consistently fell short."
)
