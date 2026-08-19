"""
Bonus: minimal Flask app that hosts the voltage analysis online.

Deploy for free on Render.com or PythonAnywhere:
  Render:          New Web Service -> connect repo -> Start command:
                    gunicorn app:app
  PythonAnywhere:  upload the files, set this as the WSGI app.

Locally:
    pip install flask
    python app.py
    open http://127.0.0.1:5000
"""

from flask import Flask, render_template_string, send_file
from voltage_analysis import (
    load_data, collapse_duplicate_timestamps, add_moving_average,
    plot_chart, find_local_peaks_and_lows, find_below_20,
    find_downward_slope_acceleration,
)
import io

app = Flask(__name__)

PAGE = """
<!doctype html>
<title>GreenCell Voltage Analysis</title>
<h1>GreenCell Mobility &mdash; Voltage Analysis</h1>
<img src="/chart.png" style="max-width:100%">
<h2>Summary</h2>
<ul>
  <li>Rows analyzed: {{ n }}</li>
  <li>Local peaks/lows detected: {{ peaks }}</li>
  <li>Instances below 20V: {{ below20 }}</li>
  <li>Accelerating-downslope points (bonus): {{ accel }}</li>
</ul>
"""


def _analysis():
    raw = load_data()
    clean = collapse_duplicate_timestamps(raw)
    return add_moving_average(clean)


@app.route("/")
def home():
    df = _analysis()
    peaks_lows = find_local_peaks_and_lows(df)
    below20 = find_below_20(df)
    accel = find_downward_slope_acceleration(df)
    return render_template_string(
        PAGE, n=len(df), peaks=len(peaks_lows),
        below20=len(below20), accel=len(accel),
    )


@app.route("/chart.png")
def chart():
    df = _analysis()
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(df["Timestamp"], df["Voltage"], linewidth=0.8, label="Voltage (raw)")
    ax.plot(df["Timestamp"], df["MA_5D"], linewidth=2, label="5-Day Moving Average")
    ax.legend()
    ax.set_xlabel("Timestamp")
    ax.set_ylabel("Voltage")

    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=120)
    plt.close(fig)
    buf.seek(0)
    return send_file(buf, mimetype="image/png")


if __name__ == "__main__":
    app.run(debug=True)
