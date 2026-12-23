# SmartAtten

SmartAtten is a Streamlit attendance app with teacher and student portals. Teachers
can manage subjects, take attendance from classroom photos or recorded audio, and
review attendance records. Students can enroll in subjects and view their
attendance.

## Requirements

- Python 3.11
- A Supabase project with the tables and columns listed below
- The project dependencies from `requirements.txt`

## Run locally (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .streamlit\secrets.toml.example .streamlit\secrets.toml
```

Edit `.streamlit\secrets.toml` and set `SUPABASE_URL` to the Project URL shown
in the Supabase dashboard and `SUPABASE_KEY` to the project's anon/public key.
Do not commit `secrets.toml`, and do not put a service-role key in the app's
secrets.

Start the app:

```powershell
streamlit run app.py
```

## Deployment and CI/CD

The production app is hosted on [Streamlit Community Cloud](https://smartatten-sanjana012.streamlit.app/).
Connect the GitHub repository to the app in Community Cloud and set its deployment
branch to `main`. Community Cloud redeploys when that branch changes, so it handles
CD by syncing the connected repository; there is no supported Community Cloud
deployment action/API for GitHub Actions to invoke.

The GitHub Actions workflow at `.github/workflows/ci.yml` runs on pushes to `main`,
pull requests targeting `main`, and manual dispatch. It installs the dependencies,
checks Python syntax/undefined names, and runs tests on Python 3.11. Note that
Community Cloud deploys from its connected branch independently of the Actions
result; a failing CI run does not automatically block a Community Cloud deploy.

Configure `SUPABASE_URL` and `SUPABASE_KEY` in the app's Community Cloud secrets
settings. Keep credentials out of the repository and GitHub workflow files.

## Supabase data model

The app expects these tables and fields:

- `teachers`: `teacher_id`, `username`, `password`, `name`
- `students`: `student_id`, `name`, `face_embedding`, `voice_embedding`
- `subjects`: `subject_id`, `subject`, `name`, `section`, `teacher_id`
- `subject_students`: `student_id`, `subject_id`
- `attendance_logs`: `student_id`, `subject_id`, `timestamp`, `is_present`

`face_embedding` and `voice_embedding` store numeric arrays. The app hashes
teacher passwords with bcrypt before storing them.

## Security note

Teacher login is currently implemented in the app rather than through Supabase
Auth. Before exposing this app publicly, configure least-privilege database
access and Row Level Security policies for every table. The current client-side
role checks are not a substitute for database authorization.

## Tests

Run the standard-library unit tests with:

```powershell
python -m unittest discover -s tests -v
```
