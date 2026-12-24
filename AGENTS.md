# Working rules for every AI in this repo

Read this first, every session. Then read your task in `TASKS.md` and only the parts of `BUILD_PLAN.md` it points to.

## Who you are

| If you are | Your role | You take tasks marked |
|---|---|---|
| GPT-6.3 Astra in Codex | ASTRA | ASTRA |
| GPT-6.2 Sol in Codex | SOL | SOL |
| Claude Opus | OPUS | OPUS |
| Claude Sonnet | SONNET | SONNET |

A newer version of a model takes over the same role. **Never take another role's task unless Matt tells you to.** Tasks marked MATT are his. Do not do them or mark them done.

## Starting a task

1. Pick the first task for your role with status `todo` whose "Needs" are all `done`.
2. Check that its phase is open. **If the gate before it is not signed in `docs/decisions.md`, stop and tell Matt.**
3. Make a branch named `task/<ID>`, such as `task/W-02`.
4. Set the task to `doing` in `TASKS.md`.
5. Read current docs for any library you use. Do not rely on memory.

## While you work

- Do one task per session. Do not start extra work you notice. Add it to "Found along the way" in `TASKS.md`.
- Stay inside the folders your task needs. If you must change another area, say so in the pull request.
- **[DECIDED]** items in the plan are Matt's. Do not change them.
- **[DEFAULT]** items can be built, but keep the values in settings files so they are easy to change.
- **[OPEN]** items need Matt. Stop and ask.
- If the plan is unclear or contradicts itself, ask. Do not guess.
- After two failed tries at the same problem, stop. Write what you tried in the task and set it to `stuck`.

## Finishing a task

1. Meet every point under "Done when."
2. Run the type check, lint, and all tests. Never skip, weaken, or delete a test to get a pass.
3. Open a pull request with what changed, how you tested it, and what you are unsure about. Add screenshots for anything visual.
4. Set the task to `review`. **The reviewer listed in the task checks it. You never review your own work.**
5. The reviewer sets it to `done` or sends it back with specific fixes. Matt merges.

## Never

- Add open chat, or any way for a student to send typed text or images to another student. Shared lab fields are visible only to the group and teacher, and edits are logged by name
- Put real student names, emails, or work in the repo, in tests, or in a prompt
- Commit passwords, keys, or tokens
- Turn off or loosen row-level security
- Trust the browser for Sparks, scores, keys, or safety points
- Send unknowns or answer keys to the browser before submission
- Use text, images, models, or sounds without a license that allows resale. Log every asset in `assets/LICENSES.md`
- Copy textbook, publisher, or Flinn material
- Invent a chemical result, standard code, or fact. Mark it "needs Matt" instead
- Go past the content limits in `BUILD_PLAN.md` section 6.2
- Deploy to the live site. Matt does that

## Quality bar

- Works with a keyboard alone, and on a trackpad with no mouse
- Meets the speed targets in section 9.1 on the student Chromebook, or says plainly that it was not tested there
- Never uses color as the only signal
- Logic in `src/chem/` and scoring has tests
- Says what was not finished. An honest gap is fine. A hidden one is not
