# Design notes and assessment answers

These notes preserve the original project's design decisions and assessment answers.

## Assessment Questions

### 1. How are employees, brands, processes and pods related?

In this project, one employee can work for multiple brands and one brand can have multiple processes. To manage these relationships, I used SQLite as a relational database.

Every employee belongs to a pod and each pod has a team leader. The `brand_processes` table connects brands with their processes and stores their operating rules and staffing requirements.

I used the `assignments` table to connect employees with brand processes through a many-to-many relationship. This means multiple employees can work on the same process and one employee can also handle multiple processes. There are separate tables for leaves, holidays, staffing requirements and roster records.

### 2. How does the roster generation logic work?

Before generating a roster, we need to check employee availability and staffing requirements for each process.

First, the scheduler collects the required data from the database and assigns daily work statuses based on employee leaves, holidays and weekly-off preferences.

If there is a staffing shortage, the scheduler tries to adjust weekly offs within the same week without creating another shortage. For this, I used a greedy approach.

Once the roster is generated, it is saved in the database and the validator checks for any remaining conflicts, which the manager can review.

### 3. How does the system handle single-resource and multi-resource brands?

A single-resource brand depends on one employee, whereas a multi-resource brand has multiple employees assigned to it.

If an employee is unavailable, the system checks whether the available employees can meet the minimum staffing requirement for each process. Employees with overlapping assignments are not counted as confirmed coverage for the affected processes.

### 4. What happens when the only assigned employee becomes unavailable?

In this situation, the system checks whether any other assigned employee is available to handle the process.

If no employee is available, it generates a Zero Coverage conflict and marks it as critical. The manager can then assign a backup employee or change the resource assignments without overriding approved leaves or mandatory restrictions.

### 5. How are scheduling conflicts and insufficient staffing handled?

Even after generating a roster, there can be some problems like staffing shortages, overlapping shifts or employee unavailability. To identify these problems, I created a separate validation module.

The system detects the following conflicts:

- Zero Coverage
- Insufficient Staffing
- Shift Overlap
- Availability Violation
- Missing Roster
- Multiple Brand Impact
- Weekly Off Preference Changed
- Weekly Rest Violation

I divided these conflicts into two categories, Critical and Warning. Critical conflicts need to be resolved before approving the roster, while warnings need to be reviewed. The Conflict Reports page shows the reason for the conflict, affected employee, brand, process and suggested action.

### 6. Which decisions are automated and which remain under human control?

According to me, automating everything is not a good idea in this type of application because there are some situations where a manager needs to make the decision.

For example, if an employee is unavailable and there is no backup employee, the system can identify the problem but the manager should decide how to handle it.

So in this project, I automated things like roster generation, weekly-off adjustments, coverage calculation and conflict detection. Things like assigning employees to brands, setting staffing requirements and making manual changes are under the manager's control.

I also added an Impact Analysis feature where the manager can see what will happen if a particular change is made to the roster. It compares the conflicts before and after the change.

The reason behind adding this feature was to help the manager understand the impact before saving any changes.

### 7. How would the system scale if the number of employees and brands doubled?

If the number of employees and brands doubles, the system will have more data to process and more conflicts to check.

Since I divided the project into separate modules, adding more employees, brands and processes does not require changing the entire application.

However, I would need to improve some areas like database queries and the scheduling algorithm. I would also add database indexes to improve query performance.

Currently, I am using SQLite, but for a larger application with multiple users, I would prefer PostgreSQL. I would also explore constraint-based scheduling to handle more complex scheduling requirements.

### 8. If I had one additional week to work on this, what would I improve first?

If I had one more week to work on this project, the first thing I would improve is the scheduling algorithm because the current algorithm can generate a roster but cannot resolve all the conflicts.

I would also like to add a feature that suggests backup employees whenever there is a staffing shortage.

Some other improvements would be:

- Better distribution of weekly offs.
- User login and role-based access.
- Maintaining a history of roster changes.
- Permanent cloud database storage using PostgreSQL.
- Better employee rest and availability checks.
- Support for multiple users.
- More testing with different scheduling situations.

My main priority would be reducing conflicts and making the application more suitable for actual business use.
