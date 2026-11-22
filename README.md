<<<<<<< HEAD
# SnapClass

SnapClass is a Streamlit attendance app with teacher and student portals. Teachers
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
=======
# SmartAtten
>>>>>>> 93566f909816da061ab13d79d9ecdf9aa1f40d3b
