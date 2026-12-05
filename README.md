# VisitorLens

A portfolio visitor tracking and analytics system built in Python.

A small script on each portfolio page calls a Flask API hosted on Render.
The API saves the visit in SQLite, and a Tkinter desktop dashboard shows the
statistics and emails reports.

## Architecture

```
Portfolio website  (tracking <script>)
        |
        v
Flask API on Render        api/server.py
        |
TrackerService -> DatabaseManager -> SQLite
        |
StatsService  ->  /stats, /recent (JSON)
        |
        v
Tkinter dashboard          ui/dashboard.py
  RemoteStatsService  (reads the Render API)
  ReportService       (builds and emails the report)
  SettingsManager     (settings.json)
```

## Project structure

```
VisitorLens/
├── api/server.py                     Flask API: /track /stats /recent /health
├── config/settings_manager.py        Loads and saves settings.json
├── database/db_manager.py            SQLite queries
├── models/visit.py                   Visit model
├── services/tracker_service.py       Records a visit
├── services/stats_service.py         Statistics from the local database
├── services/remote_stats_service.py  Statistics from the Render API
├── services/report_service.py        Builds and emails the report
├── ui/dashboard.py                   Tkinter dashboard
├── main.py                           Starts the dashboard
├── send_report.py                    Sends the report from the command line
├── run_server.py                     Runs the API locally (port 8000)
└── render_start.py                   Entry point for gunicorn on Render
```

## Features

- Visit tracking per page, with timestamp and visitor IP
- Total visits, unique visitors, visits today, most viewed page
- Page views with percentage bars
- Recent visits table
- Refresh button, plus auto-refresh every minute
- Tracking script generator with copy buttons
- Settings saved in `settings.json`
- Email report: send now, preview, or send automatically once a day

## Setup

```
python -m pip install -r requirements.txt
copy .env.example .env
python main.py
```

Open `.env` and set `VISITORLENS_API_URL` to your API on Render, e.g.
`https://visistorlens-2.onrender.com`. The dashboard uses it until you save
a different API URL in the Settings tab.

Tkinter, sqlite3, smtplib and urllib come with Python, so only Flask and
gunicorn need to be installed.

To run the API on your own computer instead of Render:

```
python run_server.py
```

Then set **API URL** in Settings to `http://127.0.0.1:8000`.
Leave API URL empty to read the local `data/visitorlens.db` directly.

## API endpoints

| Endpoint | Purpose |
|---|---|
| `GET /track?page=Projects` | Record a visit |
| `GET /stats?pages=Projects,Resume,Contact` | Summary statistics (JSON) |
| `GET /recent?limit=10` | Latest visits (JSON) |
| `GET /health` | Health check for UptimeRobot |

## Single-page websites

The scripts from the generator run once, when the browser loads the page.
If a website switches pages without reloading (it fetches the next page and
swaps the content in), call the tracking `fetch` again every time the page
changes, from the code that does the switch.

## Email reports

1. Turn on 2-Step Verification for the Gmail account that will send reports.
2. Create an App Password: Google Account > Security > App passwords.
3. In the dashboard, open **Settings** and fill in Report email, Sender Gmail
   and App password, then click **Save Settings**.
4. Click **Send Report** on the Overview tab.

`settings.json` holds the app password, so it is listed in `.gitignore`.

For a daily report while the dashboard is closed, schedule
`python send_report.py` with Windows Task Scheduler.

## Keeping Render awake (UptimeRobot)

Render's free plan sleeps after 15 minutes without traffic, and the first
visit after that takes about 50 seconds.

1. Sign up at https://uptimerobot.com (free).
2. Click **Add New Monitor**.
3. Monitor type: **HTTP(s)**.
4. URL: `https://visistorlens-2.onrender.com/health`
5. Monitoring interval: **5 minutes**.
6. Click **Create Monitor**.

## Deploying on Render

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn render_start:app`

Note: on the free plan the Render disk is temporary, so the SQLite database
is reset whenever the service is redeployed or restarted.
