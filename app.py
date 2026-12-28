from flask import Flask, render_template
from data import load_data

app = Flask(__name__)


def time_slot(hour):
    if 5 <= hour < 12:
        return "morning"
    if 12 <= hour < 17:
        return "afternoon"
    if 17 <= hour < 21:
        return "evening"
    return "night"


@app.route("/")
def home():
    df = load_data()

    # cards
    stats = {
        "Total reels": len(df),
        "Total views": f"{df['views'].sum():,}",
        "Median views": f"{df['views'].median():,.0f}",
        "Best reel": f"{df['views'].max():,}",
    }

    # top 10
    top = df.nlargest(10, "views").to_dict("records")

    # month chart
    month = df.groupby("month")["views"].median().round().astype(int)

    # time slot chart
    df["slot"] = df["hour"].apply(time_slot)
    slot = df.groupby("slot")["views"].agg(["median", "count"])
    slot = slot.reindex(["morning", "afternoon", "evening", "night"]).dropna()


    recent = df[df["month"].isin(["2026-11", "2026-12"])]
    topic = recent.groupby("topic")["views"].agg(["median","count"])


    charts = {
        "month_labels": month.index.tolist(),
        "month_values": month.tolist(),
        "slot_labels": [f"{name} ({int(row['count'])} reels)" for name, row in slot.iterrows()],
        "slot_values": slot["median"].round().astype(int).tolist(),
        "topic_labels": [f"{name} ({int(row['count'])} reels)" for name, row in topic.iterrows()],
        "topic_values": topic["median"].round().astype(int).tolist(),
    }

    return render_template("index.html", stats=stats, top=top, charts=charts)


if __name__ == "__main__":
    app.run(debug=True)