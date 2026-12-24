# Fenix Forum: Build Plan

**Owner:** Matt Shull. **Planned:** December 24, 2026. **Status:** Planning. No building until Gate 0A is signed.

This is the master plan. `AGENTS.md` has the working rules for every AI. `TASKS.md` has the task list and who does each one. `CONSTRUCTION.md` shows the same work as building stages, with the crew.

**How to read the tags**

- **[DECIDED]** Matt chose this. Do not change it.
- **[DEFAULT]** A suggested answer Matt has not signed off on. Build to it, but keep it easy to change.
- **[OPEN]** Needs Matt. Do not build past it.

---

## 1. What we are building

A multiplayer science department that runs in a web browser. Students sign in with their school Google account, walk an avatar through a 3D building, run real lab investigations in groups, study in a shared library, and earn gear for taking part. Teachers assign, watch, and grade.

**It succeeds when:**

1. A student who missed class can learn the section and make up the lab alone or with a friend.
2. A teacher can grade a class set of labs quickly, with a few clicks per student.
3. A student who loves science has somewhere to explore after the assignment is done.
4. It runs well on a school Chromebook.

**Long-term goal:** sell it to other schools.

### Rules that never bend

- **[DECIDED]** No open chat. Students use preset phrases and pointing only.
- **[DECIDED]** School rules apply at all times, day or night.
- **[DECIDED]** Labs and the library are open 24/7.
- **[DECIDED]** Labs are graded on analysis, never on whether the data is accurate.
- **[DECIDED]** The library is never graded. No lockdown browser.
- **[DECIDED]** Sparks (working name) are separate from mole dollars and never cost real money.
- **[DEFAULT]** The chemistry never becomes a how-to. See section 6.

---

## 2. The campus

| Space | How many | Who can enter |
|---|---|---|
| Library | 1, shared by every class | All students |
| Class lab | 1 per subject | Students in that subject |
| Exploration Lab | 1 per subject, with a supply room | All students |
| Special closet | 1 per Exploration Lab | Students who earned the key, plus a friend who can only watch |

**Subjects:** Chemistry, AP Chemistry, Physics, Physical Science, Geology, Biology, Biology 2, Environmental Science.

**No windows and no weather anywhere. [DECIDED]** Lighting sets the mood.

**View [DEFAULT]:** third person for walking, so students see their own avatar. First person at a station or a book.

**Controls:** WASD to move and mouse to look **[DECIDED]**. E to use, click-drag to pour and swirl, scroll for fine control, T for the periodic table **[DEFAULT]**. Everything must also work on a trackpad and keyboard alone.

### 2.1 Art direction

**[DECIDED]** Polished, stylized 3D with the feel of a modern game. The simple low-poly look was rejected as too rough.

- Baked lighting, soft shadows, believable glass and liquid
- Stylized people with good proportions. Not blocky, not photorealistic
- Characters and detailed equipment come from licensed or commissioned models. AI-written code cannot replace an artist here
- Every asset goes in `assets/LICENSES.md` with its source and proof that resale is allowed

### 2.2 Chemistry room [DECIDED]

Reference: `docs/reference/chemistry-room-modern.png` and `docs/reference/chem_room_v2.py`. The script holds exact positions in meters, with the door wall at y = 0. Some characters and props in it are stand-ins.

| Element | Specification |
|---|---|
| Room | About 12 m wide, 17 m deep, 3.7 m ceiling |
| Entrance | Center of the back wall, onto a 2.5 m center aisle |
| Tables | 8 total, 4 per side, wall to aisle. 4.7 x 1.05 m, 0.93 m high. Rows at y = 2.9, 5.25, 10.75, 13.1 |
| Seats | 4 per table, 2 on each side. 32 total |
| Fume hoods | 2, one each side of the aisle at y = 8.0. Glass, usable from both faces, 2 groups per face [DEFAULT] |
| Each table | Sink at the wall end [DEFAULT], gas valves in the middle, outlets, labeled drawers and cabinets |
| Front | Teacher bench and a large periodic table |
| Walls | Glass-front cabinets, screens showing lab steps, drench shower and eyewash by the door |
| Off the back | Chemical room, with doors to both the class lab and the Exploration Lab [DEFAULT] |
| Style | Gray cabinets, black tops, brass locks, speckled floor, red accents, bright light |

**AP Chemistry** reuses this room and adds spectrophotometers, a centrifuge, pH meters, and calorimeters.

### 2.3 Other class labs

| Room | Layout | Feel |
|---|---|---|
| Biology | 8 square tables, tall stools, power in the center, counters and sinks around the walls, grow-light rack, aquarium, incubator [DEFAULT] | Green and alive |
| Biology 2 | Biology room plus gel boxes, micropipettes, PCR machine, centrifuge [DEFAULT] | Same, more technical |
| Geology | 8 large tables, lamp and magnifier each, flat specimen drawers, stream table, seismograph, relief map [DEFAULT] | Warm museum back room |
| Physics | Open floor with a cart track and launch lane, 8 tables around the edges [DECIDED] | Open garage |
| Physical Science | Half chemistry-style tables, half open floor [DECIDED] | A bit of both |
| Environmental Science | Center tables, with stream table, pond tank, soil columns, and weather desk on the walls [DECIDED] | Field station |

### 2.4 Library [DECIDED]

- A long, grand hall. Dark, warm, soft, and quiet. Never sensory overload
- Rows of long wooden tables with brass lamps and green glass shades
- Bookshelves along the sides, lit just enough to see
- Students can see classmates working across the hall
- **[DEFAULT]** 14 tables of 8, so 112 seats
- **[DEFAULT]** A lamp fades on when someone sits. Each lamp is one study group
- **[DEFAULT]** Silent by default, with optional rain, fire, or quiet music heard only by that student
- **[DEFAULT]** Effects, pets, and loud emotes switch off at the door
- **[DEFAULT]** Each book opens as a cream page with dark text and adjustable text size

### 2.5 Brand: Fenix

The project belongs to Matt's Fenix family. Files are in `docs/brand/`. **[DECIDED]** The project name is **Fenix Forum**. Keep the name in one settings file so it can be changed in one place.

| Piece | Rule |
|---|---|
| Logo | The fire-and-ice phoenix. Do not redraw or recolor it |
| Colors | Orange `#FF6B2C`, Flame `#FF8A3B`, Ice `#57C9FF`, Sky `#269CFF` |
| Neutrals | Window `#080809`, Graphite `#0F0F10`, Surface `#151517`, Porcelain `#F5F5F3` |
| Type | Geist, with Geist Mono for numbers and data |
| Icons | Black backgrounds are part of the art. Use screen blending on dark surfaces |
| Sound | Off until the student turns it on. Never plays in the library |

**Where the full brand shows [DEFAULT]:** sign-in, loading, menus, the shop, the Sparks window, and the key.
**Where it stays quiet [DEFAULT]:** the library and class labs keep their own approved looks.
**The key [DEFAULT]:** the online half is fire, the classroom half is ice, and they forge into the phoenix.
**Still needed:** course icons for Physical Science, Biology, Biology 2, and Environmental Science, in the same style.

---

## 3. How a class lab runs [DECIDED unless tagged]

1. **Gear up.** Goggles first. Then gloves and apron.
2. **Find equipment.** Students open drawers and cabinets themselves. There is no "already set up" option.
3. **Get chemicals.** Read the label, check the concentration, take what is needed in a labeled beaker.
4. **Pour and measure.** Tilt controls flow. Read the meniscus at eye level. Extra never goes back in the stock bottle.
5. **Label.** Students type labels. The label shows what they typed, even when it is wrong.
6. **Run it.** Swirl, shake, stir, heat, and drip by hand.
7. **Record.** Students type their own readings.
8. **Sort waste.** Sink, acid/base, heavy metal, organic, solid, or broken glass.
9. **Clean up.** One button does the rest. It stays off until waste is sorted, and it asks whether data was recorded.
10. **Write up.** Group data and group analysis. Each student writes their own conclusions.

**Setup help [DEFAULT]:** Guided (right drawer glows), Standard (names only), or Challenge (goal only). The teacher picks.

**Wrong tools work, but badly [DEFAULT].** Measuring with a beaker gives sloppier data.

**Label filter [DEFAULT]:** accept only chemical names, formulas, numbers, and units, so labels cannot carry messages.

### 3.1 Safety scoring

| Level | Cost | Examples |
|---|---|---|
| Minor | One warning, then -1 | Hair not tied back, unlabeled beaker, harmless waste in the wrong jug |
| Major | -2 right away, every time | No goggles, fumes outside the hood, flame near flammables, water added to concentrated acid, chemical returned to stock, heavy metals or organics down the sink |

- Nothing ends the lab early
- One continuous mistake counts once
- Every mistake is saved with the student, time, and action
- The teacher can change values per lab and undo any point

### 3.2 Groups

- Stations hold up to 4. A host approves joiners, or the teacher assigns the group
- Students from different periods can team up on a makeup. Each is graded under their own class
- **[DEFAULT]** Students choose makeup partners. The teacher is told and can block a pairing
- **[DEFAULT]** A rotating lab lead gives out jobs. The group earns a bonus when everyone contributes
- Unfinished stations are saved and can be reopened

---

## 4. Grading

**Teacher view [DECIDED]:** open a lab, open a group, see the data and the analysis, click 1 to 5, leave feedback if wanted, go to the next student.

- Data inside the expected range shows **green**, outside shows **red**, with an arrow and a word too, for colorblind users
- Red never takes off points by itself
- The expected range is worked out from that group's own setup

| Part | Points [DEFAULT] | Scored for |
|---|---|---|
| Data recorded | 5 | Group |
| Group analysis | 5 | Group |
| Own conclusions | 5, counted double | Each student |
| Safety | Subtracted | Each student |

Number keys work for scoring. Common comments are one click. Group scores can be changed for one student. Nothing is shown to students until **Release grades**.

**No AI grading.** Observations and conclusions are the teacher's call.

---

## 5. The library books [DECIDED unless tagged]

One shelf is a unit. One book is a section. The chemistry map in Matt's course guide has 16 units and 90 listed sections, so 90 books. Section 9.6 is unconfirmed.

**Every book has the same parts:**

1. **Learn it:** the full breakdown, with visuals
2. **Walk me through it:** one step at a time
3. **More examples:** the student picks how many and how hard
4. **Try it:** checks the answer and says where it went wrong
5. **Quiz:** five questions [DEFAULT], new questions each try, best score kept, gold at 80%

**After a miss:** Try again, Hint, or View solution. Viewing never costs anything. It just does not count as solved, and a similar problem is offered.

**Absent students** open a calendar, tap the day they missed, and get that day's book. The teacher sees when it is done.

**Content rules**

- Written from Matt's own notes and slides. No textbook, publisher, or Flinn text or images
- About a 10th to 11th grade reading level. Geology is lower, with more visuals
- Practice problems come from code that also computes the answer. Never let a model guess an answer key
- Matt approves every book before students see it
- Stored as structured files in `content/books/`, never as one big page

---

## 6. Exploration Labs

- Nothing is graded. Safety mistakes ruin the experiment instead of costing points
- Each has a supply room. Students take **4 items** to the bench **[DECIDED]**
- Water for diluting is free and does not use a slot **[DEFAULT]**
- Discoveries go in a personal log. Predicting first earns more **[DEFAULT]**

### 6.1 Reaction engine

Forty chemicals make over 100,000 mixes of two to four, so the result comes from rules, not a giant list.

1. **Rules:** solubility, acid-base, activity series, gas formation, heat, concentration, and order of mixing
2. **Signature reactions:** about 25 with custom animation, such as elephant toothpaste
3. **Not modeled:** if the rules do not cover it, say "not modeled yet" and log the request. **Never invent a result**

### 6.2 Content limits: every AI must follow these

- No explosives, toxic gas production, or drug synthesis. Leave them out completely
- For known household dangers, show a warning and the reason. No procedure
- Dangerous demonstrations such as piranha solution show the hazard only. No real ratios, order, or steps
- If a task seems to need more than this, stop and ask Matt

### 6.3 The special closet

The key has two halves, and both are needed **[DECIDED]**.

| Half | How it is earned [DEFAULT steps] |
|---|---|
| Online | Hazard labels, choosing gear, 3 clean labs in a row, dilution trial, emergency drill, final solo trial |
| Classroom | Hands: show a lab skill. Eyes: serve as safety officer. Voice: teach something. The teacher taps to award each |

Each student earns their own. It cannot be bought. A friend may watch from behind a shield and can touch nothing. A major mistake cracks the key until the emergency drill is repeated **[DEFAULT]**.

---

## 7. Avatars and Sparks

- Building a character is free: body, skin, hair, face, glasses, hijab, hearing aids, wheelchair. Basic goggles, gloves, and coat are free too
- The shop sells lab coats, patches, goggles, gloves, and more. Nothing gives an advantage in a lab
- No real money, no mystery boxes, no student-made text or images
- Every account has a wallet window: balance, history, ways to earn, a savings goal, and owned gear

| Earning [DEFAULT] | Sparks |
|---|---|
| Finish a walkthrough | 10 |
| Solve a practice problem alone | 2 |
| Turn a book gold | 50 |
| Finish the book for a missed day | 25 |
| Finish a lab | 40 |
| Serve as lab lead | 20 |
| No safety mistakes in a lab | 20 |
| Everyone in the group contributed | 15 each |
| New discovery, or predicted first | 10, or 20 |

Repeats pay less each time, and there is a daily cap. Prices: patch about 50, goggles 150, coat 400.

---

## 8. First labs

| Course | Lab 1 | Lab 2 | Lab 3 |
|---|---|---|---|
| Chemistry | Precipitation (C.IM.1) | Calorimetry (C.IM.1) | Titration (C.IM.1) |
| AP Chemistry | Beer's Law (3.13) | Reaction rates (5.1-5.3) | Weak acid titration (8.5) |
| Physics | Cart on a ramp (P.M.1) | Force and acceleration (P.F.1) | Circuit bench (P.EM.4) |
| Physical Science | Mystery mixture (PS.M.1) | Motion track (PS.FM.1) | Basic circuits (PS.EW.5) |
| Geology | Mineral ID (PG.M.5) | Rock ID (PG.IMS.1-3) | Find the epicenter (PG.PT.1) |
| Biology | Microscope and cells (B.C.1) | Photosynthesis rate (B.C.2) | Natural selection (B.E.1) |
| Biology 2 | Gel electrophoresis | Genetic crosses | Bacterial transformation |
| Environmental Science | Water quality (ENV.ER.3) | Stream table (ENV.ER.4) | Population dynamics (ENV.ES.1) |

All **[DEFAULT]**. AP labs here are pre-labs, makeups, and practice. The College Board requires hands-on labs and accepts virtual ones only when a school cannot provide a lab.

### 8.1 Precipitation lab specification [DEFAULT, Matt to verify the chemistry]

**Solutions, 0.1 M:** AgNO3, MgCl2, Cu(NO3)2, Na2CO3, NaOH, NaCl. Test all 15 pairs, then identify an unknown.

| Mix | Expected observation |
|---|---|
| AgNO3 + MgCl2 | White solid, AgCl |
| AgNO3 + NaCl | White solid, AgCl |
| AgNO3 + Na2CO3 | Off-white to pale yellow solid, Ag2CO3 |
| AgNO3 + NaOH | Brown solid, Ag2O |
| MgCl2 + Na2CO3 | White solid, magnesium carbonate |
| MgCl2 + NaOH | White, jelly-like solid, Mg(OH)2 |
| Cu(NO3)2 + Na2CO3 | Blue-green solid, copper carbonate |
| Cu(NO3)2 + NaOH | Blue, jelly-like solid, Cu(OH)2 |
| The other 7 pairs | No visible change |

- Each student gets their own unknown. The group shares the 15 tests
- A shared dropper contaminates the bottle and causes false results
- Silver and copper waste goes to heavy metals
- A wrong unknown costs nothing if the reasoning fits the evidence
- Post-lab: net ionic equations, the unknown, and the evidence for it

---

## 9. Technical design

| Part | Choice [DEFAULT] | Why |
|---|---|---|
| App | TypeScript, React, Vite | Well known to every AI on the project |
| 3D | Three.js through React Three Fiber | Runs in the browser, nothing to install |
| Back end | Supabase: database, login, storage, live connection | Matt already uses it |
| Hosting | Netlify | Matt already uses it |
| Tests | Vitest and Playwright | Logic tests and full click-through tests |

Pin exact versions in task F-01. Read current docs before using any library.

**Folders**

```
src/world/        rooms, lighting, camera, movement
src/avatar/       characters and clothing
src/station/      pouring, measuring, tools, waste
src/labs/         one folder per lab
src/chem/         reaction engine: pure logic, no 3D
src/net/          live connection and groups
src/library/      books, tables, practice
src/teacher/      classes, assigning, grading, reports
src/economy/      Sparks, shop, inventory
content/books/    course / unit / section files
content/labs/     lab text and settings
supabase/         database changes, access rules, functions
assets/           models, textures, sounds, LICENSES.md
docs/             reference images, decisions, reviews
```

### 9.1 Performance targets

Starting targets, to be corrected by the Chromebook test in task S-01.

- 30 frames per second on the actual student Chromebook
- First load under 15 MB, each room under 25 MB, and only the current room loaded
- Repeated objects drawn as copies. Most lamps look lit without being real lights
- Low, medium, and high quality settings, picked automatically

### 9.2 Live connection: the biggest technical risk

Supabase counts a message **every time it is delivered**. One update sent to 25 people is 25 or more messages. The Free plan allows 100 per second and Pro allows 2,500.

If 25 students in one room all sent 5 updates per second, that is over 3,000 per second. That breaks the Pro limit. So:

- Seated students send nothing
- Moving students send at most 4 updates per second, and other screens smooth the motion
- Each station and each library lamp has its own channel. Room movement is separate
- Presence is for who is here, not for positions. It allows only 5 calls per person every 30 seconds
- All channels are private, with access rules
- Task S-02 load-tests this before anything depends on it. If it fails, move to a dedicated game server

Pro is needed before any live class.

### 9.3 Data and privacy

- Every table has a `school_id` from day one, and schools can never see each other
- Row-level security on every table. Students see their own work and their group's shared work
- Sparks, scores, keys, and safety points are written by the server, never trusted from the browser
- Unknowns and answer keys never go to the browser before submission
- Store as little as possible: name, school email, class, and work. No birthdays, no location
- **No real student data until Gate 3 is signed**
- Test only with made-up students

**Main tables:** schools, profiles, classes, enrollments, assignments, lab_runs, run_members, lab_events, measurements, group_analysis, conclusions, scores, safety_events, books, book_progress, spark_ledger, items, inventory, keys, reports, audit_log.

### 9.4 Accessibility

Keyboard-only play, text size control, captions, no color-only meaning, reduced motion, and a **simple 2D view** of every lab for students who cannot use 3D. The 2D view also helps on weak computers. Ask the district which accessibility standard it must meet.

---

## 10. Which AI does what, and why

Checked December 24, 2026. **Models change fast. Recheck before Phase 1 and keep the roles even if the names change.**

| Role | Model | Use it for | Why |
|---|---|---|---|
| **ASTRA** | GPT-6.3 Astra in Codex | 3D rooms, movement, station handling, reaction visuals, performance | OpenAI recommends the Astra line for 3D and complex builds. Costs about 4 times Sol per token |
| **SOL** | GPT-6.2 Sol in Codex | Everyday features, menus, shop, wiring, tests, room variants | Reported to land within a point of Astra on general coding at a fraction of the cost |
| **OPUS** | Claude Opus 5.6 | Database, security, live connection design, reaction rules, lab specs, reviewing Codex's work | Strong at long, judgment-heavy work. Costs twice Sonnet per token |
| **SONNET** | Claude Sonnet 5.6 | Books, practice sets, lab text, help pages, teacher forms | High-volume, clearly defined work at half of Opus's price |
| **MATT** | You | Decisions, chemistry checks, approvals, classroom testing | Nobody else can |

### Saving usage

1. **Sol and Sonnet are the default.** Astra and Opus only get tasks marked for them.
2. **Start at the listed effort.** Raise it only after a real failure.
3. **Two failed tries, then move up:** Sol to Astra, Sonnet to Opus. Write down what failed first.
4. **One task per session.** Point the AI to its task and the files it needs, not the whole repo.
5. **Astra builds the first of each thing, Sol makes the rest.** Astra builds the chemistry room and Sol adapts it for AP.
6. **Opus writes one perfect sample book. Sonnet copies the pattern** for the rest.
7. **The builder never reviews its own work.** Codex work goes to Claude, and Claude work goes to Codex.
8. **Save the best model for the end.** Task Z-01 is one full sweep with the strongest model available.

---

## 11. Phases and gates

Matt signs each gate in `docs/decisions.md`. No AI signs for him.

| Phase | Builds | Gate to pass |
|---|---|---|
| **0. Finish planning** | Missing specs, approvals, Chromebook facts | **Gate 0A:** site test approved. **Gate 0B:** every open item answered, ownership settled, full build approved |
| **1. Prove it** | One plain room on a real Chromebook, live connection load test | **Gate 1:** runs at target speed and gets through the school filter |
| **2. Foundation** | Repo, login, database, classes | Security review passes |
| **3. Chemistry room** | The room, movement, basic avatar | **Gate 2:** Matt says it looks right |
| **4. First full lab** | Station tools and Precipitation, one player | Matt runs it start to finish |
| **5. Groups and grading** | Shared stations, phrases, reports, notebook, grading | **Gate 3:** security, privacy, and district sign-off. Then a pilot with one class |
| **6. Library** | The hall, book reader, Unit 8 books | An absent student can learn a section alone |
| **7. Avatars and Sparks** | Character builder, wallet, shop | Nothing can be faked from the browser |
| **8. More chemistry** | Calorimetry, titration, more books | Both work for a full class |
| **9. Exploration Lab** | Reaction engine, supply room, special closet | Matt checks the chemistry and the content limits |
| **10. Physics and Geology** | Rooms, first labs, first books | Same standard as chemistry |
| **11. Other courses** | AP, Physical Science, Biology, Biology 2, Environmental | Opened one at a time |
| **12. Final sweep** | Full bug, security, speed, and content check | **Gate 4:** ready for every class |
| **13. Selling** | Second-school setup, contracts, support, pricing | Lawyer and district agree |

**Unit 8 books come first** because Chemical Reactions matches the Precipitation lab.

---

## 12. Still open

### Needs Matt before Gate 0B [OPEN]

| # | Question | Default if any |
|---|---|---|
| 1 | Student Chromebook model and USB port type | None |
| 2 | Does the Jagstaff site load on a student Chromebook at school? | None |
| 3 | Who approves the site, Google login, and storing student work? | None |
| 4 | Who owns what a teacher creates, under the contract or district policy? | None. Settle before building |
| 5 | Teacher controls: classes, assigning, live view | Task P-01 drafts it |
| 6 | Budget for 3D models, hosting, and AI plans | None |
| 7 | Final currency name | Sparks |
| 7b | Public name if this is ever sold. Other school software already uses "Fenix" | Fenix Forum is the project name for now |
| 8 | Third person for walking, first person at the bench? | Yes |
| 9 | Third-party materials: check that no Flinn or publisher content is used | Matt's own only |

**Google login:** schools can mark accounts as under 18, and those students are blocked from outside apps until a Workspace administrator allows them. Start this early.

### Added to the plan, not discussed yet [DEFAULT]

- **First-day tutorial:** a short safety orientation that teaches the controls
- **Dropped Wi-Fi:** work saves constantly, and a student can pick up where they left off
- **Accommodations:** extra time, read-aloud, simpler steps, and fewer parts, set quietly per student
- **Sub mode:** a substitute can start a lab and see the room, but cannot see grades
- **Off switch:** the teacher can pause the shop, groups, or a whole room
- **End of year:** archive or delete student data on a schedule the district sets
- **Backups:** daily, with a practiced restore
- **Paper backup:** a printable version of each lab for when the internet is out
- **Bug button:** students and teachers can report a problem from any screen

### Risks

| Risk | Plan |
|---|---|
| Chromebooks cannot handle the 3D | Tested first, in Phase 1. Lower quality settings and the 2D view |
| School filter blocks it | Tested first. One web address, nothing loaded from other sites |
| Live connection limits | Section 9.2, load test, backup option |
| Art looks rough | Budget for real models. Matt approves the look at Gate 2 |
| Too much at once | One course at a time. Nothing opens half-finished |
| Ownership dispute | Settle before building |
| Wrong science | Matt checks every lab and book. Answers come from code |
