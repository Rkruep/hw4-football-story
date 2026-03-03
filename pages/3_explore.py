import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(page_title="Explore", layout="wide")

# ── Header ────────────────────────────────────────────────────────────────────

st.title("Explore the Data")

st.write(
    "The three findings in this story represent a guided analysis, but the data "
    "contains far more than any single narrative can capture. Use the interactive "
    "dashboard below to explore the full two-season dataset yourself."
)

st.write("Some questions worth investigating:")

st.markdown(
    "- How does Liverpool's dominant 2024–25 title campaign look in terms of "
    "home vs. away points compared to their 2023–24 third-place finish?\n"
    "- Which promoted team showed the most shots-on-target relative to their "
    "goals scored — were any of them unlucky, or was the conversion rate "
    "consistent with the rest of their performance?\n"
    "- Did any mid-table team show a matchweek trend similar to the promoted "
    "teams early in the season, before recovering?"
)

st.markdown(
    "*Click any team in the bump chart to highlight it across all views. "
    "Use the metric dropdown to switch between Goals, Shots, Shots on Target, "
    "and Corners across both Q2 and Q3 simultaneously. "
    "Click again to deselect, or Shift+click to compare multiple teams.*"
)

st.divider()

# ── Data Loading ──────────────────────────────────────────────────────────────

@st.cache_data
def load_data():
    pl_2324 = pd.read_csv("PL-season-2324.csv")
    pl_2425 = pd.read_csv("PL-season-2425.csv")
    pl_2324["Season"] = "2023-24"
    pl_2425["Season"] = "2024-25"
    df = pd.concat([pl_2324, pl_2425], ignore_index=True)
    return df, pl_2324, pl_2425

df, pl_2324, pl_2425 = load_data()

# ── Standings ─────────────────────────────────────────────────────────────────

@st.cache_data
def compute_standings(season_df, season_label):
    records = []
    for _, row in season_df.iterrows():
        home, away = row["HomeTeam"], row["AwayTeam"]
        result = row["FTR"]
        hg, ag = row["FTHG"], row["FTAG"]
        records.append({
            "Team": home, "Season": season_label,
            "Points": 3 if result == "H" else (1 if result == "D" else 0),
            "Wins":   int(result == "H"), "Draws": int(result == "D"),
            "Losses": int(result == "A"), "GF": hg, "GA": ag,
        })
        records.append({
            "Team": away, "Season": season_label,
            "Points": 3 if result == "A" else (1 if result == "D" else 0),
            "Wins":   int(result == "A"), "Draws": int(result == "D"),
            "Losses": int(result == "H"), "GF": ag, "GA": hg,
        })
    s = pd.DataFrame(records).groupby(["Team", "Season"]).sum().reset_index()
    s["GD"] = s["GF"] - s["GA"]
    s = s.sort_values(["Points", "GD"], ascending=[False, False])
    s["Position"] = range(1, len(s) + 1)
    return s

standings_2324 = compute_standings(pl_2324, "2023-24")
standings_2425 = compute_standings(pl_2425, "2024-25")
standings = pd.concat([standings_2324, standings_2425], ignore_index=True)

# ── Home / Away ───────────────────────────────────────────────────────────────

@st.cache_data
def compute_home_away(df):
    home_df = df[["HomeTeam","Season","FTHG","FTAG","FTR","HS","HST","HC"]].copy()
    home_df.columns = ["Team","Season","GF","GA","FTR","Shots","ShotsOnTarget","Corners"]
    home_df["Venue"]  = "Home"
    home_df["Points"] = home_df["FTR"].map({"H": 3, "D": 1, "A": 0})
    home_df["Wins"]   = (home_df["FTR"] == "H").astype(int)

    away_df = df[["AwayTeam","Season","FTAG","FTHG","FTR","AS","AST","AC"]].copy()
    away_df.columns = ["Team","Season","GF","GA","FTR","Shots","ShotsOnTarget","Corners"]
    away_df["Venue"]  = "Away"
    away_df["Points"] = away_df["FTR"].map({"A": 3, "D": 1, "H": 0})
    away_df["Wins"]   = (away_df["FTR"] == "A").astype(int)

    return (
        pd.concat([home_df, away_df], ignore_index=True)
        .groupby(["Team", "Season", "Venue"])
        .agg(
            Points=("Points", "sum"), Wins=("Wins", "sum"),
            Goals=("GF", "sum"),     Shots=("Shots", "sum"),
            ShotsOnTarget=("ShotsOnTarget", "sum"), Corners=("Corners", "sum"),
        )
        .reset_index()
    )

home_away = compute_home_away(df)

# ── Matchweek ─────────────────────────────────────────────────────────────────

@st.cache_data
def compute_matchweek(df):
    df = df.copy()
    df["Date_dt"] = pd.to_datetime(df["Date"], dayfirst=True)
    df_sorted = df.sort_values(["Season", "Date_dt"]).copy()
    df_sorted["Matchweek"] = df_sorted.groupby("Season").cumcount() // 10 + 1

    home_m = df_sorted[["Season","Matchweek","HomeTeam","FTHG","HS","HST","HC"]].copy()
    home_m.columns = ["Season","Matchweek","Team","Goals","Shots","ShotsOnTarget","Corners"]

    away_m = df_sorted[["Season","Matchweek","AwayTeam","FTAG","AS","AST","AC"]].copy()
    away_m.columns = ["Season","Matchweek","Team","Goals","Shots","ShotsOnTarget","Corners"]

    return pd.concat([home_m, away_m], ignore_index=True)

team_mw = compute_matchweek(df)

# ── Dashboard ─────────────────────────────────────────────────────────────────

# Shared team ordering
order_2425      = standings_2425.sort_values("Position")["Team"].tolist()
order_2324_only = [t for t in standings_2324.sort_values("Position")["Team"].tolist()
                   if t not in order_2425]
team_order = order_2425 + order_2324_only

# Shared selections and parameters
team_select = alt.selection_point(fields=["Team"], on="click", toggle=True)

metric_param = alt.param(
    name="metric",
    value="Goals",
    bind=alt.binding_select(
        options=["Goals", "Shots", "ShotsOnTarget", "Corners"],
        labels=["Goals Scored", "Total Shots", "Shots on Target", "Corners Won"],
        name="Select Metric:  ",
    ),
)

season_palette = alt.Scale(domain=["2023-24", "2024-25"], range=["#5778a4", "#e49444"])
venue_palette  = alt.Scale(domain=["Home", "Away"],       range=["#2ecc71", "#e74c3c"])

def season_color():
    return alt.condition(
        team_select,
        alt.Color("Season:N", scale=season_palette, legend=alt.Legend(title="Season")),
        alt.value("lightgrey"),
    )

highlight_opacity = alt.condition(team_select, alt.value(1.0), alt.value(0.15))

# Q1 — Bump chart + dot plot
bump_lines = alt.Chart(standings).mark_line(strokeWidth=2).encode(
    x=alt.X("Season:O", axis=alt.Axis(title="Season", labelFontSize=12, titleFontSize=13)),
    y=alt.Y("Position:Q",
             scale=alt.Scale(domain=[1, 20]),
             axis=alt.Axis(title="League Position", values=list(range(1, 21)),
                           labelFontSize=11, titleFontSize=13)),
    detail="Team:N",
    color=alt.condition(team_select, alt.value("#666"), alt.value("lightgrey")),
    opacity=highlight_opacity,
).add_params(team_select)

bump_dots = alt.Chart(standings).mark_circle(size=110).encode(
    x="Season:O",
    y="Position:Q",
    color=season_color(),
    opacity=highlight_opacity,
    tooltip=[
        alt.Tooltip("Team:N",     title="Team"),
        alt.Tooltip("Season:N",   title="Season"),
        alt.Tooltip("Position:Q", title="Final Position"),
        alt.Tooltip("Points:Q",   title="Points"),
        alt.Tooltip("Wins:Q",     title="Wins"),
        alt.Tooltip("GD:Q",       title="Goal Difference"),
    ],
).add_params(team_select)

bump_labels_L = alt.Chart(standings[standings["Season"] == "2023-24"]).mark_text(
    align="right", dx=-10, fontSize=10
).encode(x="Season:O", y="Position:Q", text="Team:N", opacity=highlight_opacity)

bump_labels_R = alt.Chart(standings[standings["Season"] == "2024-25"]).mark_text(
    align="left", dx=10, fontSize=10
).encode(x="Season:O", y="Position:Q", text="Team:N", opacity=highlight_opacity)

bump_chart = (bump_lines + bump_dots + bump_labels_L + bump_labels_R).properties(
    width=310, height=480,
    title=alt.TitleParams(
        text="League Position by Season",
        subtitle="Click a team to highlight across all views",
        fontSize=15, subtitleFontSize=11, anchor="start",
    ),
)

dot_plot = alt.Chart(standings).mark_point(filled=True, size=120).encode(
    x=alt.X("Points:Q",
             scale=alt.Scale(domain=[0, 100]),
             axis=alt.Axis(title="Total Points", labelFontSize=11, titleFontSize=13)),
    y=alt.Y("Team:N", sort=team_order, axis=alt.Axis(title="", labelFontSize=10)),
    color=season_color(),
    opacity=highlight_opacity,
    shape=alt.Shape(
        "Season:N",
        scale=alt.Scale(domain=["2023-24", "2024-25"], range=["circle", "square"]),
        legend=alt.Legend(title="Season"),
    ),
    tooltip=[
        alt.Tooltip("Team:N",   title="Team"),
        alt.Tooltip("Season:N", title="Season"),
        alt.Tooltip("Points:Q", title="Points"),
        alt.Tooltip("Wins:Q",   title="Wins"),
        alt.Tooltip("Draws:Q",  title="Draws"),
        alt.Tooltip("Losses:Q", title="Losses"),
        alt.Tooltip("GD:Q",     title="Goal Difference"),
    ],
).add_params(team_select).properties(
    width=330, height=480,
    title=alt.TitleParams(
        text="Total Points by Team",
        subtitle="Circle = 2023-24  |  Square = 2024-25",
        fontSize=15, subtitleFontSize=11, anchor="start",
    ),
)

q1_row = bump_chart | dot_plot

# Q2 — Attacking performance by matchweek
def make_q2_chart(season_label):
    season_data = team_mw[team_mw["Season"] == season_label]
    return (
        alt.Chart(season_data)
        .mark_line(point=alt.OverlayMarkDef(size=25), strokeWidth=2)
        .encode(
            x=alt.X("Matchweek:O",
                     axis=alt.Axis(title="Matchweek", labelFontSize=10, titleFontSize=13)),
            y=alt.Y("Value:Q",
                     axis=alt.Axis(title="Value", labelFontSize=10, titleFontSize=13)),
            detail="Team:N",
            color=alt.Color("Team:N", legend=None),
            tooltip=[
                alt.Tooltip("Team:N",      title="Team"),
                alt.Tooltip("Matchweek:O", title="Matchweek"),
                alt.Tooltip("Value:Q",     title="Value", format=".1f"),
            ],
        )
        .transform_fold(["Goals", "Shots", "ShotsOnTarget", "Corners"], as_=["Metric", "Value"])
        .transform_filter(alt.datum.Metric == metric_param)
        .transform_filter(team_select)
        .add_params(team_select, metric_param)
        .properties(
            width=330, height=260,
            title=alt.TitleParams(text=f"Season {season_label}", fontSize=14, anchor="start"),
        )
    )

q2_row = make_q2_chart("2023-24") | make_q2_chart("2024-25")

# Q3 — Home vs Away advantage
pts_order_2324 = (
    home_away[home_away["Season"] == "2023-24"]
    .groupby("Team")["Goals"].sum()
    .sort_values(ascending=False).index.tolist()
)
pts_order_2425 = (
    home_away[home_away["Season"] == "2024-25"]
    .groupby("Team")["Goals"].sum()
    .sort_values(ascending=False).index.tolist()
)

def make_q3(season_label, sort_order):
    return (
        alt.Chart(home_away)
        .transform_filter(alt.datum.Season == season_label)
        .transform_fold(["Goals", "Shots", "ShotsOnTarget", "Corners"], as_=["Metric", "Value"])
        .transform_filter(alt.datum.Metric == metric_param)
        .mark_bar(width=14)
        .encode(
            x=alt.X("Team:N",
                     sort=sort_order,
                     scale=alt.Scale(paddingInner=0.4),
                     axis=alt.Axis(title="Team", labelFontSize=10,
                                   labelAngle=-38, titleFontSize=13)),
            y=alt.Y("Value:Q",
                     axis=alt.Axis(title="Value", labelFontSize=10, titleFontSize=13)),
            xOffset=alt.XOffset("Venue:N", sort=["Home", "Away"]),
            color=alt.condition(
                team_select,
                alt.Color("Venue:N", scale=venue_palette, legend=alt.Legend(title="Venue")),
                alt.value("lightgrey"),
            ),
            opacity=highlight_opacity,
            tooltip=[
                alt.Tooltip("Team:N",  title="Team"),
                alt.Tooltip("Venue:N", title="Venue"),
                alt.Tooltip("Value:Q", title="Value"),
                alt.Tooltip("Wins:Q",  title="Wins"),
            ],
        )
        .add_params(team_select, metric_param)
        .properties(
            width=440, height=280,
            title=alt.TitleParams(
                text=f"Home vs Away: Season {season_label}",
                subtitle="Relegated/promoted teams appear in one chart only",
                fontSize=14, subtitleFontSize=10, anchor="start",
            ),
        )
    )

q3_row = make_q3("2023-24", pts_order_2324) | make_q3("2024-25", pts_order_2425)

# Compose full dashboard
dashboard = (
    alt.vconcat(q1_row, q2_row, q3_row, spacing=50)
    .configure_view(strokeWidth=0)
    .configure_axis(grid=True, gridColor="#f0f0f0")
    .configure_title(font="sans-serif")
    .resolve_scale(color="independent")
    .properties(
        title=alt.TitleParams(
            text="English Premier League Interactive Dashboard",
            subtitle="Seasons 2023-24 and 2024-25  |  DATA 227 Winter 2026",
            fontSize=20, subtitleFontSize=13, anchor="middle",
        )
    )
)

# ── Render ────────────────────────────────────────────────────────────────────

st.altair_chart(dashboard, use_container_width=True)
