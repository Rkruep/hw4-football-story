import streamlit as st

st.set_page_config(page_title="Conclusion", layout="wide")

# ── Header ────────────────────────────────────────────────────────────────────

st.title("Conclusion: The Premier League's Closed Door")

st.divider()

# ── Opening summary ───────────────────────────────────────────────────────────

st.write(
    "Six teams. Two seasons. One outcome. The data from 2023–24 and 2024–25 does not "
    "tell six separate stories of teams that were unfortunate, undercoached, or caught "
    "by a bad run of fixtures. It tells one story, repeated twice, in almost identical "
    "numbers: promoted teams concede too many, score too few, and fall behind too early "
    "to ever recover."
)

st.write(
    "The two findings of this analysis point to structural causes rather than "
    "incidental ones. The defensive and attacking collapse — an average of 85.8 goals "
    "conceded versus 58.9 for surviving sides, and a goals-per-game rate barely half "
    "that of the league's top teams — reflects the gap in squad quality and tactical "
    "organisation between Championship champions and established Premier League clubs. "
    "The early-season collapse — an average of just 4.8 points from the first ten "
    "games — reflects the speed and physicality of the Premier League, which gives "
    "newly promoted players no adjustment period. The matchweek line charts make this "
    "visible in the starkest possible terms: a flat line hugging zero from August to "
    "May, while the league's best teams spike repeatedly to five and six goals a week."
)

st.divider()

# ── Is this trend getting worse? ──────────────────────────────────────────────

st.markdown("## Is This Trend Getting Worse?")

st.write(
    "Across the two seasons studied here, the pattern held with remarkable precision. "
    "Both sets of promoted teams finished in the bottom three. Both sets were separated "
    "from the survival line by an average of more than 18 points. The specific numbers "
    "varied — Sheffield United's 16 points were historically bad, while Leicester's "
    "25 might have been enough to survive in a different era — but the outcome was "
    "identical. Whether this represents a permanent feature of the modern Premier "
    "League, accelerated by the financial gap between the top flight and the "
    "Championship, or whether it is a temporary cluster, is a question that the "
    "coming seasons will answer."
)

st.divider()

# ── What would it take? ───────────────────────────────────────────────────────

st.markdown("## What Would It Take for a Promoted Team to Survive?")

st.write(
    "The data provides a clear answer. A promoted team that wants to stay up needs "
    "to concede fewer than 65 goals — the mid-table survivor threshold — which "
    "requires defensive organisation and goalkeeper quality that most Championship "
    "sides simply do not possess. They need to start fast, accumulating at least "
    "10 points in their first ten games to stay within striking distance of the "
    "pack. And they need to score consistently — not at the level of Liverpool or "
    "Arsenal, but enough to avoid the near-zero matchweek tallies that define the "
    "relegated teams' line charts across both seasons."
)

st.write(
    "None of the six teams in this study achieved more than one of those benchmarks "
    "in any sustained way. Until promoted clubs can close the preparation gap — "
    "through smarter recruitment, earlier pre-season planning calibrated to Premier "
    "League opponents, or structural investment before promotion is confirmed — "
    "the bottom three of the Premier League table will keep writing itself."
)

st.divider()

# ── Closing line ──────────────────────────────────────────────────────────────

st.markdown(
    "*The Championship is excellent at producing promoted teams. "
    "The Premier League is excellent at sending them back.*"
)





