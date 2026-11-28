# Digital Security Lab

A single Flask/WSGI showcase that brings together the Photo Forensics and Sentinel
Malware Analysis applications while keeping their routes, templates, and data
separate.

## Run locally

1. Use Python 3.10 or newer. Install the dependencies:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Set `VT_API_KEY` if you want to use Sentinel's VirusTotal lookups. Set
   `PHOTO_FORENSICS_SECRET_KEY` to a persistent random secret if Photo Forensics
   login sessions should survive server restarts.

3. Start the combined server:

   ```powershell
   python app.py
   ```

4. Open <http://127.0.0.1:5000>.

The Photo Forensics workspace is mounted at `/photo-forensics/`; Sentinel is at
`/sentinel/`. The original project folders and their feature pages are kept
separate.

## Deploy from GitHub

The root folder is the combined app. Push it to a GitHub repository, then create
a Render web service from that repository and use the included `render.yaml`
Blueprint. It installs `requirements.txt` and starts the app with
`gunicorn app:application`. Render generates the Flask secret keys; add `VT_API_KEY`
as an environment variable in Render if VirusTotal lookups are needed.

The ignore rules keep virtual environments, environment files, local databases,
uploads, and generated reports out of Git. `SentinelSecurity/threats.db` is kept
because Sentinel uses it as its threat catalog.

By default, files written by the deployed app (including SQLite databases,
uploads, and reports) are on Render's ephemeral filesystem and may be lost on
restart or redeploy. Configure persistent storage before using the deployment
for data that must be retained. Do not deploy sensitive or personal data without
permission.

## Data locations

- Photo Forensics user and investigation records: `instance_data/photo_forensics.db`
- Sentinel scan history: `SentinelSecurity/scanner.db`
- Uploaded files and generated reports stay in their respective project folders.

Do not upload files containing sensitive or personal information to a public
deployment unless you have permission to process them.
