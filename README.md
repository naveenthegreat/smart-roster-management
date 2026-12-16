# Smart Roster Management System

A Python and Streamlit application for planning employee schedules across teams, brands and business processes. It generates monthly rosters, identifies coverage gaps and helps managers review schedule changes before saving them.

[Try the live demo](https://smart-roster-management-system.streamlit.app/) · [Report a bug](https://github.com/naveenthegreat/smart-roster-management/issues/new) · [Contributing](CONTRIBUTING.md)

> The demo is for evaluation with fictional data only. The application does not yet include authentication, access control or a production-grade shared database. Do not enter real employee records into a public deployment.

## Features

- Manage employees, operational pods, brands, processes and staffing requirements.
- Record approved leaves, holidays, weekly offs and employee availability.
- Generate a monthly roster using a rule-based scheduler.
- View schedules by company, pod, brand, process or employee.
- Flag zero coverage, insufficient staffing, overlapping assignments, availability violations and weekly rest issues.
- Preview the impact of manual roster changes before saving them.
- Download roster and conflict reports as CSV files.

## Quick start

Use Python 3.12, Git and a virtual environment.

```bash
git clone https://github.com/naveenthegreat/smart-roster-management.git
cd smart-roster-management
python -m venv .venv
```

Activate the environment using the appropriate command:

| Platform | Command |
| --- | --- |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |
| macOS or Linux | `source .venv/bin/activate` |

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open http://localhost:8501. On first startup, the application creates a local SQLite database (`roster.db`) and adds fictional sample data. The database is excluded from version control.

### Try your first roster

1. Open **Dashboard** and review the example workforce.
2. In **Generate Roster**, select December of the year the database was first seeded and generate a roster.
3. Review coverage and open **Conflict Reports** to see why some assignments need attention.
4. Open **Edit Roster**, preview a change and review new or resolved conflicts.
5. Download a roster or conflict report as CSV.

The seed includes 30 employees, 25 brands, 5 pods, 4 process types, 60 brand processes and 66 resource assignments. Some assignments intentionally overlap so you can explore conflict handling. Generating an existing month's roster replaces that month's saved entries and manual changes.

## Roster statuses

| Code | Meaning |
| --- | --- |
| W | Working |
| O | Weekly off |
| L | Approved leave |
| H | Public holiday |
| C | Compensatory off |
| U | Unavailable |

## How it works

```mermaid
flowchart LR
    A[SQLite workforce data] --> B[Rule-based scheduler]
    B --> C[Monthly roster]
    C --> D[Coverage and conflict validation]
    D --> E[Manager review and CSV export]
    E --> F[Preview manual edits]
    F --> C
```

| Module | Responsibility |
| --- | --- |
| `app.py`, `views/` | Streamlit interface and navigation |
| `database.py`, `seed_data.py` | SQLite tables and fictional examples |
| `scheduler.py` | Monthly roster generation and staffing rules |
| `coverage_engine.py` | Detect conflicting shift assignments |
| `validator.py` | Staffing, availability and conflict reports |
| `roster_editor.py` | Preview and safely save manual roster changes |
| `tests/` | Unit and database integration tests |

The scheduler gives priority to approved leave and applicable holidays, then assigns preferred weekly offs. It tries moving a weekly off within the same week when doing so avoids a staffing shortage. The validator independently reports unresolved problems, including overlapping shifts. It is not a global optimization solver: managers must review conflicts before approving schedules.

For database relationships, design decisions and the original assessment answers, see [design notes](docs/design-notes.md).

## Tests

Run from the repository root:

```bash
python -m pytest -q
```

Tests cover calendar rules, required staffing, zero coverage, overlapping shifts, rest days, conflict comparison and the roster generation/editing workflow. The integration test uses a temporary SQLite database, not your application's existing database.

## Roadmap

- Suggest qualified backup employees when coverage is insufficient.
- Improve scheduling optimization and weekly rest checks across month boundaries.
- Add authentication, role-based access and a roster change history.
- Support persistent multi-user storage.
- Expand UI, performance and scheduling edge-case tests.

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) for local setup, testing and contribution guidelines and [SECURITY.md](SECURITY.md) for responsible reporting. Contributions and real-world feedback are welcome; please use fictional or anonymized examples.

## License

A license has not yet been selected. Contact the maintainer before distributing or reusing the source.

## Author

Naveen Kumar Sharanappa Nayak
