import streamlit as st

st.set_page_config(page_title="Methodology & Story", layout="wide")

# ── Methodology ───────────────────────────────────────────────────────────────

st.markdown("## Methodology")

st.write(
    "This analysis uses match-level data from the 2023–24 and 2024–25 Premier League "
    "seasons, covering all 760 games across both years. For each team, we derived "
    "total points, wins, losses, goals scored and conceded, home and away performance "
    "splits, and matchweek-by-matchweek attacking output. The six promoted teams — "
    "Burnley, Sheffield United, and Luton (2023–24); Southampton, Ipswich, and "
    "Leicester (2024–25) — are compared against the seven mid-table sides that "
    "survived relegation in both seasons: Bournemouth, Brentford, Crystal Palace, "
    "Everton, Fulham, West Ham, and Wolves. These survivor teams were chosen because "
    "they represent the realistic survival benchmark — not title contenders, but "
    "established Premier League sides with comparable resources to the promoted clubs."
)

st.divider()

# ── Finding 1: Defensively Overwhelmed ───────────────────────────────────────

st.subheader("Finding 1 — Defensively Overwhelmed")

st.markdown("**The Goals Conceded Gap is Not Just Large. It Is Catastrophic.**")

st.write(
    "If you wanted to identify the single metric that most cleanly separates promoted "
    "teams from every other club in the league, it would be goals conceded. Across "
    "both seasons, the six promoted teams conceded an average of 85.8 goals per "
    "season. The seven surviving mid-table teams conceded an average of 58.9. That "
    "is a gap of nearly 27 goals — more than one additional goal against, every "
    "single matchweek, for an entire season."
)

st.write(
    "Sheffield United's 2023–24 campaign stands as the starkest illustration. They "
    "conceded 104 goals — the worst defensive record in either season and among the "
    "worst in modern Premier League history. That is an average of 2.74 goals per "
    "game, or nearly three goals let in every time they took to the pitch. Southampton "
    "in 2024–25 came close to matching that futility, conceding 86 times in 38 games."
)

st.write(
    "What makes these numbers particularly telling is that the defensive collapse was "
    "not limited to away fixtures against the league's elite. Promoted teams were being "
    "torn apart at home too. Burnley conceded 43 goals in 19 home games in 2023–24. "
    "Ipswich conceded 44 at home in 2024–25. These are not teams that fell apart only "
    "when visiting Anfield or the Etihad — they were unable to defend on their own "
    "ground against the full breadth of Premier League opposition."
)

st.markdown(
    "*The chart below directly compares goals scored at home and away for the top "
    "three finishing teams against the three relegated sides in each season. The "
    "contrast is stark — on the left, Man City, Arsenal, and Liverpool tower above "
    "everyone else with bars reaching 45–51 goals at home and 37–45 away. On the "
    "right of each chart, the promoted teams — Luton, Burnley, and Sheffield United "
    "in 2023–24; Ipswich, Leicester, and Southampton in 2024–25 — barely register. "
    "It is not just that the promoted teams scored fewer goals. The gap is so wide "
    "that the two groups appear to be playing a different sport entirely.*"
)

from pathlib import Path
ROOT = Path(__file__).parent.parent
st.image(str(ROOT / "images" / "Q2_Viz.jpg"), use_column_width=True)

st.caption(
    "Takeaway: The top three teams scored 45–51 goals at home alone. The three "
    "promoted teams combined for fewer total goals than a single top-side's home "
    "tally. The visual gap between the highlighted bars and the faded mid-table "
    "clubs makes clear that the promoted teams were not merely below average — "
    "they were operating at a categorically different level."
)

st.write(
    "The attacking picture compounds the defensive one. Looking at the same promoted "
    "teams from the other end of the pitch, Southampton averaged just 0.68 goals per "
    "game — the lowest of any team in either season. Sheffield United managed 0.92. "
    "Ipswich 0.95. The top three teams in each season averaged well over twice that "
    "output. Promoted teams were not just losing games — they were being systematically "
    "outclassed at both ends of the pitch, every week, against every opponent."
)

st.divider()

# ── Finding 2: The Season Was Over Before It Started ─────────────────────────

st.subheader("Finding 2 — The Season Was Over Before It Started")

st.markdown("**Newcomers' Slow Start When Coming Into the Premier League**")

st.write(
    "One of the most persistent myths in football is that a struggling team can "
    "\"turn it around\" — that form is temporary, that new signings in January can "
    "reverse a poor start, that a run of favorable fixtures can ignite a survival "
    "push. For promoted Premier League teams, the data tells a different story entirely."
)

st.write(
    "Across all six promoted teams in both seasons, the average points haul after "
    "the first ten matchweeks was just 4.8 points. A team on a realistic trajectory "
    "toward survival would typically need somewhere between 10 and 14 points from "
    "their opening ten games to give themselves a fighting chance. None of the six "
    "came close to that benchmark at any point in the season."
)

st.write("The matchweek-by-matchweek breakdown is striking in its consistency:")

st.markdown(
    "- **Sheffield United (2023–24):** 1 point after 10 games, 9 after 20, 16 final. "
    "A team that collected just one point in their first quarter of the season "
    "was never going to survive.\n"
    "- **Southampton (2024–25):** 4 points after 10 games, 6 after 20, 12 final. "
    "Southampton's trajectory is perhaps the most alarming — they added just "
    "6 points in the second half of their season, suggesting not even a "
    "gradual adaptation to the level.\n"
    "- **Burnley (2023–24):** 4 points after 10 games, 12 after 20, 24 final. "
    "A slight acceleration in the second half, but never enough to close "
    "the gap to 17th place.\n"
    "- **Ipswich (2024–25):** 5 points after 10, 16 after 20, 22 final. "
    "Ipswich's second half of the season saw them earn 6 points — a rate "
    "that would relegate any team over a full campaign."
)

st.write(
    "The critical contrast is with Wolves — the team that finished just above the "
    "relegation zone in 2024–25 with 42 points. Wolves had just 3 points after "
    "10 matchweeks — fewer than most of the relegated promoted teams. The difference "
    "is that Wolves then accumulated 39 points in their remaining 28 games, finding "
    "form and rhythm as the season progressed. No promoted team in either season "
    "showed a comparable recovery arc."
)

st.markdown(
    "*The chart below tells this story visually. Each panel shows two lines — the "
    "league's top performer in blue, and the worst performer in the relegation zone "
    "in orange (2023–24) and red (2024–25) — tracked week by week across all 38 "
    "matchweeks. The blue line surges and spikes, hitting 5 and 6 goals in a single "
    "matchweek repeatedly across both seasons. The lower line barely moves off zero. "
    "It hugs the baseline from the very first matchweek and never escapes. There is "
    "no upturn, no purple patch, no moment where the relegated team finds its feet. "
    "The gap opens in August and it never closes.*"
)

st.image(str(ROOT / "images" / "Q3_Viz.jpg"), use_column_width=True)

st.caption(
    "Takeaway: The worst-performing promoted team in each season scores near zero "
    "goals per matchweek from start to finish, while the league's top side peaks at "
    "5–6 goals regularly. The flatness of the lower line across all 38 matchweeks "
    "is the visual proof that these teams never adapted — they were outscored from "
    "the first game to the last."
)

st.write(
    "This early-season pattern points to something deeper than bad form. By the time "
    "promoted teams have had a chance to adjust tactically and physically to the "
    "Premier League's pace, they are already so far behind on points that even "
    "excellent form in the second half of the season cannot close the gap. The "
    "Premier League does not give newcomers time to learn on the job."
)
