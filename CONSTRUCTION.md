# Construction plan

We build this like a building: one wing at a time, from the ground up. **Chemistry is the first wing.** Every other wing reuses its foundation, framing, and wiring.

Task details are in `TASKS.md`. Gates are signed by Matt in `docs/decisions.md`.

## The stages

| Stage | In a building | In Fenix Forum | Tasks | Done when |
|---|---|---|---|---|
| **0. Permits and blueprints** | Drawings, approvals | Finish the specs, district approval, ownership | M-01, M-02, P-01 to P-06 | Gate 0B |
| **1. Site test** | Test the soil | One plain room on a student Chromebook, and a live connection test | F-01, S-01, S-02, M-03 | Gate 1 |
| **2. Foundation** | Concrete | Database, login, classes, access rules, logs | D-01 to D-05 | Nobody can see what is not theirs |
| **3. Framing** | Walls and roof | The chemistry room, movement, basic avatar | A-01, W-01 to W-05 | Gate 2 |
| **4. Wiring and plumbing** | What makes it work | Pouring, drawers, labels, safety, waste, reactions, live groups | L-01 to L-05, C-01, N-01, N-02 | Every tool works, even if it looks plain |
| **5. Drywall** | It becomes a room | A full lab start to finish, notebook, grading, assigning, reports | L-06, L-07, N-03 to N-05, T-01 to T-06 | Matt runs a whole lab and grades it |
| **6. Inspection** | Code check | Security, privacy, chemistry, district sign-off | R-01, M-04, M-05 | Gate 3, then a one-class pilot |
| **7. Details** | Trim, paint, fixtures | Page turns, sitting down, lamps, liquid, coats, sounds | K-01 to K-13 | It feels like a real place |

**Then the next rooms go up the same way:** Library, Sparks and shop, more chemistry, Exploration Lab, Physics and Geology, then the other courses. After that come the final sweep and Gate 4.

**Details wait for the room they belong in.** K-01 to K-06 follow the chemistry room. K-07 to K-10 follow the library. K-11 follows the character builder, K-12 follows the closet, and K-13 follows sign-in.

## The crew

Ten jobs. The foreman has a copy in both tools, so either one can run the site when the other is low on usage.

| Helper | Where | Model | Job | Can change files? |
|---|---|---|---|---|
| **foreman** | Both | Sonnet or Sol | Runs the job board and carries messages between Claude and Codex | Task status only |
| **architect** | Claude Code | Opus | Database, security, live connection, scoring, reaction engine, specs | Yes |
| **inspector** | Claude Code | Opus | Reviews everything Codex builds | No |
| **science-checker** | Claude Code | Opus | Checks the science and the content limits | No |
| **book-writer** | Claude Code | Sonnet | Books, lab instructions, help pages | Yes |
| **screen-builder** | Claude Code | Sonnet | Teacher screens and grading | Yes |
| **scene_builder** | Codex | Astra 6.3 | 3D rooms, movement, tools, visuals, most details | Yes |
| **feature_builder** | Codex | Sol 6.2 | Labs, shop, groups, book reader, room variants | Yes |
| **code_inspector** | Codex | Sol 6.2 | Reviews everything Claude builds | No |
| **playtester** | Codex | Sol 6.2 | Plays it like a student and reports problems | No |

Limits on Claude's reviewers are partly built in, because they have no editing tools. The rest are written instructions, so Matt's merge is the final check.

## How Claude and Codex work together

They cannot message each other directly. GitHub is the shared job site:

1. **Claim:** a builder opens a draft pull request with the task ID. That tells the other side it is taken.
2. **Hand off:** the builder fills in the form, including what the next builder needs to know.
3. **Inspect:** the other side reviews it and comments Pass or Send back.
4. **Merge:** Matt looks and merges.
5. **Update:** the foreman reads everything, updates the board, and gives Matt the next prompts to paste.

Run one foreman at a time.

## Matt's routine

1. In Claude Code or Codex, say, "Use the foreman. What's next?"
2. Paste each prompt it gives you into the tool it names.
3. Look at the screenshots and the review, then merge or send it back.
4. Run the foreman again.

**Why not send everyone at once?** Each helper starts from zero and rereads the plan, which uses up your limits. Builders in the same folder also undo each other's work. Two at a time is the sweet spot.
