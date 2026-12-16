"""Check the main Streamlit workflow against an isolated sample database."""

from pathlib import Path

import streamlit as st
from streamlit.testing.v1 import AppTest

import database


def test_sample_roster_pages(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_NAME", tmp_path / "demo.db")
    app_path = Path(__file__).resolve().parents[1] / "app.py"
    st.cache_resource.clear()
    try:
        app = AppTest.from_file(str(app_path), default_timeout=45).run()
        assert not app.exception
        assert app.title[0].value == "Dashboard"

        def open_page(name):
            app.sidebar.radio[0].set_value(name).run()
            assert not app.exception, [err.message for err in app.exception]

        for name in ("Employees", "Brands & Processes", "Pods & Teams", "Leave & Holidays"):
            open_page(name)

        employee = next(item for item in app.selectbox if item.label == "Employee")
        assert "Rahul Sharma" in employee.options

        open_page("Generate Roster")
        generate = next(b for b in app.button if b.label == "Generate Roster")
        generate.click().run()
        assert not app.exception, [err.message for err in app.exception]
        assert any("930 records" in msg.value for msg in app.success)
        assert len(app.dataframe) >= 2

        open_page("Edit Roster")
        assert any(item.label == "New Status" for item in app.selectbox)

        open_page("Conflict Reports")
        total = next(item for item in app.metric if item.label == "Total Conflicts")
        assert int(total.value) > 0
    finally:
        st.cache_resource.clear()
