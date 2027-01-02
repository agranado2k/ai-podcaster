# Episode

What one episode's pipeline does today, from PRD-01 (Area: episode). Requirements R7 onwards
join this file with the tickets that deliver them.

R1. WHEN the operator starts a run for a date, the pipeline SHALL read that date's TLDR AI issue from its RSS feed and take the issue's first story whose original's site is on the allowlist.
R2. IF the date has no TLDR AI issue, or no story in it has an allowlisted original that can be read without a paywall, THEN the pipeline SHALL stop without opening a pull request and log each story skipped with its reason.
R3. The pipeline SHALL give the writer the original article's text as the story's facts, and never TLDR's own summary.
R4. The script SHALL name, for every sentence, the URL of the original it rests on.
R5. The script SHALL open with the spoken AI notice, followed by an intro that names the day the episode covers.
R6. IF the writer's reply is not a script in the expected shape, THEN the pipeline SHALL stop before voicing and log the reason.
