# Tasks

**Status:** `todo`, `doing`, `stuck`, `review`, `done`. Only the foreman changes the status. Open pull requests show what is happening right now. **Size:** S, M, or L, for how much usage to expect. **Effort** is the starting reasoning level.

Rules are in `AGENTS.md`. Section numbers point to `BUILD_PLAN.md`.

## Phase 0: Finish planning

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| M-01 | Answer the open items in section 12 | MATT | - | M | - | - | Each has an answer in `docs/decisions.md` | todo |
| M-02 | Settle ownership and district approval | MATT | - | L | - | - | Written answer from the district, with legal advice if needed | todo |
| P-01 | Write the teacher controls spec: classes, assigning, live view, reports | OPUS | Medium | M | - | MATT | Matt approves every screen | todo |
| P-02 | Write the tutorial, accommodations, sub mode, and off switch spec | OPUS | Medium | S | P-01 | MATT | Matt approves | todo |
| P-03 | Write full specs for Calorimetry and Titration, in the style of 8.1 | OPUS | High | M | - | MATT | Numbers, ranges, mistakes, and waste are all listed and checked | todo |
| P-04 | Write specs for the other 21 starter labs, one course at a time | SONNET | Medium | L | P-03 | OPUS, MATT | Each lab matches the P-03 format | todo |
| P-05 | Write the shelf list of about 40 chemicals and about 25 signature reactions | OPUS | High | M | - | MATT | Follows 6.2. Matt checks the chemistry | todo |
| P-06 | Price licensed 3D models for characters, glassware, and furniture | SONNET | Low | S | - | MATT | A list with prices and resale terms | todo |

**Gate 0A: Matt approves the site test.** Opens Phase 1 only.

**Gate 0B: Matt approves the full build.** Every open item is answered and ownership is settled.

## Phase 1: Prove it

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| F-01 | Set up the repo: app, folders, tests, checks on every pull request, exact versions | SOL | Medium | S | Gate 0A | OPUS | A blank page deploys to a preview and all checks run | todo |
| S-01 | Build one test room at chemistry room size, with walking and a speed readout | ASTRA | High | M | F-01 | OPUS | Runs on a student Chromebook, and real numbers replace the targets in 9.1 | todo |
| S-02 | Load-test the live connection with 25, 50, and 110 fake students | OPUS | High | M | F-01 | SOL | A report with a clear answer: keep Supabase live or change | todo |
| M-03 | Test S-01 on the school network and a student Chromebook | MATT | - | S | S-01 | - | Loads, runs, and is not blocked | todo |

**Gate 1: it runs at school.**

## Phase 2: Foundation

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| D-01 | Design the database and access rules, 9.3 | OPUS | High | L | Gate 0B, Gate 1, P-01 | ASTRA | Tests prove students, groups, classes, and schools cannot see each other's data | todo |
| D-02 | School Google login and roles | SOL | Medium | M | D-01 | OPUS | Only allowed school accounts get in, each with the right role | todo |
| D-03 | Classes, rosters, and join codes | SOL | Medium | M | D-02 | OPUS | A teacher can build a class with made-up students | todo |
| D-04 | Made-up test school with 110 students | SONNET | Low | S | D-01 | SOL | One command fills and clears it | todo |
| D-05 | Event log and audit log | OPUS | Medium | S | D-01 | SOL | Every key action is saved with who and when, and cannot be edited | todo |

## Phase 3: Chemistry room

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| A-01 | Buy or commission the first models | MATT | - | M | P-06 | - | Files and licenses are in `assets/` | todo |
| W-01 | Movement and camera: third person, first person at a bench, trackpad backup | ASTRA | High | M | S-01 | OPUS | Smooth on a Chromebook, no walking through walls, works without a mouse | todo |
| W-02 | Build the chemistry room, 2.2 | ASTRA | High | L | W-01, A-01 | OPUS | Matches the reference and hits the speed target | todo |
| W-03 | Quality settings and room loading | SOL | High | M | W-02 | ASTRA | Picks a setting by itself and loads only one room | todo |
| W-04 | Periodic table and reference packet on the T key | SOL | Medium | S | F-01 | SONNET | Mass, charges, electronegativity, solubility rules, and ions are correct | todo |
| W-05 | Basic avatar: walk, sit, stand at a bench, put on goggles | ASTRA | High | M | A-01, W-01 | OPUS | No sliding feet or clipping coats | todo |

**Gate 2: Matt says it looks right.**

## Phase 4: First full lab

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| L-01 | Station core: pick up, tilt to pour, swirl, shake, drop, measure | ASTRA | High | L | Gate 2 | OPUS | Can pour 35.0 mL with a mouse or a trackpad, and volumes always add up | todo |
| L-02 | Drawers, cabinets, chemical room, and the three setup levels | SOL | Medium | M | L-01 | ASTRA | Every item is findable, named, and described | todo |
| L-03 | Typed labels with the word filter | SOL | Medium | S | L-01 | OPUS | Accepts real chemical labels and blocks messages | todo |
| L-04 | Safety scoring, 3.1 | OPUS | Medium | M | L-01, D-05 | SOL | Every listed mistake is caught once, scored right, and can be undone | todo |
| L-05 | Waste sorting and the cleanup button | SOL | Medium | S | L-01 | OPUS | Button works only after waste is sorted | todo |
| C-01 | Reaction engine, part 1: solubility and precipitates | OPUS | High | M | P-05 | SOL | All 15 pairs in 8.1 pass as tests. Unknown mixes return "not modeled" | todo |
| L-06 | Build the Precipitation lab, 8.1 | SOL | High | M | L-02, L-03, L-04, L-05, C-01 | OPUS | One player can finish it from goggles to conclusions | todo |
| L-07 | Precipitate and color visuals | ASTRA | Medium | M | C-01, L-01 | OPUS | Each solid looks different and matches 8.1 | todo |
| M-04 | Run the lab and check the chemistry | MATT | - | S | L-06, L-07 | - | Matt signs off | todo |

## Phase 5: Groups and grading

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| N-01 | Live rooms and private channels, 9.2 | OPUS | High | L | S-02, D-01 | ASTRA | 25 students stay under the limits, and outsiders cannot join a channel | todo |
| N-02 | Shared stations: host, join requests, 4 people, no two hands on one beaker | ASTRA | High | L | N-01, L-01 | OPUS | Four people finish a lab together with matching results | todo |
| N-03 | Preset phrases, pointing, and lab lead | SOL | Medium | M | N-02 | OPUS | Logged by student, with no typed messages possible | todo |
| N-04 | Mute, remove, solo only, report, and block a pairing | SOL | Medium | M | N-02, D-05 | OPUS | Takes effect right away, and reports save what happened just before | todo |
| N-05 | Save and resume after a dropped connection | SOL | High | M | N-02 | OPUS | Pull the plug mid-lab and lose nothing | todo |
| T-01 | Group data, group analysis, and own conclusions | SOL | Medium | M | L-06, D-01 | OPUS | Conclusions stay private to that student and the teacher | todo |
| T-02 | Expected ranges with green and red | OPUS | Medium | S | L-06 | SOL | Range matches that group's own setup, with arrows and words | todo |
| T-03 | Grading window, section 4 | SONNET | Medium | M | T-01, T-02, L-04, P-01 | SOL | Matt can score a student in a few clicks or number keys | todo |
| T-04 | Assigning, makeups, class filter, and live view | SOL | Medium | M | D-03, P-01, N-01 | OPUS | Matches the approved P-01 spec | todo |
| T-05 | Accommodations, sub mode, off switch, and tutorial | SONNET | Medium | M | P-02, T-04 | SOL | Matches the approved P-02 spec | todo |
| T-06 | Simple 2D view of the lab | SOL | High | M | L-06 | OPUS | Same lab and grading, using only a keyboard or screen reader | todo |
| R-01 | Security and privacy review of everything so far | OPUS | High | M | N-04, T-04 | ASTRA | Every serious issue fixed and retested | todo |
| M-05 | District sign-off, then a pilot with one class | MATT | - | L | R-01, M-02 | - | Feedback is written down | todo |

**Gate 3: no real student data before this is signed.**

## Phase 6: Library

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| B-01 | Design the book file format | OPUS | Medium | S | Gate 0B | SOL | Covers all five parts in section 5 | todo |
| B-02 | Write one perfect sample book: Section 8.2, Balancing Equations | OPUS | High | M | B-01 | MATT | Matt says this is the standard | todo |
| B-03 | Problem generators and answer checking for Unit 8 | SOL | High | M | B-01 | OPUS | 1,000 generated problems per type all check out | todo |
| B-04 | Build the library hall, 2.4 | ASTRA | High | L | Gate 2, A-01 | OPUS | Dark, calm, and at speed with 50 people seated | todo |
| B-05 | Book reader: page turning, walkthroughs, three-button help, quiz | SOL | High | L | B-02, B-03 | SONNET | A student can learn 8.2 with no help | todo |
| B-06 | Study tables, lamps, and joining | SOL | Medium | M | B-04, N-01 | OPUS | Works across classes, with the lamp fading on | todo |
| B-07 | Write the rest of Unit 8: 8.1, 8.3, 8.4 | SONNET | Medium | M | B-02 | OPUS, MATT | Matches the 8.2 standard | todo |
| B-08 | Absent-day calendar and the teacher's progress view | SOL | Medium | M | B-05, D-03 | SONNET | Tap a day, get the book, and the teacher sees it finished | todo |

## Phase 7: Avatars and Sparks

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| E-01 | Sparks ledger, earning rules, and caps | OPUS | High | M | D-01, D-05 | SOL | Cannot be faked, doubled, or farmed from the browser | todo |
| E-02 | Character builder | ASTRA | Medium | L | W-05 | OPUS | Every option in section 7 fits every body | todo |
| E-03 | Wallet window and shop | SOL | Medium | M | E-01 | OPUS | Buying is safe even with two tabs open | todo |
| E-04 | First 40 shop items | SOL | Medium | M | E-02, A-01 | ASTRA | Mostly color and pattern swaps, and all are licensed | todo |

## Phase 8: More chemistry

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| L-10 | Heat, balance, and thermometer tools | ASTRA | High | M | L-01 | OPUS | Temperatures follow the physics | todo |
| L-11 | Calorimetry lab | SOL | High | M | P-03, L-10 | OPUS, MATT | Percent error comes out sensibly | todo |
| L-12 | Buret and indicator tools | ASTRA | High | M | L-01 | OPUS | One-drop control on a trackpad | todo |
| L-13 | Titration lab | SOL | High | M | P-03, L-12, C-02 | OPUS, MATT | Endpoint matches the math | todo |
| C-02 | Reaction engine, part 2: acids, bases, pH, and heat | OPUS | High | M | C-01 | SOL | Tests against worked examples pass | todo |
| B-10 | Write the other chemistry books, one unit at a time | SONNET | Medium | L | B-07 | OPUS, MATT | Each unit is approved before the next starts | todo |
| B-11 | Problem generators for each new unit | SOL | Medium | L | B-03 | OPUS | Same standard as B-03 | todo |

## Phase 9: Exploration Lab

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| C-03 | Reaction engine, part 3: metals, gases, order, and up to 4 items | OPUS | High | L | C-02, P-05 | ASTRA | Follows 6.2 and never invents a result | todo |
| X-01 | Exploration room and supply room | ASTRA | Medium | M | W-02 | OPUS | Four slots, free water, and a clear mood change | todo |
| X-02 | Visual building blocks: foam, bubbles, smoke, flame, glow, shatter | ASTRA | High | L | C-03 | OPUS | Scale with amount, with a reduced-motion version | todo |
| X-03 | Signature reactions | SOL | Medium | L | X-02, P-05 | ASTRA, MATT | Matt checks each one | todo |
| X-04 | Discovery log and predictions | SOL | Medium | S | C-03, E-01 | SONNET | Each discovery pays once | todo |
| X-05 | Special closet: online trials, teacher awards, key, and watching friend | SOL | High | L | X-01, T-04 | OPUS | Both halves needed, and a friend can touch nothing | todo |
| R-02 | Content safety review | OPUS | High | M | X-03, X-05 | MATT | Nothing works as a real recipe | todo |

## Phase 10: Physics and Geology

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| W-10 | Physics room and motion engine | ASTRA | High | L | Gate 3 | OPUS | Cart data matches the equations | todo |
| L-20 | Three Physics labs | SOL | High | L | W-10, P-04 | OPUS, MATT | Reuses the track and circuit bench | todo |
| W-11 | Geology room and specimen viewer | ASTRA | Medium | M | Gate 3 | OPUS | Samples can be turned and tested up close | todo |
| L-21 | Three Geology labs | SOL | Medium | L | W-11, P-04 | OPUS, MATT | Visual first, light on math | todo |
| B-20 | Physics and Geology books | SONNET | Medium | L | B-07 | OPUS, MATT | Needs Matt's Physics unit map first | todo |

## Phase 11: Other courses

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| W-20 | AP Chemistry and Biology 2 rooms, adapted from the first versions | SOL | Medium | M | W-02, W-21 | ASTRA | New instruments work and nothing is rebuilt | todo |
| W-21 | Biology room | ASTRA | Medium | M | Gate 3 | OPUS | Same standard as chemistry | todo |
| W-22 | Physical Science and Environmental Science rooms | SOL | High | L | W-10, W-21 | ASTRA | Reuses existing pieces wherever possible | todo |
| L-30 | The remaining 15 starter labs, one course at a time | SOL | High | L | W-20, W-22, P-04 | OPUS | Each passes its own spec | todo |
| X-10 | The remaining Exploration Labs, one at a time | SOL | High | L | X-05, W-22 | ASTRA, MATT | Each has its own personality and closet | todo |
| B-30 | Books for the remaining courses | SONNET | Medium | L | B-20 | OPUS, MATT | One unit at a time | todo |

## Finish work: the details

This happens after the room or feature works. Details never go on top of something broken.

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| K-01 | Drawers, cabinets, and doors: slide, weight, sound, and soft stop | ASTRA | Medium | S | L-02 | OPUS | Feels solid, and a drawer remembers it is open | todo |
| K-02 | Goggles in first person: frame at the edge of view, missing when forgotten | ASTRA | Medium | S | W-05, L-01 | OPUS | Students notice without being told | todo |
| K-03 | Sitting down and standing up, with the camera easing in and out | ASTRA | High | M | W-05 | OPUS | No sliding, clipping, or sudden camera jumps | todo |
| K-04 | Liquid details: meniscus, drips, swirl, and splash | ASTRA | High | M | L-01 | OPUS | The meniscus reads correctly at eye level and wrong from above | todo |
| K-05 | Lab life: hood hum, burner flicker, steam, and a clock with the real time | SOL | Medium | S | W-02 | ASTRA | Adds mood and stays at the speed target | todo |
| K-06 | Drench shower, eyewash, and hood alarm | SOL | Medium | S | L-04 | ASTRA | Each one works and teaches when to use it | todo |
| K-07 | Book details: tipping off the shelf, page curl, ribbon, and drawings that wake up | ASTRA | High | M | B-05 | OPUS | Smooth on a Chromebook, with a no-motion version | todo |
| K-08 | Answering details: notebook paper, balancing scale, pencil circle, gold ink | SOL | Medium | M | B-05 | SONNET | Wrong answers feel helpful, never loud | todo |
| K-09 | Library mood: lamp fade, soft shelves, firelight, quiet footsteps, own music | ASTRA | Medium | M | B-04, B-06 | OPUS | Dark and calm, with nothing flashing | todo |
| K-10 | Scientist busts with short stories | SONNET | Low | S | B-04 | SOL | Facts are checked, and each takes under a minute to read | todo |
| K-11 | Coats that move, patches that sit right, and calm mode at the library door | ASTRA | Medium | M | E-02 | OPUS | Works on every body type | todo |
| K-12 | Forging the key: fire half, ice half, phoenix | ASTRA | High | M | X-05 | OPUS | A big moment for the whole room, with a reduced-motion version | todo |
| K-13 | Fenix sign-in, loading screen, and menu sounds | SOL | Medium | M | D-02 | SONNET | Matches the brand rules, with sound off until turned on | todo |

## Phase 12: Final sweep

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| Z-01 | Full sweep of bugs, security, speed, and access | BEST MODEL AVAILABLE | Highest | L | All above, including finish work | OPUS | One ranked list of problems | todo |
| Z-02 | Fix the list | SOL | Medium | L | Z-01 | OPUS | Serious ones closed. Hard ones go to ASTRA | todo |
| Z-03 | Check every book and lab for errors | SONNET | High | L | B-30, L-30 | MATT | Every answer rechecked by code | todo |
| Z-04 | Full-load test with 110 fake students, plus a backup restore | OPUS | High | M | Z-02 | ASTRA | Holds up, and the restore works | todo |

**Gate 4: open to every class.**

## Phase 13: Selling

| ID | Task | Owner | Effort | Size | Needs | Review | Done when | Status |
|---|---|---|---|---|---|---|---|---|
| M-06 | Legal, contracts, insurance, and pricing | MATT | - | L | M-02, Gate 4 | - | A lawyer has reviewed it | todo |
| Q-01 | Second-school setup and a school admin page | SOL | High | L | Gate 4 | OPUS | A new school can be added without touching code | todo |
| Q-02 | Outside security test | MATT | - | M | Q-01 | - | Done by a person or company, not an AI on this project | todo |
| Q-03 | Teacher guide, help pages, and sales page | SONNET | Medium | M | Gate 4 | MATT | A new teacher can start without calling Matt | todo |

## Found along the way

Add new ideas and bugs here. Matt decides what becomes a task.

| Date | Found by | What | Where |
|---|---|---|---|
