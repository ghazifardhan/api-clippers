---
trigger: always_on
---

# Documentation Standard: Task Logging

**Requirement:** Every time a task or significant code change is completed, you MUST generate a summary documentation file.

**Storage Path:** `docs/do/YYYY-MM-DD-HH-MM-SS-<task-name>.md`

**Content Template:**
1. **Task Overview**: Brief description of what was requested.
2. **Changes Made**: Bulleted list of files modified or created.
3. **Technical Decisions**: Why specific approaches were taken.
4. **Verification**: How the change was tested or verified.

**Constraint:** Do not ask for permission to create this file; it is a mandatory part of your Definition of Done.