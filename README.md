# GreenCell Mobility — Data Visualization Assignment
Vipin Kumar Jaiswal

## What's in this folder

| File | What it is |
|---|---|
| GreenCell_Voltage_Analysis.xlsx | Excel: Voltage vs Timestamp chart with trendline |
| GreenCell_Assignment_Writeup.docx | Write-up: interpretation + explanation of every part |
| voltage_analysis.py | Main Python script (pandas/matplotlib/scipy) |
| Sample_Data.csv | Original data (copied in so the script runs standalone) |
| voltage_chart.png | Output chart: raw data + 5-day moving average |
| local_peaks_and_lows.csv | Output: local peaks/troughs table |
| below_20_instances.csv | Output: rows where Voltage < 20 (empty — min value is 25) |
| downward_slope_acceleration.csv | Bonus output: accelerating-downslope points |
| app.py | Bonus: Flask app that serves the analysis as a webpage |
| requirements.txt | Python packages needed for app.py |

## How to run the analysis script

1. Install Python 3.9+ if you don't have it.
2. Open a terminal in this folder and install dependencies:

   ```
   pip install pandas numpy scipy matplotlib
   ```

3. Run:

   ```
   python voltage_analysis.py
   ```

4. It reads `Sample_Data.csv` and (re)generates:
   - `voltage_chart.png`
   - `local_peaks_and_lows.csv`
   - `below_20_instances.csv`
   - `downward_slope_acceleration.csv`

## How to run the bonus Flask app (locally)

1. Install dependencies:

   ```
   pip install -r requirements.txt
   ```

2. Run:

   ```
   python app.py
   ```

3. Open **http://127.0.0.1:5000** in your browser — it shows the chart and a summary of the findings.

## How to deploy it publicly (for the bonus "host it" point)

**Option A — Render.com (free tier)**
1. Push this folder to a GitHub repo.
2. On render.com: New → Web Service → connect the repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Deploy — Render gives you a public URL.

**Option B — PythonAnywhere (free tier)**
1. Create an account, upload these files (Files tab).
2. Create a new Flask web app in the Web tab, point it at `app.py`.
3. Reload the app — PythonAnywhere gives you a public URL (yourname.pythonanywhere.com).

## Notes / assumptions made
- "5-day moving average" was implemented as a real calendar 5-day rolling window
  (`rolling('5D')`), not a fixed row count — since the brief's example figure used a
  1000/5000-row window but the assignment text says "5 day."
- "Downward slope accelerates" was defined as: within a run of consecutive falling
  points, the point where the drop from one step to the next is bigger than the
  drop before it.
- The dataset's minimum Voltage is 25, so it never actually goes below 20 —
  `below_20_instances.csv` is correctly empty, not a bug.
