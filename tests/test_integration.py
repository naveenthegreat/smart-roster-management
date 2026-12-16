"""Exercise the seeded application without touching the user's database."""

from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import database
from roster_editor import check_edit_allowed, preview_roster_change, update_roster_status
from scheduler import generate_roster, get_roster_view
from seed_data import seed_database
from validator import validate_roster


def test_generate_validate_and_edit_on_temporary_database():
    year = date.today().year
    month = 12
    approved_leave = f"{year}-12-04"

    with TemporaryDirectory() as directory:
        with patch.object(database, "DB_NAME", Path(directory) / "test.db"):
            seed_database()
            seed_database()  # Repeated startup must not duplicate sample data.
            result = generate_roster(year, month)

            assert len(result) == 30 * 31
            assert not result.duplicated(["employee_id", "work_date"]).any()
            assert set(result["status"]) <= {"W", "O", "L", "H", "C", "U"}
            assert len(get_roster_view(year, month)) == 30

            leave = result.loc[
                (result["employee_id"] == 1)
                & (result["work_date"] == approved_leave), "status"
            ].item()
            assert leave == "L"
            assert not check_edit_allowed(1, approved_leave, "W")[0]

            conflicts = validate_roster(year, month)
            assert not conflicts.empty
            assert "Missing Roster" not in set(conflicts["conflict_type"])
            assert "Availability Violation" not in set(conflicts["conflict_type"])

            working = result.loc[result["status"] == "W"].iloc[0]
            employee_id = int(working["employee_id"])
            work_date = working["work_date"]
            preview = preview_roster_change(year, month, employee_id, work_date, "O")
            assert preview["current_status"] == "W"
            assert preview["new_status"] == "O"
            assert update_roster_status(employee_id, work_date, "O", "W")

            # Stale preview must not overwrite a later update.
            try:
                update_roster_status(employee_id, work_date, "W", "W")
            except ValueError:
                pass
            else:
                raise AssertionError("Stale preview was accepted")

            # Regeneration replaces the month, without duplicating records.
            assert len(generate_roster(year, month)) == 30 * 31
