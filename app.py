import streamlit as st

st.set_page_config(page_title="Promoted and Doomed", layout="wide")

st.title("Promoted and Doomed: The Premier League's Newcomer Curse")

st.markdown(
    "A data story exploring why every newly promoted team in the last two "
    "Premier League seasons was immediately relegated — and what the numbers "
    "reveal about the structural gap between the Championship and the top flight."
)

st.write("Navigate through the story using the pages in the sidebar:")

st.markdown(
    "- **Introduction**: Meet the six promoted teams and see where they finished.\n"
    "- **Methodology & Story**: The two key findings — defensive collapse and early-season doom.\n"
    "- **Explore**: An interactive dashboard to investigate the full dataset yourself.\n"
    "- **Conclusion**: What the pattern means and whether it is getting worse."
)

st.info(
    "**Dataset:** English Premier League match records, 2023–24 and 2024–25 seasons — "
    "760 matches, 23 teams, derived using Python (pandas) and visualised with Altair."
)
