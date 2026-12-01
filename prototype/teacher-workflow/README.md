# Teacher workflow prototype

A single-file, dependency-free prototype for the first Math Platform teacher workflow pilot.

## Run locally

From the repository root:

```bash
python -m http.server 8080
```

Open:

`http://localhost:8080/prototype/teacher-workflow/`

Alternatively, open `index.html` directly in a browser.

## Demo flow

1. Review the anonymised learner profile and goals.
2. Select one of the three sample tasks.
3. Toggle **Elevvisning** to inspect the student-facing view.
4. Toggle back to teacher view.
5. Select an outcome and optionally enter a short observation.
6. Save the observation and continue to the next task.
7. Open the session summary.

## Prototype limitations

- All data is synthetic and held in browser memory only.
- Refreshing the page resets the session.
- No authentication, database, cloud sync, AI, automatic grading or real student records.
- The teacher-only solution panel is hidden in the visible student view, but this static prototype is not a security boundary. Do not expose it as a public student application.
- Task texts are short pilot examples linked to task IDs; the book repositories remain the source of truth.
- The summary uses simple deterministic rules and displays only recorded outcomes.

This prototype tests interaction flow and teaching friction. It is not production software.
