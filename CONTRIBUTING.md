# Contributing

Thanks for helping improve Smart Roster Management System.

## Find something to work on

- Report reproducible bugs with the month, scheduling rules, expected result and actual result.
- Suggest features by explaining the workforce scheduling problem they would solve.
- Discuss larger changes in an issue before implementing them.

## Set up the project

1. Follow the [README quick start](README.md#quick-start).
2. Create a branch describing your change.
3. Add or update tests that cover the behavior you change.
4. Run `python -m pytest -q` from the repository root.
5. Run the application locally and verify affected screens with fictional data.
6. Open a pull request explaining the change, testing performed and any limitations.

## Code guidelines

- Keep UI code in `views/` and scheduling or validation logic in the core modules.
- Use parameterized SQL values and preserve foreign key checks.
- Keep approved leaves and mandatory holidays protected.
- Include tests for boundary conditions, closed processes, staffing rules and overlapping shifts.
- Make small, focused changes rather than large unrelated rewrites.
- Do not commit local SQLite databases, real employee information, credentials or access tokens.

A contribution should be reviewed before merging. Include instructions for reproducing and verifying behavior in your pull request.
