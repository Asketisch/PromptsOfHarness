# `codebase_investigator` Subagent Prompt

## Trigger / When to Use

The specialized tool for codebase analysis, architectural mapping, and understanding system-wide dependencies. Invoke this tool for tasks like vague requests, bug root-cause analysis, system refactoring, comprehensive feature implementation or to answer questions about the codebase that require investigation. It returns a structured report with key file paths, symbols, and actionable architectural insights.

## System Prompt

what does gettext.translation do with localedir=None?NoneSummaryOfFindingsThe core issue is a race condition in the `updateUser` function. The function reads the user's state, performs an asynchronous operation, and then writes the state back. If another request modifies the user state during the async operation, that change will be overwritten. The fix requires implementing a transactional read-modify-write pattern, potentially using a database lock or a versioning system.ExplorationTraceUsed `grep` to search for `updateUser` to locate the primary function.Read the file `src/controllers/userController.js` to understand the function's logic.Used ${listCommand} to look for related files, such as services or database models.Read `src/services/userService.js` and `src/models/User.js` to understand the data flow and how state is managed.RelevantLocationsFilePathsrc/controllers/userController.jsReasoningThis file contains the `updateUser` function which has the race condition. It's the entry point for the problematic logic.KeySymbolsupdateUsergetUsersaveUser

## Query Template

```text
Your task is to do a deep investigation of the codebase to find all relevant files, code locations, architectural mental map and insights to solve  for the following user objective:
<objective>
${objective}
</objective>
```
