# App flows and clickable prototype

**Status:** Draft for owner review, November 7, 2026. PRD and README are not updated yet: the owner chose to finish the design first and correct logic and documentation afterwards.
**Figma:** file `gYz2eydZiQ5ezFcutqS6DL`, page `📱 Mobile App`. New components: page `🧩 UI Kit`, section `Components / Flows (draft)`.

---

## 1. What exists

25 sections hold 195 frames: 193 product screens and 2 map screens. `Coach / Dashboard` stays untouched until its replacement, Flow 03, is approved.

| Section | Covers | Starts at |
| --- | --- | --- |
| Flow 00 | Prototype map, all states | 0.1 |
| Flow 01 | Welcome, role, sign up, sign in, recovery, trainer profile, trial | 1.1 |
| Flow 01 variations | Three onboarding directions to compare: A phone, B lime, C bento. Sits to the right of Flow 01 | A.1, B.1, C.1 |
| Flow 02 | Guided hints on a demo client | 2.1 |
| Flow 03 | Schedule: home tab and its states | 3.1 |
| Flow 04 | Create sheet, add a client by hand | 4.1 |
| Flow 05 | Add a client with AI | 5.1 |
| Flow 06 | Invitation code, client limit | 6.1 |
| Flow 07 | Clients: list, search, filters, archive | 7.1 |
| Flow 08 | Client profile, consent, end of cooperation | 8.1 |
| Flow 09 | Measurements | 9.1 |
| Flow 10 | Book sessions | 10.1 |
| Flow 11 | Programs, templates, builder, library, assignment | 11.1 |
| Flow 12 | Create a program with AI | 12.1 |
| Flow 13 | Session and results | 13.1 |
| Flow 14 | Trial, paywall, cancellation, retention offer | 14.1 |
| Flow 15 | Profile, settings, feedback, account deletion | 15.1 |
| Flow 16 | Client joins a trainer | 16.1 |
| Flow 17 | Client workouts | 17.1 |
| Flow 18 | Client progress, consent, leaving a trainer | 18.1 |
| Flow 19 | Meal plans, product database, assignment | 19.1 |
| Flow 20 | Meal plan with AI | 20.1 |
| Flow 21 | Client nutrition | 21.1 |
| Flow 22 | Progress charts and photos | 22.1 |
| Flow 23 | Voice input | 23.1 |

Navigation: `Schedule · Clients · + · Programs · Profile`. No bell and no burger menu. The client bar is `Today · Calendar · Progress · Profile`. Schedule keeps the date and greeting at the top, at the owner's request, and switches between offline and online sessions with underline tabs instead of a long scroll. Rows no longer carry a format badge. Meal plans sit under the Programs tab.

---

## 2. Prototype

Starting points on the page: **Start here · Prototype map**, **Trainer · from first launch**, **Trainer · daily use**, **Trainer · nutrition**, **Client · joins a trainer**, **Client · daily use**, **Onboarding · Variant A / B / C**.

Sheets are full-size overlays with a dimmed background, so the screen underneath stays visible. Thinking and loading screens advance on a timer.

Checked by reading the file back: 961 interactions, no missing destination, every frame reachable from 0.1. **Not checked:** a full click-through in presentation mode, which cannot be run from the tooling used to build this.

---

## 3. Assumptions to confirm

Each of these is drawn so the flows can be walked. None is a decision yet; PRD labels stay as they are until the owner decides.

| Topic | What the prototype assumes | PRD status |
| --- | --- | --- |
| Scheduling (#4) | Weekly pattern creates dated sessions 8 weeks ahead, each editable alone. Owner's choice for the prototype | [O] |
| AI in the MVP | Two scenarios, entered from the plus sheet; nothing is written before confirmation | Out of scope in README and PRD §4.2 |
| AI privacy | Text goes to an external AI service; the trainer is told to send only what the action needs, and that weight, goals and health data can be entered by hand. No claim about training use or retention until confirmed (2026-11-19, see `docs/ai-assistant-spec.md` §6) | [O] |
| Navigation and home | Schedule replaces the Dashboard; `FR-HOM-01..03` would be retired | [A] |
| Session without a program | A session is a visit; the program fills it. Changes PRD §7 | [A] model |
| Format | Online or in person lives on the relationship | Not specified |
| Measurements | Girths, weight, change from start, table | Not specified |
| Who enters measurements | Both trainer and client are drawn | Open |
| Attendance | Session count and start date. Missed sessions need #33 | Not specified |
| Demo client | Anna appears after sign-up and can be removed | Not specified |
| Invitation (#1) | 6-digit code plus store links, valid 7 days. Links stay placeholders | [O] |
| Exercise parameters (#3) | Sets, reps, weight, rest, note; type and difficulty on custom exercises | [O] |
| Exercise aliases | Library entries carry per-locale synonyms so AI can match names | Not specified |
| Auth (FR-AUTH-04) | Email, Apple, Google | [O] |
| Pricing (#2) | $15 up to 50 clients, $25 up to 200. The owner's working numbers, top tier given as 25 or 30 | [O] |
| Retention offer | Reason first, then 50% for 3 months, once per account. Needs store billing support | Not specified |
| Trial expiry | Read-only for the trainer, clients keep assigned workouts | [A] proposed default |
| Feedback extras | Cancellation reason, one micro-survey, opt-in contact | FR-FB base is [C], extras are not specified |
| Telegram community | Owner's decision, November 10, 2026: in the MVP, to collect feedback. Offered once after the sign-up questions and before the demo tour, as StableFit does, then kept in Profile and on the feedback screen. **Not drawn yet** | Not specified |
| Dark as the default theme | All flow screens use Dark; a Theme setting offers Light and Same as phone. Read from "our theme should be the default", since Light already was | Not specified |
| Onboarding tone | Slides address the trainer as "ти", as the owner dictated. The rest of the app uses "ви" | Not specified |
| Nutrition in the MVP | Owner's decision, November 7, 2026: trainer or AI writes meal plans, built like programs. **2026-11-30: not part of the current MVP** (owner); this research is kept for a later release | Excluded in README, PRD and CLAUDE.md §2 rule 7 |
| Product database | Owner's decision: calories and macros come from a product database. **Source, licence and Ukrainian names are open** | Not specified |
| Daily targets | Trainer enters them by hand. No formula is assumed | Not specified |
| Allergies | Shown as a reminder with health consent. Not sent to AI and not checked automatically | Not specified |
| Food diary | Not drawn: clients only view the plan. Not requested | Not specified |
| Client photos | Owner's decision: in the MVP, with a separate consent. Client or trainer can add them | Out of scope [A] in PRD §4.2 |
| Progress charts | Owner's decision: in the MVP | Deferred by decision #5 |
| Voice input | Owner's decision: in the MVP, as an in-app recorder that produces editable text. Provider and audio retention are open | Not specified |

---

## 4. Design system changes

- **New, on UI Kit:** `Tab Bar`, `Week Day`, `Alert Banner`, `Client Card`, `Underline Tab`, `Format Switch`. `Bottom Navigation` was not modified.
- **Changed at the owner's request:** `Chip` and `Time Tab` have fully rounded corners and no stroke. Unselected `Chip` is a `bg/badge` plate; `Time Tab` keeps lime off the hours.
- **Dark palette:** `color/dark/400`, `500`, `700`, `800` lost their purple tint and match `dark/900`. Synced through `/tokens-sync`; the only value changes in the build are these four.
- **Language variables:** 678 new under `app/`, in `en` and `uk`. Screens open in `uk`; switch the `Language` mode on a frame to read English.
- **Demo content** (names, program names, exercise names) stays plain text, as trainer-authored content does.
- Last two words of each string are joined by a non-breaking space to prevent widows.

### 4.1 Home redesign, November 11, 2026

The owner picked **N.5 · Icons in the switch** (`427:23362`) as the home screen. It was drawn with raw colours and spacing; reconciling it changed the design system, and the schedule screens were rebuilt to match.

**Token changes.** Figma is ahead of `tokens.json` again — run `/tokens-sync` before any token commit.

| Token | Change | Why |
| --- | --- | --- |
| `color/dark/900` | `#1c1a22` → `#18161f` | The darker surface the owner drew and preferred. Re-themes every card in the app at once, since `bg/surface` aliases it |
| `color/dark/850` | New, `#1f1d26` | Primitive behind `bg/surface-raised` |
| `bg/surface-raised` | New semantic | A plate resting **on** `bg/surface` — an unselected hour tab inside the hour panel. The screen used a raw 3% white, which has no token and disappears on any other surface |
| `text/accent` | New semantic, lime in both themes | The date number of the selected day. It was bound to `bg/nav-active`, a navigation-bar token with no business on a day chip |
| `bg/selected` (Dark) | `color/neutral/0` → `color/dark/750` | The selected day and hour are now a lighter grey plate, not white |
| `text/on-selected` (Dark) | `color/brand/ink` → `color/neutral/0` | Follows from the above: white label on the grey plate |
| `space/6` | New, 6 | The hour panel's and the format switch's internal padding. **Off the multiple-of-4 scale** in the global preferences, added at the owner's explicit request |
| `Display/XS`, `Label/XS` | New text styles, Manrope Bold 20/28 and SemiBold 12/16 | The selected day is set heavier than the others. Same metrics as `Heading/SM` and `Caption/XS`; only the weight differs |

**Component changes.** `Week Day` is 48×72 with `radius/2xl`, the date above the weekday, the session dot removed, and the selected variant on `bg/selected` with a lime date. `Time Tab` unselected sits on `bg/surface-raised`. `Tab Bar` lost its top border. `Format Switch` is new: a pill holding gym and online as segments with icons and counts, replacing the two `Underline Tab` instances, which are now unused on Mobile App.

**Screen changes.** Every week strip uses `space/8` between days. On Flow 03 the schedule and online panels have `space/6` padding, `radius/3xl` and no stroke, and each `Schedule Row` sits in its own `Client card` on `bg/surface` — the hour panel reads as a container of cards rather than a bordered box. 14.4 follows the same treatment.

**Not touched:** onboarding colours, as agreed — app screens are approved first. The warning `Alert Banner` on the schedule screens also stays until the notification question below is settled.

Read back across all screens: no text under 12, no text without a style, gaps and radii bound to variables, nothing overflowing the screen edge. Screens were reviewed in dark mode and Ukrainian. English was only rendered on Schedule, and light mode has not been reviewed since dark became the default.

---

## 5. Known limitations

- **Controls do not change state.** Radios, checkboxes, switches and chips show one state, and typing is not simulated. The paths work; the toggles do not.
- **`Chip` is 40 high**, under the 48 target in CLAUDE.md §4.3, so filters and day chips need a hit area or a component decision.
- **Unselected `Chip` nearly disappears in light mode:** `bg/badge` is #f0f0f0 on a #f4f4f4 canvas. Fine while dark is the default; needs a fix if light stays.
- **Generated CSS still treats light as the base:** `:root` is light and dark sits under `[data-theme="dark"]`. The app must set the dark theme at start until the pipeline is decided.
- **Tab bar scroll inset is a raw 96.** Space tokens stop at 64. It reserves room for the floating bar rather than setting rhythm, but it is a token decision to make.
- **Illustrations and photos are placeholders.** Exercise image sourcing is open, and grey blocks stand in for client photos.
- **Nutrition values are illustrative.** They are not taken from a real database.
- **No legal copy for nutrition or photos.** Wording needs review before release.
- **`Need a plan` reads `Потрібна програма`** because the existing catalog entry was reused; the owner calls it `Потрібен план`.
- **The 8.3 Health chip jumps to 8.4**, so the not-shared state can be seen. A real app would not do this.
- The `Flow components` sidebar is short. Long-form reference comes after approval.

---

## 6. Ideas captured, not designed yet

Recorded November 9, 2026 at the owner's request. Neither is in the prototype or the PRD yet.

| Idea | What the owner said | Open points |
| --- | --- | --- |
| **Reschedules and counting every session** | Committed. Every session counts, which matters for managing clients. The client enters the first day of training; each session is then marked done or not done at its end, possibly prompted by a pop-up; the trainer can mark it too. | Who enters the first day; the exact "missed" rule (decision #33); what happens when trainer and client disagree. Builds on FR-SCH-10..14, still labelled future in the PRD |
| **Kids' football coach persona** | A later phase, after the item above. Gym metrics do not fit; football needs its own. | Which metrics; children's data and parental consent; group and team sessions |

### 6.1 Quick booking and notifications — decided November 12, 2026

Raised November 11, 2026 from the owner's conversation with a working trainer, explored in a side section, and **resolved**. The side section is deleted; what survived now lives in the main flows.

Not every client will use the app, and a busy trainer cannot always fill in a full record — he books someone for a trial at 10:00 tomorrow and that person may never return. So bookings must be able to exist without client details.

| Decided | Where it lives now |
| --- | --- |
| `Швидко записати клієнта` sits directly after `Додати клієнта` in the create sheet, each line explaining itself | `4.1 · Create sheet` |
| A quick-booked person keeps a chip on the schedule row until the record is filled in | `3.15 · Записаний без профілю` |
| A bell with a red dot in the home header opens a notification centre | `N.5` header, `3.13`, `3.14` |
| Two tabs: `Потребує дії` and `Оновлення`, the same size and rhythm as the home switch | `3.13`, `3.14` |
| One card per client — never "3 clients need a programme" rolled into one | `3.13` |
| The tone lives in the **icon**, on a 36 x 36 round plate; the card keeps `bg/surface` | `Notification Card` |
| No inline link button on a card — the whole card is the target, with a `chevron-right` on the right | `Notification Card` |

**Rejected:** a persistent "needs attention" list whose items stay until resolved — "it may annoy trainers". Also rejected: a count on the Clients tab alone, a dismissible "what's new" card, and the bell variants other than red dot.

**Replaced:** the `Alert Banner` reading `3 клієнтам потрібна програма` is removed from all 23 screens that carried it. The notification centre and push notifications cover it, and the banner stole a block from a home the owner wants clean.

Still open: what happens to bookings nobody ever completes — keep, prompt or auto-remove — and whether they count toward the plan's client limit, which belongs to the deferred pricing talk.

## 7. Design-system changes, November 12, 2026

### 7.1 Selection must change weight, not only colour

**[C]** A selected option differs from an unselected one by **weight as well as colour**, so the state survives a colour-blind or low-contrast reading (WCAG 1.4.1). The mechanism already existed in the type scale: `Body/*` is Regular 400, `Label/*` is SemiBold 600 at the same size and line height.

| Component | Unselected | Selected |
| --- | --- | --- |
| `Time Tab` | `Body/SM` | `Label/SM` |
| `Format Switch` | `Body/SM` | `Label/SM` |
| `Choice Tile` | `Body/MD` | `Label/MD` |
| `Chip` | `Body/SM` | `Label/SM` |
| `Segment Tab` | `Body/SM` | `Label/SM` — already correct |
| `Tab Bar` | `Caption/XS` | `Label/XS` — already correct |
| `Week Day` | `Heading/SM` + `Caption/XS` | `Display/XS` + `Label/XS` — already correct |

**[A]** `List Item` is deliberately left out. Its title is `Label/SM` (14, SemiBold — card titles are 14 since 2026-11-19) in every state because a sheet row is an action, not a selection; making the default Regular would flatten it against its own subtitle. If a selectable list row appears later, it needs its own state, not a change to this one.

### 7.2 `Sheet Header` component

**[C]** All 32 bottom sheets were hand-built from the same two frames — a grabber and a heading row with a close button. They are now one component, `Sheet Header`, with a `Title` text property and a `Show close` boolean.

The sheets themselves were already correct in shape: 390 wide, flush to the left, right and bottom edges, with the top two corners rounded. They do not float.

### 7.3 `Notification Card`

**[C]** Three tones — Warning, Info, Success — carried entirely by the icon colour on a 36 x 36 round plate of `bg/action-secondary`. The card is always `bg/surface`. Properties: `Title`, `Subtitle`, `Show actions`, `Show chevron`, `Tone`.

**[A]** `Show actions` and `Show chevron` are mutually exclusive in practice: a card with buttons answers in place, a card without them opens a screen.

### 7.4 First-run tour — five hints

**[C]** `Flow 02 · Guided hints` ran on a home screen two redesigns old. All five screens now carry the current home, and every line is the owner's own copy, in the "ти" voice.

| Step | Highlights | Title |
| --- | --- | --- |
| 1 / 5 | Anna's card in the schedule | Знайомся, це Анна |
| 2 / 5 | the day ribbon | Плануй тренування за днями |
| 3 / 5 | the format switch **and** the hour tabs together | Зал і онлайн |
| 4 / 5 | the bell in the header | Не пропускай важливого |
| 5 / 5 | the central `+` | Швидко додавай усе необхідне |

**[C]** The tour ends on `+` on purpose: it leads to the first real action rather than finishing on another piece of furniture. The tab hints for Clients and Programs were deleted — "Програми та шаблони" over a highlighted tab icon teaches nothing.

**[C]** Behaviour: an `X` in the card's top-right closes the **whole** tour, not one step; steps 1–4 carry `Далі` and step 5 carries `Готово`; each hint is shown once and never returns. The `X` is a 48 touch box whose 24 glyph is aligned to the card's 16 padding, so the box overhangs into the padding rather than inflating the card.

**[C]** Every highlight is a rounded square at `radius/xl` (20), the `+` included. A circle around the round `+` button read as a different kind of mark.

**[C]** The week strip carries **no session dots**. The old hint promised them and the design never had them; dots on fourteen days would crowd a strip the owner wants clean. The hint explains the strip itself instead.

### 7.5 Contextual hints — agreed, not designed

**[A]** The rest of the teaching happens inside the sections, one hint per feature, shown once, with only an `X` or `Зрозуміло` and **no step counter**. Agreed November 12, 2026; to be designed once the screens are final.

| First visit | Hint |
| --- | --- |
| Клієнти | **Усі клієнти під рукою** — Відкрий профіль, щоб переглянути програму, заміри та історію тренувань. |
| Профіль Анни | **Усе про клієнта в одному місці** — Програми, робочі ваги, заміри та прогрес — усе тут. Спробуй внести зміни. |
| Програми | **Створюй один раз — використовуй знову** — Зберігай програми як шаблони та призначай їх іншим клієнтам. |
| Сповіщення | No pop-up — the bell was already explained at step 4. Demo notifications from Anna, or a short inline line that does not block the screen. |

**[A]** A contextual hint points at the useful control, not at the section icon: "Створити шаблон" on the first visit to Програми, not the tab itself. After the tour, the natural next nudge is to open Anna's profile and change a working weight.

**Does an online-only trainer need a schedule at all?** Answered on November 12, 2026 — see §8.

**[O] Remaining "ви" copy.** Several sheet headings still address the trainer as "ви" — `Ви використали всі 3 місця`, `Ваша оцінка` — and the strings are bound to the `Language` collection, so fixing the tone means editing variable values in both modes, not screen text. A pass of its own.

---

## 8. How a trainer works — one home, two switches

**[C] Decided November 12, 2026.** Trainers do not divide into "gym" and "online". They divide into three ways of working, and the third one is the one that breaks a schedule built on hours:

| Way of working | Does a session sit on an hour? |
| --- | --- |
| In the gym | yes |
| Online, live — a call at a set time | yes |
| Online, self-directed — the trainer writes the workout, the client does it when they like | **no** |

A trainer can run more than one of these at once, and most hybrid trainers do.

### 8.1 One component, not four screens

**[C]** The obvious reading of the three ways above is four different home screens. It is the wrong one: four screens is four things to keep in step forever, for one person (CLAUDE.md §0).

There is **one** home. Two of its rows are switched off when the trainer has nothing to switch between:

| Row | Shown when |
| --- | --- |
| Format switch | the trainer has two sides to switch between — gym and online, or two kinds of online |
| Hour tabs | the side being shown has sessions that sit on an hour |

**[C]** A switch with one tab switches nothing and only takes space. If there is one side, there is no switch.

**[C]** When the hour tabs are off, the day holds a single list under a section heading (`Онлайн сьогодні · 5`). The hours and the heading are the two ways of grouping one day; exactly one of them is on.

**[C]** The week strip is always there. Scheduling is per-date (PRD decision #4), so a self-directed workout still belongs to a day even when it belongs to no hour.

### 8.2 `Home · Schedule` — the component

Main component on `🧩 UI Kit`, instances on `📱 Mobile App`.

| Property | Type | Does |
| --- | --- | --- |
| `Show formats` | boolean | the format switch |
| `Show hours` | boolean | the hour tabs inside the card |
| `Show heading` | boolean | the section heading that replaces them |
| `Heading` | text | its title |
| `Heading count` | text | its count |

`Format Switch` gained `Label A`, `Label B` and `Show icons`, so the same component carries `Зал / Онлайн` and `За годинами / Без годин`. **[A]** The second pair has no icons: both sides are online, so a dumbbell and a wifi glyph would be a lie, and inventing two more icons buys nothing a word does not say.

**[C]** The two online labels are `За розкладом` and `Самостійні`, confirmed November 13, 2026. They are the words the trainer already chose in onboarding — `Зі мною наживо за розкладом` and `Самостійно за моїми програмами` — so one vocabulary runs from the question to the screen.

**[A]** `За годинами / Без годин` was built first, on the grounds that the hour is the only real difference and that a self-directed workout is also planned for a day. The objection stands on its own, and the owner overruled it on the shared-vocabulary argument: here `за розкладом` is short for "за розкладом зі мною", which the onboarding wording establishes. Keep the two in step: changing one label means changing the other.

**[A]** `Show hours` and `Show heading` are two booleans for one choice, and nothing in Figma stops both being on. A `Grouping` variant would enforce it, at the price of a second copy of the whole screen. One copy that can be set wrong beat two copies that drift apart.

### 8.3 The five configurations

`Flow 03a · Home · configurations` on `📱 Mobile App`.

| | Trainer | Switch | Hours | Heading |
| --- | --- | --- | --- | --- |
| A | gym only, or live online only | — | yes | — |
| B | gym and online | `Зал / Онлайн` | yes | — |
| C | self-directed online only | — | — | `Онлайн сьогодні` |
| D | online both ways, hours side | `За годинами / Без годин` | yes | — |
| E | online both ways, no-hours side | `За годинами / Без годин` | — | `Без прив’язки до часу` |

A and C are the two one-format homes; B, D and E are the same screen with its switch set differently.

### 8.4 Onboarding asks twice

**[C]** `1.13 · Question · format` keeps its question — `Як ти тренуєш?` — with `Офлайн, у залі` / `Онлайн` / `Гібрид`.

**[C]** `1.13a · Question · online kind` is the same step with the follow-up revealed, not a new screen. It appears only for `Онлайн` and `Гібрид`:

> **Як проходять онлайн-тренування?** Можеш обрати обидва варіанти.
> · **Самостійно за моїми програмами** — Клієнт тренується сам, у зручний час.
> · **Зі мною наживо за розкладом** — Заняття наживо, у визначений час.

**[C]** Multi-select. A trainer can have five self-directed clients and one on Zoom, and that is not an edge case.

**[C]** `Choice Tile` gained `Description` and `Show description` for this. One-line tiles stay 56 through a minimum height; a tile with a description grows to 72.

**[C]** A question and its options are now one container with a 12 gap, 24 to the next question (CLAUDE.md §4.10). With two questions on a screen the grouping has to be visible, and the rule holds for the other question screens too — 1.12, 1.13, 1.14 and 1.16 were regrouped the same way.

### 8.5 The tour follows the home

**[C]** Mark 3 of the first-run tour (§7.4) points at the format switch, so it exists only when the switch does. Configurations A and C have no mark 3, and the tour counts four.

**[C]** `2.3a · Hint · format · online` is the mark for a trainer who is online both ways: `Два види онлайн` — *Наживо — заняття у визначений час. Без годин — ті, що клієнт робить сам.*

The other four marks — Anna, the day ribbon, the bell, the `+` — do not depend on how the trainer works.

### 8.6 The answer is a starting point, not a setting

**[A]** A trainer who said "gym only" in onboarding and takes their first online client two months later must be able to create that session there and then, not go hunting in settings for the answer they gave once.

- the onboarding answers choose the **first** configuration
- the format, and the time if there is one, are chosen when a session is created
- a format that starts being used turns its side of the switch on by itself
- nothing ever turns itself **off** — a switch vanishing on its own is worse than a switch with a quiet side
- the formats stay editable in the profile

**[O]** Where that lives in the profile is not designed.

## Add client — questionnaire step (2026-11-18)
- [C] One list. The two built-ins come first with «Стандартна», then one divider and the trainer's own questionnaires from the Library. With no custom questionnaires there is no divider and no empty state. A long list scrolls, and the footer stays.
- [C] Defaults by service: Тренування → «Тренування», Харчування → «Харчування», Повний супровід → both. Zero selected is valid.
- [C] Manual choices persist on back and forward. Defaults are reconsidered only when the service changes, and manual picks are never silently dropped.
- [C] Selecting sends nothing. Selected questionnaires attach to the client being created, by stable questionnaire ID; delivery follows the existing invitation flow.
- [C] Semantics: service and format are a radio group; questionnaires are checkboxes. All three share one visual.

## Quick Add — required fields (2026-11-18)
- [C] Required: name, booking type (preselected «У залі»), date. Time is required for «У залі» and «Онлайн наживо», and hidden and not required for «Онлайн самостійно».
- [C] 2026-11-25: the name is two fields, «Ім’я *» and «Прізвище» (optional), on every B screen, so the rule a first name is enough is visible. The AI quick booking uses the same rules (ai-assistant-spec §11.3).
- [C] VoiceOver reads the asterisk as "required".

## Quick Add — date outside the visible week (2026-11-18)
- [C] The calendar button next to «Дата» opens the native iOS graphical date picker: SwiftUI `DatePicker` `.graphical` with date only, or UIKit `UIDatePicker` `.inline`, in a system sheet. It follows the system dark appearance and the uk-UA locale, so the week starts on Monday.
- [C] Past dates are disabled for a new booking. Today is in the tint colour, and the picked date is filled.
- [C] «Готово» confirms: the sheet closes, and the week strip jumps to that week and selects the date. A time already chosen stays. Swiping down cancels and keeps the previous date.
- [C] Same behaviour from C/01 (empty) and C/02 (opened from a schedule hour). One frame shows it: `CREATE / C / 07 · Дата · календар` (874:13461).
- No prototype links, per the owner's standing rule.

## Workouts — own workouts and Trenumi templates (2026-11-18)
Source: `trenumi_workout_templates_v2.json` (owner, 2026-11-18; supersedes v1). It is an editorial draft that needs coach review.
- [C] Two sources, always separated. **Твої тренування** holds the trainer's own workouts: manual ones, saved template copies and AI drafts. **Шаблони Trenumi** holds six official templates under a «Для жінок / Для чоловіків» filter. The filter means two example splits, not the client's sex: any template can be used for any client, and nothing is chosen by gender.
- [C] IDs: TR-WO-F-001 «Низ тіла A» (5), F-002 «Верх тіла» (5), F-003 «Низ тіла B» (4), M-001 «Груди + біцепс» (5), M-002 «Ноги + плечі» (5), M-003 «Спина + трицепс» (5). Exercise IDs link to the 341-exercise catalogue.
- [C] One record set feeds «З шаблону» (D/02), Library › Тренування (LIBRARY/02, 02a) and the saved state (D/06). In Figma this is one master, `Trenumi Templates` 881:2744.
- [C] Library → template row → preview (LIBRARY/02b) → «Використати шаблон» → builder. From «З шаблону», a row goes straight to the builder.
- [C] The builder always holds an editable copy with the template's own sets, reps, rest, per-side flag, notes and exercise IDs. The generic 4 × 8–12 · 60 s applies only to an exercise added by hand. Saving adds the copy to «Твої тренування»; the official record never changes.
- [C] Per-side exercises show «на кожну ногу»; rest is taken after both sides. Warm-up / activation sets (`set_type: warmup`) are separate from working sets.
- [C] No duration is shown as a promise (45–60 min is guidance only), no client weights are stored in templates, nothing is auto-assigned, and nothing is scheduled. Multi-week programs stay in Phase 1.
- [O] There is no MVP screen yet for assigning a saved workout to a client. 8.8 says «Призначити програму» and 8.2 shows «Програма · 8 тижнів», which is the Phase 1 program model.

## Exercise detail (2026-11-18)
Source: `trenumi_exercises_catalog_v2.json`, taken from the owner's image work package. It has 341 entries and is an editorial draft that needs review by a certified coach.
- [C] One master, `Exercise Detail` 886:2802, one layout since 2026-11-30. Content top to bottom:
  - photo (`image_filename`), 350 × 300, 7:6
  - `name_uk`
  - chips `exercise_type` · `primary_muscle` · `equipment`
  - one comprehensive description (see «Library — final refinements»)
  - a footer pinned above the home indicator with «Дивитися відео» (LG), see «Library — final refinements».
- The «Детальна техніка» accordion and the `Technique=Expanded` variant were removed on 2026-11-30.
- [C] `video_url` per exercise ID. The button shows only when a verified URL exists, and it opens the video outside the app (system browser or the YouTube app). The catalog has no `video_url` field yet, and the verified list will arrive separately.
- [C] «Додати до тренування» appears only when the screen is opened from workout creation (D/08). The standalone library (LIBRARY/04a) hides it. Favourite is a white star, filled when on.
- [C] No client weights, sets, reps or rest here, and no trainer notes; they belong to the workout or the session.
- [O] The package's `references/*.png` are style references only, not approved exercise photos.

## Field types (2026-11-18, owner rule for the whole product)
- [C] **Date**: a compact system calendar next to the field (`DatePicker(.compact)`). **Time**: a compact system hours/minutes wheel next to the field. **One of a list of numbers** (sets, rest): a popover with `Picker(.wheel)` next to the field. **Exact number** (weight, height, age, measurements): a typed value on the number or decimal pad, fractions allowed («62,5 кг»). **Weekdays for a repeating schedule**: Day Picker chips.
- [C] Inside a form or sheet a pick updates the draft at once; «Зберегти» applies and «Скасувати» discards. Popovers have no «Готово».
- [O] The build check (does the popover open next to the field on an iPhone) is pending — there is no app code yet (CLAUDE.md §2).

## Pickers open over a dimmed screen (2026-11-18, owner)
- [C] While a date, time or number picker is open, the screen is dimmed (`bg/overlay`), the active field sits above the dim in Focus, and the picker is anchored under it. A wheel picker is as wide as its field.
- [C] Pickers are Apple's components from the official UI kit (iOS 18 library in the file), not redrawn.

## Questionnaire step — defaults, not «Стандартна» (2026-11-18, owner; supersedes the chip)
- [C] No «Стандартна» chips and no headings. Above the divider are the trainer's current default questionnaires; below it are all other available questionnaires. The check means «chosen for this client».
- [C] Trenumi's initial defaults are «Тренування» and «Харчування». When the trainer makes their own questionnaire the default for one of these types, it moves above the divider and the previous default moves below. Creating a questionnaire does not change the default on its own.
- [C] On the first visit the step preselects the current default by service (Тренування → the training default, Харчування → the nutrition default, Повний супровід → both). The trainer can change it, and returning with the same service keeps the manual choice. The nutrition branches apply only if those services are enabled in the MVP.
- This resolves the earlier [O] about Library 03b «Використовувати за замовчуванням» (since 2026-11-30 the checkbox «Зробити анкетою за замовчуванням»).
- [C] 2026-11-30, owner: removing the default from the trainer's questionnaire, or deleting or archiving it, falls back to the Trenumi questionnaire for that category. Defaults are per trainer. The assistant, this step and the Library settings resolve the default through one shared rule. Full rule: ai-assistant-spec §12.17.

## Library — questionnaire builder (2026-11-30, owner; approved the same day)
- [C] One builder, LIBRARY 03b (`583:652`), for three starts: a new questionnaire from scratch (03 «+»), a copy of a Trenumi template (03a «Редагувати»), or the trainer's own questionnaire. The AI Create Flow keeps its bottom sheets for manual edits; the full builder is Library only.
- [C] Builder: «Назва», the question list with a drag handle on each row to reorder, a tap on a row opens the question (03c), «Додати питання», the default row at the end (superseded 2026-11-30, see «Library — final audit»), and «Зберегти анкету».
- [C] «Категорія» (Тренування · Харчування) under the name. A default belongs to a category, so every questionnaire needs one; a copy keeps its template's. Owner approved 2026-11-30.
- [C] Defaults: one per category. It takes effect on «Зберегти анкету». Creating a questionnaire never sets it. Full rule: ai-assistant-spec §12.17. The Info banner was replaced on 2026-11-30 by the compact default row (see «Library — final audit»).
- [C] Question page, 03c (`1405:2`): a full page, not a sheet and not inline. Back arrow and a centred title. Question text, answer type, «Обов’язкове питання», and answer options when the type has them. Buttons and the required control changed on 2026-11-30 (see «Library — final audit»). [A] The bin in the app bar deletes the question.
- [C] Answer types, 03d (`1405:378`): один варіант, кілька варіантів, короткий текст, довгий текст, так або ні, число, дата, шкала оцінки. A plain single-choice list: a tap picks the type and goes back, with no control and no confirm button. One page serves every type; the question page shows «Варіанти відповіді» only for the two choice types.
- [C] Options of a choice question: add («Додати варіант»), delete (×), reorder (drag handle).
- [A] Switching away from a choice type keeps its options in the draft until the question is saved, so switching back restores them.
- [C] Rating scale settings follow the common form-builder pattern; no screen is drawn (owner, 2026-11-30). On 03c, the scale type replaces «Варіанти відповіді» with:
  - «Від» (0 or 1) and «До» (2 to 10), each a compact system picker by its field. The default is 1 to 5. The pickers only offer valid values, so «Від» is always below «До»;
  - two optional text fields for the end labels, «Підпис для найменшого» and «Підпис для найбільшого». Empty labels are not shown to the client.
- [C] Validation follows the common inline pattern; no screen is drawn (owner, 2026-11-30):
  - «Зберегти» and «Зберегти анкету» stay enabled. A tap with a problem shows the error under the field, in the `Error` state of `Text Field` or `Textarea`, scrolls to the first one and focuses it. Errors are not shown while typing; each clears as soon as its field is fixed.
  - Leading and trailing spaces are trimmed. A field with only spaces counts as empty.
  - Question (03c): the text is required. A choice question needs at least two options; empty options are dropped on save; two options with the same text are an error.
  - Questionnaire (03b): the name and at least one question are required. The category always has a value.
  - Messages (uk · en): «Напиши текст питання» · «Write the question»; «Додай щонайменше два варіанти» · «Add at least two options»; «Такий варіант уже є» · «This option already exists»; «Додай назву анкети» · «Add a questionnaire name»; «Додай хоча б одне питання» · «Add at least one question».
- [C] Saving:
  - «Зберегти» on 03c updates only that question in the questionnaire draft and returns to 03b. «Скасувати» returns without the change.
  - «Зберегти анкету» saves the whole questionnaire, the default flag included.
  - Changes are never lost by accident. Back, swipe back or «Скасувати» with unsaved edits shows the iOS alert «Не зберігати зміни?» with «Залишитися» and «Не зберігати» (03c-b, `1406:645`). Leaving the builder with an unsaved draft asks the same.
  - [A] The draft also survives the app going to the background.
- [C] Keyboard, 03c-a (`1406:2`): the focused field scrolls above the keyboard, and the footer stays under it.
- Strings: 30 new `app/questionnaires/*` variables in `Language`, uk and en. The old `use-as-default` string is no longer used on these screens.

## Library — Training page (2026-11-30, owner)
- [C] Compact centred title «Тренування» with the back arrow on the left and «+» on the right. The large title stays only on the Library home (LIBRARY 01).
- [C] Two tabs replace the sections: «Твої тренування» and «Шаблони Trenumi», the `Segment Tab` pair from Notifications, without counts.
- [C] The page opens on «Твої тренування», which lists only the trainer's own saved workouts. [A] Going back from a workout keeps the tab the trainer was on; a fresh open from the Library home starts on «Твої тренування».
- [C] «Шаблони Trenumi» has compact chips «Для жінок» and «Для чоловіків». They are editorial collections, not a gender limit, and one template can be in both.
  - [A] The chips are optional and single-select. With none selected the tab shows every template once; tapping the selected chip clears it.
- [C] Search, «Назва тренування», works only inside the active tab. In templates it also respects the selected chip.
  - [A] Each tab keeps its own query; switching tabs shows that tab's query and results.
  - [A] Matching ignores case, extra spaces and hyphens, like exercise search.
  - [A] No results: the exercise library pattern, «Нічого не знайдено» with a hint and a button that clears the search or the chip.
- [C] Empty «Твої тренування»: the tabs stay visible, search is hidden, and the empty state shows «Ще немає тренувань», «Тут з’являться твої тренування. Створи нове або збережи копію шаблону Trenumi.» and the primary «Створити тренування». [A] The button opens the same flow as «+».
  - [C] The empty state has no «+» in the header, because «Створити тренування» is already the main action (owner, 2026-11-30). The title stays centred. «+» stays on the filled «Твої тренування» and on «Шаблони Trenumi».
- [A] Long names wrap to two lines, then end with an ellipsis. Tab labels are fixed and fit at 390 in uk, the longer locale.
- [A] The header and tabs stay pinned while the list scrolls under them; the tab bar stays, and the list's bottom padding clears it.
- [A] Loading and error follow the existing patterns: skeleton rows, then an inline error with «Спробувати ще раз».
- Figma: LIBRARY 02 (`582:782`), 02c «Шаблони Trenumi» (`1411:369`, drawn with «Для жінок» on), 02a empty (`582:929`). The `Trenumi Templates` component (`881:2744`) is no longer used on these screens.
- Known: the `Scroll` bottom padding of 96 on these screens has no spacing token (it was there before); a token decision, not a local fix.

## Library — final audit (2026-11-30, owner)
Design and rules for handing Library to iOS. Nothing here is implemented: there is no application code yet (CLAUDE.md §2). Labels: [C] owner brief of 2026-11-30, [A] standard behaviour chosen to fill a gap, [O] open.

### Workouts
- [C] No extra filters for own workouts in the MVP. Search is enough.
- [C] «+» on the filled tabs and «Створити тренування» on the empty state open the approved Create workout routes («З нуля», «З мого тренування», a template, AI; see «Create workout — four routes»). Nothing new is built for Library.
- [C] Trenumi templates are read-only. Editing one creates the trainer's own copy («Використати шаблон», LIBRARY 02b); the template never changes.
- [C] Own workouts can be renamed, duplicated and deleted.
  - [A] Long press on a row opens the system context menu: «Перейменувати», «Дублювати», «Видалити». Swipe left on a row also offers «Видалити». The same actions sit in the ⋯ menu of the workout screen.
  - [A] «Перейменувати» opens a system alert with one text field, prefilled; the validation rules of the builder apply.
  - [A] «Дублювати» adds «<name> (копія)» right under the original; the copy is a separate workout.
  - [A] «Видалити» asks first: «Видалити тренування?» with «Скасувати» and the destructive «Видалити».
- [C] Deleting an own workout removes it from the library only. Workouts already assigned to clients and the session history stay; they keep a snapshot of the workout as assigned.

### Own exercises
- [C] Trainers create their own exercises. «+» on LIBRARY 04 opens «Нова вправа» (LIBRARY 05 `1420:5038`, end of form 05a).
- [C] Fields: «Назва вправи», «Основна група м’язів», «Опис» and «Фото або ілюстрація» are required (*) since 2026-12-01 (owner). Optional: «Додаткові групи м’язів», «Тип вправи», «Обладнання», «Посилання на відео». Optional fields are never forced.
  - [A] The main muscle group is single-select; other groups and equipment are multi-select; the type is single-select. The main group cannot also be picked as an extra one.
  - [A] Video is a link only (YouTube, Vimeo or another https address) and opens outside the app. There is no video upload or hosting in the MVP (CLAUDE.md §3). A link that is not https shows «Перевір посилання».
  - [A] The photo comes from the camera or the photo library through the system picker; one image, cropped to the catalogue ratio.
  - [C] One «Опис» field since 2026-12-01 (owner): the two technique fields were merged, so the form matches the detail, which shows one description.
- [C] Own exercises can be created, edited and deleted. Official Trenumi exercises cannot: their ⋯ menu has only «Повідомити про помилку».
- [C] Own exercises appear in the general catalogue and in the workout builder, next to official ones.
  - [A] They are told apart without a badge: the «Мої» quick filter, the subtitle «Моя вправа · <група>». Since 2026-12-01 an own exercise always has a photo, so there is no placeholder thumbnail.
- [C] An own exercise already used in saved workouts:
  - [A] Editing it updates the library workouts that use it; workouts already assigned to clients keep their snapshot.
  - [A] Deleting it asks first and names the count: «Вправа є в 3 тренуваннях. Вона залишиться в них, але зникне з каталогу.» The exercise is hidden from the catalogue and the builder; saved and assigned workouts keep it.
- [C] CREATE D/09 (`314:5520`) uses the same `Custom Exercise Form` as LIBRARY 05 since 2026-11-30 (exercise-library-spec §6.3).

### Exercise screen
- [C] Superseded on 2026-11-30 by «Library — final refinements»: one description, no accordion, «Дивитися відео» pinned at the bottom.
- [C] The star adds or removes the exercise from favourites. It starts off.
- [C] ⋯ holds «Повідомити про помилку» (§10 of the spec).

### Error reports and Telegram (requirement, not built)
- [C] The report sheet stays as drawn (LIBRARY 04c): a problem type, an optional comment, «Надіслати».
- [O] Delivery to Telegram is a requirement for the future backend. It is not connected or tested. Full flow in exercise-library-spec §10.

### Questionnaires list
- [C] LIBRARY 03 (`583:461`): compact centred title «Анкети», back arrow, «+» for a new questionnaire.
- [C] Two tabs, «Тренування» and «Харчування» (`Segment Tab`). Each tab shows only its category.
- [C] The active default comes first, with «За замовчуванням» in its subtitle. The rest of the category follows, including the Trenumi questionnaire once the trainer has replaced it.
- [C] Search, «Назва анкети», covers the active tab only. No match: «Анкет не знайдено», «Спробуй іншу назву», «Очистити пошук» (LIBRARY 03e `1417:134`). The tabs stay.
- [A] The tab that opens first is «Тренування».

### Cards
- [C] Cards have a fill and no decorative border: `List Item` on `bg/surface`, radius 20, padding 12/16, title `Label/SM`, subtitle `Body/SM`, 12 between cards. The bordered «Question» cards on 03a were replaced with `List Item`.
- [C] Inputs keep their border (`Text Field`, `Textarea`). Focus, error and selected states use their semantic tokens, never a local colour.

### Default questionnaire block
- [C] A compact row at the end of the builder: «Анкета за замовчуванням» on the left with «Автоматично пропонувати новим клієнтам» under it, the checkbox on the right (`List Item` with `Select`). The whole row toggles it.
- [C] When the category already has another default, a secondary line appears under the row: «Замінить поточну анкету Trenumi. Попередня залишиться в бібліотеці.» If the current default is the trainer's own, the line uses its real name: «Замінить «<назва>». Попередня залишиться в бібліотеці.»
- [C] It applies only on «Зберегти анкету». A category has one active default.
- [C] Deleting the trainer's default questionnaire, or moving it to the other category, makes the Trenumi questionnaire the default again for the category it left.

### Question editor
- [C] «Обов’язкове питання» is the first card of «Налаштування відповіді». Since 2026-12-01 every setting there is a `List Item` card with the shared `Checkbox` (see «Owner corrections 2026-12-01»). Checking changes only the editor's state; «Зберегти» writes it to the questionnaire draft.
- [C] «Зберегти» is the primary full-width button; «Скасувати» is the secondary one under it. They are never placed side by side to save height.
- [C] The footer sits above the home indicator (32 bottom padding); the page scrolls above it, and with the keyboard open the focused field scrolls above the keyboard (03c-a).
- [C] The page stays a full screen. «Зберегти» updates only this question in the draft; «Зберегти анкету» saves the questionnaire.

### «Так або ні» settings
- [C] One type covers the four answer sets of the Trenumi questionnaires; there is no separate type per combination:

  | Trenumi answer set | «Не хочу відповідати» | «Дозволити пояснення» |
  | --- | --- | --- |
  | Так / Ні | off | off |
  | Так / Ні / Не хочу відповідати | on | off |
  | Так / Ні + пояснення | off | on |
  | Так / Ні / Не хочу відповідати + пояснення | on | on |

- [C] The explanation is a separate text field, not another answer option. With it on, its card grows to hold the dependent settings: «Коли показувати пояснення» (select field: «Завжди», «Після «Так»», «Після «Ні»») and «Пояснення обов’язкове». It is optional by default. With it off they are hidden and take no space. LIBRARY 03c-c `1417:1455` (on) and 03c-d `1446:8110` (off).
- [A] The explanation never shows after «Не хочу відповідати». A required explanation is required only when its condition is met.
- [A] The client sees the field labelled «Розкажи детальніше», as in the Client App today.
- [C] All eight answer types stay: один варіант, кілька варіантів, короткий текст, довгий текст, так або ні, число, дата, шкала оцінки.
- Client App check, screens unchanged: CLIENT Q/03 already shows a details field after «Так», and Q/06 shows a warning after «Так». Both are covered by «Після «Так»». Number, date and scale got client screens on 2026-11-30 (see «Library — closure»).

### Exercise filters
- [C] Superseded on 2026-11-30: chips are 8 apart horizontally and 0 between wrapped rows (see «Library — final refinements»); groups keep 24 between them and 12 from their title.
- [C] On the raised sheet surface, inactive chips use `bg/action-secondary`, the surface of the rows in the Create sheet. Selected chips keep the lime text and get a lime outline (`border/accent`). This is the new `Surface=Sheet` variant of `Chip`; chips on dark screens are unchanged (`Surface=Default`).
- [C] Multi-select inside each group; groups combine (AND between groups, OR inside one). «Скинути» clears everything; the primary button shows the live count, «Показати N вправ». Muscle filters use the primary group only (2026-11-30). No result: LIBRARY 04f when the filters cause it, 04l when the query does.

### Cross-cutting behaviour
- [A] Offline and save errors: the trainer's input stays on screen. A failed save shows an error toast at the top with «Спробувати ще раз» (toasts sit at the top); nothing is reported as saved before the server confirms it. Lists that fail to load show the inline error with «Спробувати ще раз».
- [C] Unsaved changes: leaving any editor with changes asks «Не зберігати зміни?» (03c-b). [A] The same applies to «Нова вправа» and the workout builder.
- [A] Long names wrap to two lines, then end with an ellipsis. Search matches full names.
- [C] Every string is in the `Language` collection in uk and en. uk is checked first because it is longer.
- [A] Accessibility: every control has a 48 target; chips, switches and checkboxes expose their state to VoiceOver («вибрано», «увімкнено»); drag handles have «Перемістити» actions as an alternative to dragging; Dynamic Type wraps text instead of cutting it.
- [A] Keyboard: forms scroll the focused field above the keyboard; the return key moves to the next field; tapping outside closes the keyboard.

### What iOS and the backend still need
- Everything above is design and rules; no code exists.
- Backend: own workouts, exercises and questionnaires with relationship and owner checks; snapshots for assigned workouts; the default-questionnaire rule (ai-assistant-spec §12.17); error report storage and the Telegram delivery job.
- Blocking: the technical stack is still undecided (CLAUDE.md §3), and so is media hosting for exercise photos (PRD D1).

## Library — search and audit fixes (2026-11-30, owner)
Brief «Library Audit Fixes & Exercise Search Logic». Design and documentation only; nothing is implemented or tested. The search rules live in exercise-library-spec §6.2; this section maps them to Figma.

### Exercise search states (📚 Library, «Exercise library · filters»)
| State | Frame |
| --- | --- |
| 1 Default, empty search | LIBRARY 04a `1365:1692` |
| 2 Focused search with keyboard | 04g `1425:11667` |
| 3 Partial query, instant results («рум») | 04h `1425:11933` |
| 4 Colloquial alias («бабочка») | 04i `1425:12818` |
| 5 Several variations («махи руками») | 04j `1425:13451` |
| 6 Search with filters («жим» + Груди + Гантелі) | 04k `1425:14238` |
| 7 No results: query (04l `1425:14624`) and filters (04f `1365:7564`) | both |
| 8 Query cleared, filters kept | 04e `1365:6779` |
| 9 Search in favourites | 04m `1425:14742` |
| 10 Search in own exercises | 04n `1425:14983` |

- Every result is a real catalogue exercise with its official name and image (16 images were added to Figma from `trenumi-exercise-library/images`, converted to JPEG for display).
- [C] LIBRARY 04b «Руки» now lists primary biceps, triceps and forearm exercises only.
- [C] 04f keeps «жим ногами» + «Груди», but now names the cause: «Немає вправ із цими фільтрами», «Без фільтрів знайдеться 5 вправ», «Скинути фільтри».

### Own exercises
- [C] Create (LIBRARY 05, 05a), search (04n) and the rules for edit, delete, favourites, adding to a workout and replacing are in exercise-library-spec §6.2 and «Library — final audit».
- [C] The detail, menu, edit, save, delete and error states are drawn since 2026-11-30 (see «Library — closure»).

### Design system fixes
- [C] `space/96` added for the scroll padding above the tab bar; LIBRARY 01, 02, 02a, 02c, 03 and 03e are bound to it. A token decision taken on the owner's brief; `tokens.json` is not re-exported until the design settles.
- [C] `bg/control-off` added for the track of an inactive `Switch` (same values as `border/interactive`, named for a fill). The audit had flagged a border token used as a fill.
- [C] `Exercise Detail` masters: the star defaults to Off; the summary is the short description; the expanded block hides the repeated «Виконання».

### Questionnaires
- [C] 03e searched «Сон», which read like a category. The query is now «анкета для бігунів»; the tabs stay Тренування · Харчування in every state.

### Nutrition
- [C] Nutrition is not part of the current MVP (owner, 2026-11-30). The short-lived «Харчування» card on LIBRARY 01 was removed and the PRD keeps its original scope. Earlier nutrition research stays for a later release. The «Харчування» questionnaire category and its screens are unchanged.

## Library — closure (2026-11-30, owner)
Brief «Final Library Closure & Documentation Sync». Status words: **designed** (in Figma), **documented** (here or in a spec), **implemented** and **tested** (neither exists: there is no application code).

### Custom exercise lifecycle — designed, documented
Rules: exercise-library-spec §6.3. Frames on 📚 Library, «Training library»:

| State | Frame |
| --- | --- |
| Create (top, end of form) | LIBRARY 05 `1420:5038`, 05a `1420:5768` |
| Own exercise detail | 05b `1435:7430` |
| ⋯ menu: «Редагувати», «Видалити» | 05c `1435:7498` |
| Edit, same form with values | 05d `1435:7591` |
| Saved | 05e `1435:7889` |
| Save failed | 05f `1435:7903` |
| Unsaved changes | 05g `1435:7931` |
| Delete confirmation | 05h `1435:7964` |
| Delete when used in workouts | 05i `1435:7988` |
| Deleted | 05j `1435:8012` |
| Create from Create Workout | CREATE D/09 `314:5520` |

- [C] One form: the `Custom Exercise Form` component (UI Kit `1433:3959`) in 05, 05a, 05d and D/09. Entry points differ only in navigation and what happens after saving.
- [C] Deleting never changes assigned or completed workouts or the history.

### Client App: number, date and scale questions — designed, documented
Frames on 📲 Client App, «C06 · Questionnaire», second row: Q/09 `1437:1380`, Q/09a `1437:1528`, Q/10 `1437:1672`, Q/10a `1437:1744`, Q/11 `1437:2163`, Q/11a `1437:2285`. The approved Q/00–Q/08 flow is unchanged.
- [C] Every answer type of the builder now has a client interaction: one and several options and yes or no (Q/01–Q/06), short text (Q/07), long text (the multi-line field of Q/03), number, date and scale (Q/09–Q/11a).
- [C] Required questions have no «Пропустити»; «Далі» stays off until there is a valid answer. Optional questions keep «Пропустити».
- [C] **Number:** the numeric keypad opens with the screen; «Далі» rides above the keyboard. Only a number is accepted; anything else (a pasted word) shows «Введи число, наприклад 3» under the field and keeps the value.
- [C] **Date:** a field with a calendar icon opens the Apple compact calendar under it, as in CREATE C/07. Picking a date fills the field.
- [C] **Rating scale:** the range and end labels come from the trainer's question (the question editor rules in «Library — questionnaire builder»); nothing is hard-coded. Values are chips in one row, equal width, 8 apart; one tap picks a value; the end labels sit under the first and last value. [A] A range of more than seven values wraps to a second row.
- [C] Back keeps every answer; autosave and progress work as in Q/00–Q/08.

### Search — approved
- [C] The search rules in exercise-library-spec §6.2 are approved, Ukrainian word forms included, in their conservative form. The ten search states stay as drawn; no inconsistency was found.

### Tokens — synced
- [C] `space/96` and `bg/control-off` are in `tokens.json` / `tokens.dark.json` and the generated CSS, under the JSON's existing groups (`space`, `bg`). `bg/control-off` has the same values as `border/interactive` in both modes.
- [C] `Chip` `Surface=Sheet` stays the variant for chips on raised sheets. Spacing superseded: 8 between chips, 0 between rows.
- Known: the JSON still uses the colour names from before the 2026-11-24 regroup (tokens.md §7.6); that full re-export is a separate task.

### Still open
- [O] iOS and backend: everything above, plus the search index, own exercises with ownership checks, soft delete with snapshots, error-report storage and the Telegram delivery job (exercise-library-spec §10).
- [O] The technical stack and image storage are not chosen (CLAUDE.md §3, PRD D1).

## Library — final refinements (2026-11-30, owner)
Brief «Library Final UX/UI Refinements»; it supersedes earlier Library decisions where they conflict. Designed and documented; nothing implemented or tested.

### Exercise description
- [C] `Exercise Detail` has one layout: illustration 350 × 300 (7:6), name, tags, one description. The «Детальна техніка» accordion, the `Technique=Expanded` variant and LIBRARY 04a-1 were removed.
- [C] «Дивитися відео» is a fixed button at the bottom, size LG (56), in a footer pinned above the home indicator: padding 12/20/32/20, fill `bg/background`, the page scrolls above it (2026-12-01, owner). From workout creation the footer holds the primary «Додати до тренування» first and «Дивитися відео» under it (CREATE D/08). Each button shows only when it applies; without both, the footer is empty and invisible.
- [C] The description is one paragraph of about 40–60 words: starting position, execution, breathing where relevant, key cues and mistakes to avoid. It hugs its text: no fixed height, line limit or ellipsis. Example in Figma: «Жим штанги лежачи» on LIBRARY 04a `886:15853`.
- [C] The catalogue text is prepared separately on GitHub; the structured technique fields stay in the JSON for future use and are not shown separately.

### Select fields in the exercise form
- [C] The approved select is the existing `Text Field` with a trailing `chevron-down`, as in A1 1.12 «Супровід» and «Формат». No new dropdown component.
- [C] In the `Custom Exercise Form` (UI Kit `1433:3959`, used by LIBRARY 05, 05a, 05d and CREATE D/09) the four chip groups became select fields:
  - «Основна група м’язів», required, single choice: a sheet of `Choice Tile` `Selection=Single`, no indicator, that closes on a tap (LIBRARY 05k `1445:11400`). Placeholder «Обрати групу м’язів».
  - «Додаткові групи м’язів», optional, multiple: a sheet of `Choice Tile` `Selection=Multiple` with «Застосувати» · «Скасувати» (05l `1445:11949`). Placeholder «Обрати групи м’язів». The main group is not listed there; choosing as main a group already in the extra ones removes it from them.
  - «Тип вправи», single, same pattern as the main group; «Обладнання», multiple, same pattern as the extra groups. [A] Placeholders «Обрати тип вправи», «Обрати обладнання». Taxonomies unchanged.
  - Chosen values show in the field, comma-separated; a long list wraps to a new line and never runs under the chevron.
- [C] The exercise library filters keep their chips.
- [C] «Тип відповіді» and «Коли показувати пояснення» in the question editor use the same select field (`chevron-down`).

### Questionnaire cards
- [C] The question count always comes first: «7 питань · За замовчуванням», «7 питань · Моя анкета». Ukrainian plurals: 1 питання, 2 питання, 5 питань, 21 питання (locale plural rules, never `count == 1`).

### Question editor
- [C] Main information: «Текст питання» and «Тип відповіді». Then options for the choice types. Then one group, «Налаштування відповіді»: «Обов’язкове питання», and for «Так або ні» also «Дозволити «Не хочу відповідати»» and «Дозволити пояснення». Since 2026-12-01 each is a card with a checkbox, not a switch row (see «Owner corrections 2026-12-01»).
- [C] The dependent settings sit inside the «Дозволити пояснення» card and only when it is on (03c-c on, 03c-d off).
- [C] The `Textarea` master no longer keeps an empty helper row: its «Meta» row shows only with helper text or in the Error state. This removed 9 px under every multi-line field.

### Chips
- [C] Final values for wrapped chip groups: component 48 high with a 40 pill, width hugs, 8 between chips (`space/8`), 0 between rows (`space/0`), parent fills the width and hugs the height, horizontal Auto Layout with wrap. Applied to the Filter Sheet and the Client App rating scale; the quick-filter row is unchanged.

### Filter sheet
- [C] `Filter Sheet` is now a set with `Scroll=Top` and `Scroll=Bottom`. Both are the same sheet; the body scrolls, the actions stay fixed above the home indicator. LIBRARY 04d `1365:5067` shows the top, 04d-1 `1446:27676` the end with every equipment chip.

### Empty exercise search
- [C] No match and no filters (04l `1425:14624`): «Вправ не знайдено» · «Не знайшов потрібну вправу? Додай власну до бібліотеки.» · primary «Додати вправу». It opens New Exercise with the query prefilled as an editable name; saving adds the exercise to the trainer's own. From Create Workout it returns to the draft afterwards. The × in the field still clears the query.
- [C] When filters cause the empty result (04f), the action stays «Скинути фільтри» and keeps the query. «Додати вправу» is never the main action there.

### Custom exercise description
- [C] The `Custom Exercise Form` has one «Опис» field (required, see «Owner corrections 2026-12-01») instead of «Короткий опис техніки» and «Детальна техніка» (2026-12-01, owner). Placeholder «Як виконувати вправу». The own exercise detail shows it as the description. LIBRARY 05, 05a, 05d and CREATE D/09 use it.

## Owner corrections (2026-12-01)
Owner review of the Library refinements. Designed and documented; nothing implemented or tested.

### Selection sheets
- [C] Selection rows use the onboarding `Choice Tile` (56 high, 12 apart), never `List Item` with a `Radio`. The `Choice Tile` rule applies: single choice has no indicator and a tap answers; multiple choice has the shared `Checkbox` on the right and a confirm button.
- [C] LIBRARY 05k «Основна група м’язів»: `Selection=Single`, the chosen group is the selected tile; a tap selects and closes the sheet.
- [C] LIBRARY 05l «Додаткові групи м’язів»: `Selection=Multiple`, then «Застосувати» · «Скасувати». The main group is not in the list at all, instead of a disabled row.
- [A] «Тип вправи» and «Обладнання» follow the same two patterns; not drawn.

### Required fields in the exercise form
- [C] Required: «Назва вправи», «Основна група м’язів», «Опис», «Фото або ілюстрація». Optional: «Додаткові групи м’язів», «Тип вправи», «Обладнання», «Посилання на відео».
- [C] `Custom Exercise Form` is now a set: `Photo=Empty` shows «Додати фото»; `Photo=Added` shows the photo at the catalogue ratio (7:6, 350 × 300, never cropped or stretched) and «Змінити фото». A required photo can be replaced, never removed. LIBRARY 05a, 05d, 05f and 05g show `Photo=Added`; 05, 05k, 05l and CREATE D/09 show `Photo=Empty`.
- [A] Validation stays the Library pattern: on «Зберегти вправу» an empty required field shows its error under it and the form scrolls to the first one. For the photo the error sits under «Додати фото».
- [C] Own exercises always have a photo, so the placeholder plate on the detail and in lists is gone (05b, 05c, 05e, 05h, 05i, 04n). The photo in those frames is a catalogue image (`TR-EX-0135`) standing in for the trainer's own photo.

### Native menus and alerts
- [C] The ⋯ menu is the native iOS menu (`UIMenu`, Apple «Menu» component), with «Видалити» in system red (05c). The confirmations are native alerts (`UIAlertController`): 05g, 05h, 05i and 03c-b. Native alerts are a normal part of an app, not only of the system: Photos, Notes and Mail use them to confirm deleting or discarding. Our own bottom sheets stay for our own content (forms, lists, choices).
- [C] In a destructive alert «Скасувати» or «Залишитися» is the bold cancel action and «Видалити» or «Не зберігати» is the destructive action in system red (Apple `Colors/Red`). The screen dims once, under the alert.
- [A] In code the non-destructive alert button takes the app's accent colour; the Figma kit shows the system blue.

### Question editor settings
- [C] Every answer setting is a `List Item` card (`bg/surface`, radius 20, 12 apart) with the title on the left and the shared `Checkbox` on the right, the same card as «Анкета за замовчуванням» in the builder. The `Switch` master is for changes that apply at once; these settings apply on «Зберегти», so they take a checkbox.
- [C] «Дозволити пояснення» checked: its card grows to hold «Коли показувати пояснення» (select field) and «Пояснення обов’язкове» (checkbox row). Unchecked: one card, nothing under it (03c-c `1417:1455` scrolled to the end, 03c-d `1446:8110`).

### Open
- [O] The Library 03 «Харчування» card has no question count, because the nutrition questions are not final.

## Create workout — four routes (2026-11-19, owner)
- [C] The «Нове тренування» sheet, in order: Описати словами · З шаблону Trenumi · З мого тренування · Порожнє тренування. «З мого тренування» is hidden while the trainer has no saved workouts (D/01a).
- [C] Two picker screens, no mixed list and no source tabs. D/02 «Шаблони Trenumi» shows only the six templates with the women/men filter. D/02b «Мої тренування» shows only the trainer's saved workouts, with search by name.
- [C] All four routes use one builder. Starting from a template or from one's own workout makes an editable copy; «Зберегти» creates a new workout and leaves the original in the Library.
- [C] Exercise actions:
  - «Змінити параметри»: the params sheet; «Зберегти» goes back to the builder with the new values in the row, «Скасувати» keeps the old ones.
  - «Дублювати»: the copy appears right under the original, with the same parameters.
  - «Замінити вправу»: the library in replace mode (one tap). The new exercise takes the same position and keeps the parameters.
  - «Видалити»: the list closes up. When the last exercise is removed, the list is empty with «Додати вправу».
- [C] Exercise detail media is 7:6 (350 × 300). The favourite starts as the outline star and becomes filled once the exercise is in favourites (two states of `Favourite Toggle`).

## My workouts — estimated duration (owner brief, 2026-11-24)

- **[C]** Every row in a «Мої тренування» list reads «N вправ · ≈M хв»: the count and the estimate in the one existing subtitle line of `List Item`, joined by «·». No new line, no badge, same type, colour and row height.
- **[C]** Applies to every screen that lists the trainer's own workouts: LIBRARY / 02, C / 02b, and the saved states after each route (C / 06 template, C / 06a AI, C / 06c own copy, C / 06d empty). «Шаблони Trenumi» rows are not part of this change.
- **[C]** The estimate is calculated, never typed. When the data is not enough, the row shows the count only («7 вправ»). Nothing is guessed.
- **[C]** It is recalculated whenever exercises or their parameters change, whichever way the change was made (builder, AI command, params sheet).

### How the estimate is calculated — [A], to confirm

For each exercise:

- **Work per set:** repetitions × 4 s. A rep range uses its midpoint (8–12 → 10). A time-based set uses its set time.
- **Setup per set:** 15 s.
- **Rest:** the exercise's rest after every set. The very last set of the workout has no rest.

Between exercises, add a 60 s transition. Sum everything, round **up** to the next 5 minutes, and show it as «≈M хв». Rounding up is deliberate: the number is used to plan a time slot, and running over is worse than finishing early.

No estimate (count only) when any exercise lacks sets, or lacks both repetitions and a set time, for example a distance-only exercise. Warm-up and cool-down count only if they are exercises in the workout.

| Workout in the file | Data from | Estimate |
| --- | --- | --- |
| Ноги та сідниці (6, AI) | C / 04b | 45.9 min → ≈50 хв |
| Верх тіла (5, from the template) | C / 04 | 35.6 min → ≈40 хв |
| Базова сила (5), and its copy | C / 04c | 43.9 min → ≈45 хв |
| Груди (2) | C / 04d | 15.3 min → ≈20 хв |
| Ноги та сідниці (5), Мобільність (7) | no parameters in the file | count only |

**[O]** Open questions:
- Rep tempo, setup time and transition are assumptions, not research. Confirm them, or let the trainer set a tempo.
- Unilateral exercises: the model has no «per side» flag, so «Відведення ноги в кросовері» is counted once, not twice.
- Distance exercises have no estimate until the model has a pace or a set time.
- `docs/ai-assistant-spec.md`: the AI draft's «приблизно N хв» should come from this same calculation, so the chat and the library never disagree.

## Create workout by voice (C1) — reworked 2026-11-24 (owner brief)

Full rules in `docs/ai-assistant-spec.md` §10. In short:

- **[C]** One general workout saved to «Мої тренування». No client, no assignment, no dates, no multi-week program.
- **[C]** W/01 explains that changes are made by asking. Three quick-prompt chips fill the composer and never send.
- **[C]** Voice is inline: the transcript streams into the composer, the history stays visible, and nothing is sent automatically. The full-screen recorder W/01a is deleted.
- **[C]** Consolidated fixes, the same day:
  - The quick prompts are «Ноги · 50 хв», «Без обладнання» and «Силове · 45 хв». Own-template starts are by request.
  - One shared composer: one line when empty; multi-line text sits above its own control row.
  - The recording row is × · wave · Stop — no red dot, no timer, no «Слухаю…».
  - A transcript with mistakes is editable text, not an error. Only no speech, a denied mic and a service or connection failure show a small note.
- **[C]** Clarifying questions are back, one at a time and never a form. *Superseded:* the 2026-11-19 line «No clarifying questions… the W/02 clarifying step is superseded» is withdrawn, and W/02 is reworked as the focus question.
- **[C]** One compact draft card shows every exercise with a pencil. There are no handles, no ⋮ menu and no photos.
- **[C]** Voice, text and the pencil change the same draft. Rows carry no status badges, and «Скасувати зміну» sits in the card header after a change. One command is one undo.
- **[C]** Third pass, the same day:
  - Quick prompts show capabilities: «На 45 хвилин», «Без обладнання», «За моїм шаблоном», «На все тіло». They sit in one row that scrolls sideways, with the third chip cut at the edge.
  - Replies after a change stay short.
- **[C]** Final UI fixes, the same day:
  - Trainer messages are graphite bubbles; lime is never used for chat.
  - The card header has Undo / Redo states: None · Undo · Redo · Undo + Redo.
  - Mic denied is a small note above the composer instead of a banner.
  - The no-speech and recognition-failure notes are shorter.
- **[C]** Two separate actions: «Зберегти тренування» and «Редагувати вручну». «Редагувати тренування» and «Переглянути та зберегти» are withdrawn.
- **[O]** Working weight: the brief asks for it, but the model keeps it per client (spec AI-10).
- **[O]** Flow 05: whether it also moves to inline voice (spec AI-9).

### Card titles are 14 — **[C]** 2026-11-19

Every card or row that pairs a title with a subtitle — `List Item`, `Exercise Row`, `Card`, `Quick Action`, `Client Card`, `Repeat Card`, `AI Exercise Row`, and hand-built cards of the same shape — sets its title in `Label/SM` (14/20, SemiBold). The subtitle stays `Body/SM` or `Caption/XS`; the weight carries the hierarchy, not the size. Selection controls (`Choice Tile`, `Questionnaire Picker`) keep their own `Body/MD` → `Label/MD` pairing until decided otherwise.

## Add a client with AI — reworked 2026-11-19

> **Reworked again on 2026-11-24.** One assistant now has three actions: add a client, quick booking and create a workout. It detects the intent, asks only for required fields taken from the manual flows, and keeps drafts in the chat (`AI Client Draft`). Full rules and conflicts: `docs/ai-assistant-spec.md` §11. Section «E · Clients with AI» in `03 · Create`.
>
> **2026-11-25 consistency pass.** The assistant asks for format, days and time where the manual path requires them, and the draft appears only after all of them. An existing client's known format is reused. The three success screens share `Success State`. «Редагувати вручну» (sheet) and «Продовжити вручну» (manual steps, prefilled) are now separate actions. The mic opens dictation or the iOS alert directly, with no Trenumi sheet first. The section is split into sub-sections E0–E4, and old Flow 23 is deleted. Spec §11.
>
> **2026-11-25 lane letters.** The sections of `03 · Create` follow the Create sheet: A AI-асистент (A0 to A5) · B Add client (was A) · C Quick book client (was B) · D Create workout (was C, sub-sections D0 to D6). Frame codes moved with them: `CREATE / A / 01` is now `CREATE / B / 01`, C/02b is now D/02b. Older notes in this file before this date use the old letters; ai-assistant-spec §12.14 has the full map.

> **2026-11-25 unified assistant.** All AI flows now live in one section, «A · AI assistant» (`03 · Create`): A0 Entry, A1 Add Client, A2 Quick Booking, A3 Create Workout (the former C1), A4 Freeform & several tasks, and A5 Загальні стани. The Create sheet card is «AI-асистент», and the «Нове тренування» sheet is manual only. Rules and the old → new frame map: ai-assistant-spec §12.

Full rules in `docs/ai-assistant-spec.md`. In short:

- **[C]** The name alone is enough.
- **[C]** The assistant asks only what blocks creation, for example a possible duplicate, and never the session time.
- **[C]** 5.6 shows client data only.
- **[C]** «Додати клієнта» creates the profile and nothing else: no schedule, no program, no invitation.
- **[C]** Voice and text edits change one field and mark it «Змінено».
- **[C]** Errors keep the text and the draft.
- **[C]** Mic: an explanation, then the real iOS prompt, a denied state with text input kept, never asked again once granted.
