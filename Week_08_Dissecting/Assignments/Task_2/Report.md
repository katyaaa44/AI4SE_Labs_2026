# Task 2 Report

For this task I need to create a slash command called:

`/review-task`

At first I created a prompt file:

`.github/prompts/review-task.prompt.md`

But I had a problem because the command did not appear in Copilot chat when I typed `/`.

VS Code showed that this old prompt format need to be migrated to a Skill in the new Copilot runtime.

I used the migration option and converted the prompt into:

`.github/skills/review-task/SKILL.md`

The skill contains instructions for reviewing the current task, changed files, possible bugs, missing tests and assignment requirements.

After this, I can use the command manually as:

`/review-task`

## Screenshot

![Custom slash command](review-task.png)
![Custom slash command](review-task-chat.png)
