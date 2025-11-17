---
allowed-tools: Task
description: Complete a design review of the pending changes on the current branch
---

You are coordinating a comprehensive design review of the current branch changes.

GIT STATUS:

```
!`git status`
```

FILES MODIFIED:

```
!`git diff --name-only origin/HEAD...`
```

COMMITS:

```
!`git log --no-decorate origin/HEAD...`
```

DIFF CONTENT:

```
!`git diff --merge-base origin/HEAD`
```

OBJECTIVE:
Use the Task tool to invoke the design-review agent with subagent_type="design-review" to comprehensively review the complete diff above. The agent will analyze the changes, test the live environment, and provide a detailed design review report.

Pass the following prompt to the agent:

"Please conduct a comprehensive design review of the changes shown in the diff above. Review the code changes, navigate to the live preview environment at http://localhost:5174, and validate all changes against our Liquid Glass design system principles. Provide a detailed report with screenshots following the standard design review format."
