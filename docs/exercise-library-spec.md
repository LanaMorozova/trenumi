# Exercise library — data and behaviour specification

**Status:** draft; owner decisions of 2026-11-19 applied — equipment groups, storage, images, localisation, video CTA and unavailable videos, error reports, MVP content rules, TR-EX-0171 video. Labels follow the PRD: **[C]** confirmed, **[A]** assumption, **[O]** open.
**Scope:** the Trenumi exercise library: 341 catalogue exercises, their illustrations and videos, and how the trainer app uses them.
**Stack:** none. This document is independent of any technology (CLAUDE.md §3). Nothing here may be implemented before the stack is approved.

The technique, classification, muscle highlighting and videos will be reviewed again with real trainers during MVP testing. The data is built to change without breaking anything.

---

## 1. Sources

| Source | Role |
| --- | --- |
| `trenumi_exercises_catalog_v3_with_video_links.json` | **[C] The single source of truth** for exercises, texts, taxonomy and videos. Older versions (v1, v2) are not used. |
| `Trenumi_Exercise_Images_for_Claude.zip` → `images/batch_XX/trenumi_ex_NNNN.webp` | The illustration for each exercise, 1050 × 900 px |
| `manifest.csv`, `quality_control.json` (same archive) | Image QC status and notes. Internal only. |

**[C] Storage.** On 2026-11-27 the owner chose to keep the whole package (`trenumi-exercise-library/`: catalogue, 341 images, links, QA) in this public repository, on branch `chore/exercise-library-package`. This replaces the 2026-11-19 decision to keep it local only. The illustration licence question (PRD D1) is still open. Server storage will be decided after the technology stack.

### Validation of the 2026-11-19 package

| Check | Result |
| --- | --- |
| Exercises in v3 | 341 |
| Duplicate IDs | 0 (all match `TR-EX-NNNN`) |
| Image files | 341. Each exercise has exactly one, and there are no orphans. |
| Image size | All 1050 × 900 (7:6) |
| Empty names, descriptions or technique | 0 |
| `video_url` filled | **341 / 341** after patch `2026-11-19-TR-EX-0171-v1` (see §5.1). Before it, TR-EX-0171 had none. |
| Same video on several exercises | 0 |
| Search-result links instead of a specific video | 0 |
| Watch page not open | **TR-EX-0187**: YouTube asked the automated check to sign in («Sign in to confirm you're not a bot»). This does not mean the video is unavailable to people. The URL stays (§5.2). |
| Video language | All `en`. No Ukrainian video has been picked yet. |
| Playback fully verified | 0 / 341. Explanation verified by transcript: 35. |
| Image QC | 167 `approved`, 174 `specialist_review_required` |
| Text status | All 341: «Редакційна чернетка — потребує перевірки сертифікованим тренером» |

When the samples were placed in Figma, Figma could not decode the WebP files, and JPEG copies were used there. The app's image pipeline must confirm that it decodes these WebP files before relying on them. **[A]**

### MVP content decision — **[C] 2026-11-19**

- All **341** exercises and all **341** illustrations are used in the MVP. No exercise is hidden because of its QC status: 167 `approved`, 174 `specialist_review_required`.
- Users never see a «not reviewed» message or any internal status.
- Every internal status is kept exactly as delivered. Nothing is marked as professionally approved without a real review.
- Technique, anatomy, equipment, classification and muscle highlighting are reviewed with trainers **during MVP testing** (§10 collects the findings). Illustrations are not regenerated or recoloured before that.

### Catalogue changes log

| Date | Patch | Change |
| --- | --- | --- |
| 2026-11-19 | `2026-11-19-TR-EX-0171-v1` | TR-EX-0171 gets its first `video_url` (11 video fields; everything else unchanged). Counters recomputed from the records: `video_count_with_source`, `video_count_direct_youtube_verified` and `video_count_short_professional_provider_selected` went from 340 to 341. Logged in the catalogue as `applied_patches`. |

---

## 2. Exercise record

The **`id`** (`TR-EX-0001` … `TR-EX-0341`) is the permanent key. It never changes, is never reused and is never derived from the name. Everything that refers to an exercise, such as workouts, templates, favourites and progress, stores this ID. **[C]**

### 2.1 Fields shown to the trainer

| Field | Where it is shown |
| --- | --- |
| `name_uk` | List row, detail title, builder row |
| `name_en` | Shown when the app language is English; searchable in both languages |
| `primary_muscle`, `equipment` | Row subtitle «Груди · Штанга»; detail chips |
| `exercise_type` | Detail chip («Силова», «Функціональна», «Мобільність», «Кардіо») |
| `secondary_muscles` | Not shown on the detail since 2026-11-30; used for search only **[A]** |
| `card_description` | List preview, if a short line is needed **[A]** |
| one comprehensive description, about 40–60 words | Detail, the only description (2026-11-30). The catalogue text is prepared separately on GitHub **[O]** field name |
| `technique_setup`, `technique_execution`, `technique_key_cue`, `technique_common_mistakes`, `technique_safety` | Kept in the catalogue for future use; not shown separately since 2026-11-30 |
| `image_filename` | Thumbnail and detail media |
| `video_url` | «Дивитися відео» button only. **[C]** Author and length are not shown for now. |
| `measurement_type` | Default parameters when the exercise is added to a workout (reps, time, distance) |
| `ui_category_primary`, `ui_categories`, `ui_filter_tags`, `tags` | Filters and search; not shown as text |

No working weights, sets, reps, rest or trainer notes belong to the catalogue. Those live on the workout and the session (Figma: `Exercise Detail` `886:2802`). **[C]**

**[C] Names come from the catalogue only** (owner, 2026-11-27). The final names were agreed by the owner and integrated into `name_uk` on GitHub (`main`, commit `b7c6b08`): 43 exercises were renamed so a name describes the movement in plain words, and a professional term is added in brackets only where it helps both the trainer and a beginner, for example «Підйом таза у тренажері (хіп-траст)», «Зведення рук у тренажері (пек-дек)». Designs, templates and AI drafts use exactly `name_uk`; nothing is renamed outside the catalogue. The `equipment` values did not change.

In Figma a row title may glue its last two words with a non-breaking space (and a non-breaking hyphen inside them) so a narrow row never leaves one word alone on a line. The catalogue keeps plain spaces and hyphens. **[A]**

### 2.2 Fields for internal audit only

These fields are kept untouched and are **never shown to trainers or clients**. **[C]**

`image_qc_status`, `image_status`, `content_status`, `technique_long_status`, `technical_difficulty`, `priority`, `source_directory`, `image_model`, `image_angle`, `image_generated_on`, every `video_*` verification field (`video_status`, `video_review_note`, `video_*_verified`, `video_provider_*`, `video_watch_page_*`, `video_review_history`, `video_previous_record`, `video_researched_on`, `video_caption_availability`, …), and every `candidate_video_*` / `candidate_review_reason` field.

**Content-audit queue.** An exercise goes into the internal audit list when any of these is true:
- `image_qc_status = specialist_review_required` (174 today)
- `content_status` or `technique_long_status` is a draft (all 341 today)
- `video_url` is empty (none today), `video_watch_page_status` ≠ `OK` (TR-EX-0187), or `video_match_verified = false` on a temporary MVP video (TR-EX-0171)
- `video_playback_verified = false` (all 341 today)
- `video_explanation_verified = false` (306 today)

The queue is a view over these fields, never a change to them. A record is not marked as approved by a trainer until a trainer has actually reviewed it. **[C]**

---

## 3. Localisation

- **[C]** UI strings and catalogue content are separate systems (CLAUDE.md §4.4). Exercise text is content, stored per locale and never machine-translated at runtime.
- **[C] The MVP is Ukrainian.** `name_en` is kept for future localisation and for search today. English descriptions will be added later.
- **[C] Locale-ready structure.** Every translatable field is held per locale (for example `name: {uk, en}`, `technique_setup: {uk, en}`, or a translation table keyed by `exercise_id + locale + field`). The importer maps v3's flat fields (`name_uk`, `name_en`, Ukrainian-only technique fields) into that shape. A new language or the English descriptions are then *data*, with no change to the catalogue structure or to screen code.
- **[C]** Fallback order for any field: the requested locale → `uk` → never an empty string or a raw key.

---

## 4. Images

- **[C]** The link is by ID: `id` → `image_filename` (`trenumi_ex_NNNN.webp`). Never by name or by position in a list.
- **[C]** Source ratio 7:6 (1050 × 900). The detail media block shows it at 7:6 (350 × 300 in Figma) without cropping. Muscles and equipment stay in frame.
- **[C]** Source format stays **WebP 1050 × 900 (7:6)**. JPEG copies are used only inside Figma when needed (Figma could not decode these WebP files).
- **[C]** List thumbnails are **56 × 56** squares inside exercise cards, with **12 padding on all sides** and **12 between the thumbnail and the text** (owner, 2026-11-19). The crop keeps the important parts of the exercise: the whole working body part and the equipment. A plain centre crop is the default.
- **[C] `focal_point` (future model, optional).** `{x, y}`, each 0–1, measured on the 1050 × 900 source. When it is present, square and other crops are centred on it instead of the image centre; when it is absent, the centre is used. It is filled only where a crop visibly loses the subject, after review. It is not filled for all 341 now and is not in v3. The Figma crops stay as they are unless a visible problem shows up.
- **[A]** Delivery: generate two or three sizes per image (thumbnail, detail at @2x/@3x), cache them on the device, and load lazily in long lists. Exact sizes depend on the stack. **[O]**
- **[C]** A missing image shows the neutral fallback from `Exercise Thumbnail`, never a wrong picture.
- **[C]** Replacing an image keeps the ID. The new file gets a new version (for example a content hash in the URL) so that caches refresh.

---

## 5. Video

- **[C]** All 341 exercises use the direct YouTube URLs in the current v3 (after the TR-EX-0171 patch). A full video check runs separately and does not block the MVP.
- **[C]** «Дивитися відео» is shown **only** when `video_url` holds a specific video URL, and then it is always enabled. If the URL is empty, there is no button, disabled or otherwise. Today every exercise has one.
- **[C]** Only the CTA is shown. Author, duration and every verification status stay internal (§2.2).
- **[C]** The video opens in YouTube: the YouTube app if it is installed, otherwise the browser.
- **[C]** Videos are never replaced with arbitrary links or YouTube search links, and verification flags are never raised without an actual check. `candidate_video_*` stays a candidate until someone approves it.
- **[C]** Locale: use the Ukrainian video when `video_localizations.uk` exists; otherwise fall back to `en` (`video_uk_fallback_locale`). Today every exercise falls back to English.

### 5.1 TR-EX-0171 — temporary MVP video

| Field | Value |
| --- | --- |
| `video_url` | https://www.youtube.com/watch?v=jZYA0-uwbwI |
| Author | Live Lean TV Daily Exercises (internal, not shown) |
| Duration | 49 s from earlier metadata (internal, not shown) |
| `video_status` | «Тимчасово додано для бета-тесту; потрібно оцінити технічну підказку про поворот кисті з тренерами» |
| Verified | `video_match_verified = false`, `video_playback_verified = false`, `video_explanation_verified = false` |

The video adds a wrist-rotation cue that the base description does not have. The technique text is **not** changed because of it. Trainers decide during testing whether the video matches the base variation. The exercise stays in the content-audit queue.

### 5.2 Unavailable video — **[C]**

- `LOGIN_REQUIRED` from the automated check (TR-EX-0187, E3 Rehab, https://www.youtube.com/watch?v=X-JP6sJTZAI) means YouTube challenged a robot, not that people cannot watch it. The URL stays, and the button stays.
- If YouTube cannot open a video for the user (removed, private, region-blocked, sign-in required), the app shows a short, plain message such as «Не вдалося відкрити відео. Спробуй пізніше.» and keeps the trainer on the exercise. No crash, no empty screen, no automatic replacement. **[A]** — the exact copy goes through the UX copy review.
- A broken video is fixed by changing `video_url` (and the related fields) on the same exercise ID. Workouts, favourites and reports keep pointing at the exercise, so nothing else changes. The previous URL goes to `video_review_history`.
- Real playback on devices is tested once the app exists.

---

## 6. Search, filters, favourites

### Search
Superseded on 2026-11-30 by §6.2, the full search specification.

### Filters
- **[C]** Muscle groups use the **primary** group only, `ui_category_primary` (owner, 2026-11-30). Secondary muscles in `ui_categories` never put an exercise under a muscle filter, so «Руки» shows no presses or pulldowns.
- **[C]** Equipment groups: the approved eleven groups in §9. The data keeps the exact `equipment` value; groups are a mapping applied on top of it. An exercise belongs to **every** group whose equipment it needs, so combined equipment (for example dumbbells on a bench) shows under each one.
- **[A]** A muscle filter and an equipment filter combine with AND. Several values inside one filter combine with OR.

### Favourites
- **[C]** A favourite is a fact about the trainer's account: `(account, exercise_id)`. It is not a field on the exercise.
- **[C]** The star is filled **only** when that exercise is in the trainer's favourites (Figma: `Favourite Toggle` Off/On). «Обране» lists them.

### Picking for a workout
- **[C]** The same library in three modes: browse (detail opens; no «Додати до тренування»), multi-select when adding to a workout (D/07a), and single-select when replacing (D/07r). Selection is the shared circular indicator on the right.
- **[C]** Every mode uses the same card: `List Item` with a 56 × 56 `Exercise Thumbnail`, 12 padding, 12 spacing, name and «muscle · equipment». The only difference is the trailing control: a chevron in browse and replace, the selection circle in multi-select, nothing in the read-only template preview. Checked in Figma on 24 cards across D/07, D/07a, D/07r, LIBRARY/04 and LIBRARY/02b on 2026-11-19.

### Actions on an exercise — two separate menus
- **[C]** **Exercise Detail ⋯** (top right of the exercise screen) acts on the **catalogue exercise**. In the MVP it holds «Повідомити про помилку». It is the same in the standalone library and when the detail is opened from the builder.
- **[C]** **Builder row ⋮** (D/04a) acts on the **exercise inside this workout**: «Змінити параметри», «Дублювати», «Замінити вправу», «Видалити». These never appear in the detail ⋯ menu, and the report never appears on the row.
- **[C]** The two are different controls on different screens with different subjects, so they never conflict. If a report from inside the builder is needed later, it is added as one more item at the end of the row menu. That is an option, not a requirement. **[O]**
- **[C]** The favourite star keeps its own two states (Off / On) and is never in either menu.

### 6.1 Filters, favourites and search — detailed rules (brief of 2026-11-19)

Figures below were computed from catalogue v3 (341 exercises) on 2026-11-19. The catalogue was not changed.

**Quick filters (chip row).** `Усі · Груди · Спина · Ноги · Сідниці · Плечі · Руки · Прес · Обране`, plus «Мої» where the screen shows the trainer's own exercises (LIBRARY/04). **[C]** owner brief, 2026-11-27. The row scrolls horizontally, one chip is active at a time, and labels never truncate or wrap. The advanced-filter button is fixed at the right end of the row and does not scroll. An exercise belongs to a group when its `ui_category_primary` maps to that group (owner, 2026-11-30; before that, any `ui_categories` value counted). Membership is never derived from the name, and `primary_muscle` is never changed.

| Chip | `ui_category_primary` | Exercises |
| --- | --- | --- |
| Усі | no muscle restriction | 341 |
| Груди | Груди | 30 |
| Спина | Спина | 38 |
| Ноги | Квадрицепси, Задня поверхня стегна, Привідні, Литки | 74 |
| Сідниці | Сідниці | 28 |
| Плечі | Плечі | 30 |
| Руки | Біцепс, Трицепс, Передпліччя | 38 |
| Прес | Кор | 32 |

Counts recomputed on 2026-11-30 from the catalogue on `main` (`ffa6f48`).
| Обране | the trainer's stars, not catalogue data | per trainer |

**[C] Filter sheet** (the button at the end of the row). Three groups, multi-select inside each: «Групи м’язів» (12), «Тип вправи» (4: Силова, Функціональна, Мобільність, Кардіо) and «Обладнання» (the 11 equipment groups in §9). Values inside a group combine with OR, groups and the active chip combine with AND. «Показати N вправ» applies; «Скинути» clears the sheet. A swipe down closes it without applying. The filter button shows Active with the number of chosen values. Difficulty is not offered: every exercise has «Не визначено». Search placeholder: «Назва вправи». Chips are 48 high with a 40 pill, 8 apart, rows touching (2026-11-30). The sheet is `Filter Sheet` `Scroll=Top|Bottom`.

Figma: `Quick Filters` `1364:3682` (Scroll = Start / End), `Filter Button` `1359:3573`, `Filter Sheet` `1359:3818`. Six states on the 📚 Library page, sub-section «Exercise library · filters»: long list, «Руки» with the row scrolled, «Обране», sheet open, «Груди» + «Гантелі», empty search.

71 exercises have Кардіо (23), Мобільність (24) or Функціональні (24) as their primary category. They appear under «Усі» and through «Тип вправи» in the filter sheet, never under a quick chip. **[C]**

**Quick chips and the sheet share one muscle filter.** **[A]** A quick chip replaces the muscle selection with its categories. When the selection equals exactly one group, that chip shows active. When it is empty, «Усі» shows active. Any other selection leaves no quick chip active. «Усі» clears the muscle restriction only: equipment, search and «Обране» stay. «Скинути» in the sheet clears muscles and equipment.

**Filter sheet («Фільтри»).** It opens from an icon button next to search, and is built from the existing sheet anatomy: Sheet Header, two chip sections, and Sheet Actions with «Показати N вправ» and «Скинути». **[C]**

- **Muscles and types:** all 15 categories of `ui_category_order` without «Усі», multi-select.
- **Equipment:** the 11 groups of §9, multi-select.
- **Combining:** OR inside a section, AND between sections. Example: Груди + Гантелі = 7 exercises (TR-EX-0135, 0136, 0137, 0138, 0151, 0152, 0158).
- **Badge:** the filter button shows a count badge with the number of selected sheet values.
- **CTA count:** the CTA uses Ukrainian plural categories («1 вправу», «2 вправи», «7 вправ»). **[A]** With 0 matches the CTA is disabled.

**Ordering inside a group.** Catalogue order. The earlier rule for secondary-category members is withdrawn: with primary-only membership they no longer appear (2026-11-30).

**Favourites.** Superseded on 2026-11-27: «Обране» is a chip in the quick-filter row again (see above). The rules below still apply to what it shows. **[C]**

- It is a separate star toggle next to search.
- **Off:** the list follows the current filters.
- **On:** only exercises the trainer starred, combined with search, muscles and equipment.
- Nothing is ever added to favourites automatically.
- The card itself does not get a star in any mode.
- Empty state when nothing is starred. **[A]** The copy is to be approved.

**Search.** See §6.2.

**Empty result.** Two kinds since 2026-11-30, see §6.2 «Empty results». **[C]**

**Cards.** Unchanged:

- 56 × 56 image, `name_uk`, then «`primary_muscle` · `equipment`» with the exact equipment value, never the group name. **[C]**
- Checked against the catalogue: Жим штанги лежачи «Груди · Штанга», Жим гантелей на похилій лаві «Груди · Гантелі», Зведення рук у тренажері (пек-дек) «Груди · Пек-дек», Згинання рук зі штангою стоячи «Біцепс · Штанга», Присідання зі штангою на спині «Квадрицепси · Штанга» — all five correct.

**Modes.** One filter and search logic everywhere. **[C]**

- **Browse:** tap opens the detail.
- **Multi-select (D/07a):** tap toggles; changing filters never clears the selection.
- **Replace (D/07r):** tap starts the replace flow, with no chevron.
- **Template preview:** cards unchanged.
- Filtering never changes stored exercise or workout data.

**Classification questions for trainer testing** (not changed, only recorded):

| ID | Exercise | Question |
| --- | --- | --- |
| TR-EX-0328 | Метелик для привідних м'язів | `ui_categories` = Мобільність / Сідниці. An adductor stretch is not under «Привідні» |
| TR-EX-0323 | Розтягнення згиначів стегна у випаді | Under «Сідниці», although it stretches the hip flexors |
| TR-EX-0324, 0325, 0326 | Quad, hamstring and calf stretches | Only «Мобільність», while other stretches (0322, 0328, 0329) also sit under «Сідниці» — inconsistent |
| TR-EX-0134 | Жим штанги вузьким хватом | `primary_muscle` = Груди. It is usually taught as triceps-primary (it is also in «Трицепс») |
| — | «Привідні» | Only 3 exercises carry the category |

### 6.2 Exercise search — specification (owner brief «Library Audit Fixes & Exercise Search Logic», 2026-11-30)

**Status:** approved by the owner on 2026-11-30, designed in Figma and documented. **Not implemented and not tested**: there is no application code yet (CLAUDE.md §2). The examples below were checked with a throwaway script against the catalogue on `main` (`ffa6f48`, 341 exercises, 834 aliases); that script is not product code.

#### Source of truth — [C]
- The only source is `trenumi-exercise-library/catalog/trenumi_exercises_catalog_v3_with_video_links.json` on `main`, always the latest version.
- No separate synonym list in the app, no generated alternative names, no renamed exercises, no changed IDs, images or video links, no removed metadata. The number of aliases is not fixed; the index is built from whatever the catalogue holds.

#### Searchable fields — [C]
- `name_uk`, `name_en` and `search_aliases`, whatever the interface language. «RDL» in the Ukrainian interface finds the Romanian deadlifts and shows their Ukrainian names.
- Aliases are for matching only. A result always shows `name_uk` (or `name_en` in the English interface), never the alias that matched.
- Descriptions, technique text and other metadata are not searched.
- Russian trainer terms work only where the catalogue already holds them as aliases (for example «бабочка»). The interface stays Ukrainian or English.

#### Behaviour — [C]
- Instant and incremental: results update on every character, from the first one. No Enter, no search button, no loading state.
- One character matches the start of any word in a name or alias: «р» lists everything with a word starting with «р».
- Clearing the field (×) restores the list for the current filters; the filters stay.

#### Normalisation — [C]
Applied the same way to the query and to the index:
1. Unicode NFKC, then lower case.
2. Apostrophes ’ ' ʼ ` ´ ‘ are one character.
3. Hyphens, dashes, slashes, dots, commas, brackets and quotes become a space.
4. Spaces are trimmed and collapsed.
5. A joined form also matches the spaced one: «хіп-траст», «хіп траст» and «хіптраст» are equal. Comparison runs both on the spaced text and on the text with spaces removed.
- No transliteration between alphabets and no meaning-based substitution. Anything beyond these rules comes from the catalogue's aliases.
- **[C] Ukrainian word forms** (approved 2026-11-30), kept conservative:
  - only query words of five letters or more take part;
  - the stem is the word without its final inflection: one or two trailing letters from а, я, о, е, и, і, ї, у, ю, й, ь, ам, ям, ах, ях, ою, ею, ів, ей, ом, ем;
  - a query word matches an index word when both reduce to the same stem of at least four letters, or the index word starts with that stem;
  - no suffix stripping, no dictionary, no lemmatiser: «гантелі» finds «гантелей» and «нахил» finds «нахилі»; short words such as «жим» or «тяга» are never reduced;
  - a stem match ranks below a plain word-start match in the same tier.

#### Multi-word queries — [C]
- Every query word must match the start of some word in the same name or alias, in any order: «жим шт леж» → «Жим штанги лежачи», «Жим штанги у Сміті лежачи»; «тяга верх шир» → «Тяга верхнього блока до грудей широким хватом»; «болгарські сміт» → «Болгарські спліт-присідання у Сміті».
- A result that matches only one generic word of a multi-word query is not shown.

#### Ranking — [C]
1. Exact official name.
2. Exact alias.
3. The official name starts with the query.
4. Every query word starts a word of the official name.
5. An alias starts with the query, or every query word starts a word of an alias.
6. The query is inside one word of a name or alias, or its joined form starts at the start of a word (queries of three characters or more). A match across a word boundary («rdl» inside «forward lunge») does not count.
7. Typo match (below).

Within a tier: a match in the interface language first, then more query words matched, then `name_uk` in alphabetical order, then the ID. Results are de-duplicated by exercise ID: an exercise appears once, at its best tier. An exact alias never sits below unrelated partial matches, and no valid variation is hidden.

#### Typos — [C]
- Used only when tiers 1–6 find nothing.
- Query words of one to three characters get no tolerance. Four to six characters allow one edit; seven or more allow two.
- Typo matches rank last and never fill the list with unrelated exercises just to avoid the empty state.
- Checked: «румуска» → four Romanian deadlifts; «гіперекстензя» → the two hyperextensions and the back extension on the Roman chair; «болгарски» → the three Bulgarian split squats; «пек дек» → the pec deck by normalisation, not by typo.

#### Aliases that map to several exercises — [C]
- A colloquial term is never assumed to mean one exercise. All exercises carrying it are shown and the trainer picks one. There is no clarifying question in manual search.
- Checked against the catalogue: «бабочка» → Зведення рук у тренажері (пек-дек) first (exact alias), Розведення рук назад у тренажері (зворотний пек-дек) second; «молотки» → Молоткові згинання рук; «верхній блок» → the five lat pulldowns; «нижній блок» → the two seated cable rows and the one-arm row; «RDL» and «румунська» → the four Romanian deadlifts; «заступи на лавку» → the two step-ups; «махи руками» → seven shoulder raises; «болгарські» → three Bulgarian split squats.

#### Search and filters — [C]
- Search combines with every approved filter: muscle group, type, equipment, «Обране» and «Мої». AND between filter groups, OR inside a multi-select group.
- «жим» + Груди + Гантелі → five dumbbell chest presses (TR-EX-0135, 0137, 0136, 0138, 0158).
- Typing never resets filters; changing filters never clears the query; clearing the query keeps the filters. Nothing resets both at once.

#### Empty results — [C]
- **No match for the query** (no filters, or the query finds nothing anywhere): «Вправ не знайдено» · «Не знайшов потрібну вправу? Додай власну до бібліотеки.» · primary «Додати вправу» (2026-11-30). It opens New Exercise with the query prefilled as an editable name; from Create Workout the draft is kept and the trainer returns to it after saving. The × in the field clears the query. LIBRARY 04l.
- **Matches exist, but the filters exclude them all:** «Немає вправ із цими фільтрами» · «Без фільтрів знайдеться N вправ» (plural by locale) · «Скинути фільтри», which keeps the query. LIBRARY 04f («жим ногами» + Груди).

#### Performance — [C]
- 341 exercises plus the trainer's own. The index is built once when the catalogue loads, and updated only when the catalogue or a custom exercise changes. Nothing is rebuilt per keystroke.
- Local and deterministic: no network request per character, works offline with the local catalogue, no AI, no language model, no embeddings, no paid API.

#### One search everywhere — [C]
The same index and rules serve the Exercise Library, adding exercises in Create Workout, adding to templates, replacing an exercise and picking exercises while editing a workout. Same IDs, canonical names and aliases; the same query and filters give the same results. The AI assistant may reuse the index later; no new AI integration now.

#### Custom exercises in search — [C]
- A saved custom exercise is searchable by its name at once and appears under «Мої», in the general catalogue and in every picker above. **[A]** Custom exercises have no aliases.
- Its whole lifecycle is in §6.3.

#### Exercise detail — [C]
- One description of about 40–60 words under the name and tags (2026-11-30). No accordion. The text hugs its height.
- «Дивитися відео» is a fixed LG button in a footer pinned above the home indicator; the page scrolls above it (2026-12-01). From workout creation «Додати до тренування» sits above it in the same footer.
- The image keeps the catalogue's 7:6 ratio (350 × 300 on a 390 screen), never cropped or stretched.
- The star is filled only when the exercise is in the trainer's favourites. The `Exercise Detail` master defaults to Off.

#### Acceptance tests — specification, not code
To be automated in the app codebase and run against the latest catalogue. Each case names the query, filters and expected result.

| # | Case | Example | Expected |
| --- | --- | --- | --- |
| 1 | Empty query | «» | Full list for the current filters |
| 2 | One character | «р» | Every exercise with a word starting with «р» |
| 3 | Partial name | «рум» | TR-EX-0071, 0072, 0073, 0074 only |
| 4 | Partial multi-word | «жим шт леж» | TR-EX-0131 and 0140 |
| 5 | Exact official name | «Жим штанги лежачи» | TR-EX-0131 first |
| 6 | Exact alias | «бабочка» | TR-EX-0156 first, then 0177 |
| 7 | English alias in the uk interface | «RDL» | Romanian deadlifts shown with `name_uk` |
| 8 | Capitalisation | «ЖИМ ШТАНГИ» | Same as «жим штанги» |
| 9 | Extra whitespace | «  жим   штанги » | Same as «жим штанги» |
| 10 | Apostrophe and hyphen | «хіп траст», «хіптраст», «хіп-траст» | Same set |
| 11 | Minor typo | «румуска» | The four Romanian deadlifts |
| 12 | Ambiguous alias | «махи руками» | All seven exercises with that alias |
| 13 | Several variations | «болгарські» | TR-EX-0027, 0028, 0029 |
| 14 | No duplicates | an exercise matched by name and alias | Shown once |
| 15 | Muscle filter | «Руки» | Only primary Біцепс, Трицепс, Передпліччя (38) |
| 16 | Equipment filter | «Гантелі» | Only exercises in that equipment group |
| 17 | Search + filters | «жим» + Груди + Гантелі | TR-EX-0135, 0136, 0137, 0138, 0158 |
| 18 | Search in favourites | «Обране» + «жим» | Only starred exercises that match |
| 19 | Search in own exercises | «Мої» + a new name | The custom exercise right after saving |
| 20 | No results | «зумба» | The «no match for the query» state |
| 21 | Query reset | × after «жим» with filters on | Filters stay, list shows the filtered set |
| 22 | Filter reset | «Скинути фільтри» in 04f | Query stays, filters clear |
| 23 | Catalogue integrity | load | 341 unique `TR-EX-` IDs, none changed |

#### Status — what exists and what does not

| Item | Designed in Figma | Documented | Implemented | Tested |
| --- | --- | --- | --- | --- |
| Search states 04a, 04e–04n | yes | yes | no | no |
| Search rules, ranking, typos | n/a | yes | no | no |
| Primary-muscle filters | yes (04b) | yes | no | no |
| Custom exercise lifecycle 05–05j, 04n, CREATE D/09 | yes | yes (§6.3) | no | no |
| Client App number, date and scale questions | yes (CLIENT Q/09–Q/11a) | yes (flows.md) | no | no |
| Ukrainian word forms | n/a | yes | no | no |
| Exercise detail, one description | yes (04a) | yes | no | no |
| Select fields and selection sheets in the exercise form | yes (05–05d, 05k, 05l, D/09) | yes (§6.3) | no | no |
| Filter sheet, top and bottom | yes (04d, 04d-1) | yes | no | no |
| Error report to Telegram | sheet only (04c, 04d) | yes (§10) | no | no, future requirement |
| Acceptance tests | n/a | yes (table above) | no | no |

### 6.3 Custom exercises — lifecycle (owner brief «Final Library Closure», 2026-11-30)

**Status:** designed in Figma and documented. Not implemented, not tested.

#### One form — [C]
- One component, `Custom Exercise Form` (UI Kit, «Components / Workout», `1433:3959`), is used for creating from the Library (LIBRARY 05, 05a), creating from Create Workout (CREATE D/09) and editing (LIBRARY 05d). Fields, order, validation and video behaviour are identical everywhere.
- Since 2026-11-30 the four groups are select fields, not chips: «Основна група м’язів» and «Тип вправи» open a single-choice sheet of `Choice Tile` with no indicator that closes on a tap; «Додаткові групи м’язів» and «Обладнання» open a multiple-choice sheet of `Choice Tile` with the `Checkbox` on the right and «Застосувати» (2026-12-01: the onboarding tiles, not `List Item` with `Radio`). The main group is not listed among the extra ones. Chosen values show in the field and wrap rather than run under the chevron. Figma: LIBRARY 05k, 05l.
- Required (2026-12-01, owner): «Назва вправи», «Основна група м’язів», «Опис» and «Фото або ілюстрація». Optional: «Додаткові групи м’язів», «Тип вправи», «Обладнання», «Посилання на відео». Optional fields are never forced. «Опис» replaced the two technique fields on 2026-12-01 and is shown as the exercise's description.
- The photo shows in the form at the catalogue ratio with «Змінити фото» (`Custom Exercise Form` `Photo=Added`). A required photo can be replaced, never removed.
- Validation follows the Library pattern (flows.md, questionnaire builder): errors under the field on save, scroll to the first one, nothing while typing. The name is trimmed and required; the main muscle group must be chosen. **[A]** An own exercise may not repeat the name of another own exercise; it may share a name with an official one.
- The video is a link only. **[A]** It must be an https address; otherwise «Перевір посилання». No upload, no hosting in the MVP.

#### Entry points — [C]
| From | After «Зберегти вправу» |
| --- | --- |
| Library (04 «+») | Saved to the trainer's own exercises, searchable and filterable at once; returns to the Library where the trainer was, with «Вправу збережено» |
| Create Workout (picker «+», D/09) | Saved to the trainer's own exercises and added to the current workout; returns to the builder with every earlier exercise and parameter unchanged |
| Edit (05d, from ⋯ «Редагувати») | Updates the exercise; returns to its detail with «Вправу збережено» (05e) |

#### Detail and menu — [C]
- Own and official exercises share `Exercise Detail`. Only the ⋯ menu differs: official «Повідомити про помилку» (04b), own «Редагувати» and the destructive «Видалити» (05c). No badge marks ownership.
- An own exercise always has a photo (required since 2026-12-01); without a video link there is no video button.
- The ⋯ menu is the native iOS menu with «Видалити» in system red; confirmations are native alerts with the bold cancel action and the destructive action in system red (05g, 05h, 05i).

#### Saving — [C]
- Success only after the server confirms (05e). A failure keeps every value in the form, shows «Не вдалося зберегти вправу» at the top, and «Зберегти вправу» stays for another try (05f).
- Leaving the form with changes asks «Не зберігати зміни?» with «Залишитися» and «Не зберігати» (05g).

#### Deleting — [C]
- «Видалити» always asks: «Видалити вправу?» · «Вона зникне з каталогу й пошуку.» (05h).
- If the exercise is used in workouts, the alert names the count: «Вправа є в 3 тренуваннях. Там вона залишиться, а з каталогу й пошуку зникне.» (05i).
- Deleting hides the exercise from the catalogue, search, filters and pickers. Saved, assigned and completed workouts keep it, and the session history stays readable. **[A]** The record is kept and marked deleted rather than erased.
- After deleting: back to the list with «Вправу видалено» (05j).

#### Ownership — [A]
- Stable unique IDs that never collide with `TR-EX-` IDs; owned by the trainer's account; never part of the public catalogue.
- A client who receives a workout with an own exercise can read that exercise through the relationship, nothing more.

---

## 7. Import and updates

- **[C]** The import is an **upsert by `id`**: a new ID is created, an existing ID is updated in place. Running it twice changes nothing.
- **[C]** The import never deletes anything. An ID missing from a new file is marked `deprecated` and hidden from the library, but it stays readable in every workout that uses it.
- **[C]** The import never touches trainer data: favourites, the trainer's own exercises (FR-EX-05/06), workouts, templates or sessions.
- **[C]** It validates before writing and refuses the whole file on: a wrong count against `exercise_count`, a duplicate ID, an ID outside the pattern, a missing image file, or a `video_url` that is not a specific video link. It reports what it found.
- **[C]** It records the catalogue `version` and `created_on` with each import, so any exercise can be traced to the file it came from.
- **[C]** Texts, images and videos can be corrected after trainer review without changing the ID. Previous video choices are kept in history (`video_previous_record`, `video_review_history`).

---

## 8. Exercises inside workouts

- **[C]** A workout row stores `exercise_id` plus its own parameters: sets, reps or range, rest, per-side flag, set type and note (see `trenumi_workout_templates_v2.json`). Editing the catalogue never changes those parameters.
- **[C]** A workout always shows the exercise's **current** name, image and video from the catalogue, through the ID.
- **[C]** A deprecated exercise stays visible in existing workouts, marked for the trainer to replace. It is not offered for new workouts.
- **[C]** The trainer's own exercises use their own ID range and are never overwritten by an import.

---

## 9. Equipment groups — **[C] approved 2026-11-19**

Eleven filter groups cover all 78 values in v3 (341 exercises). Each exercise keeps its exact `equipment` value from the JSON, and the group is only a filter label. The Smith machine («Машина Сміта») belongs to «Тренажери». Килимок, стіна and сходи stay in «Власна вага». «Лави й стійки» is its own group.

**Several groups per exercise — `additional_equipment` (future model, optional).** v3 has one `equipment` value per exercise, so the table below gives each exercise one group. When an exercise needs combined equipment, it can carry `additional_equipment`: a list of further exact values from the same vocabulary, for example `["Лава"]` on a dumbbell bench press. The exercise then belongs to every group of `equipment` ∪ `additional_equipment`. **[C]** The field is filled only after review with trainers. It is not filled automatically, and the current catalogue is not changed just to add unconfirmed equipment.

| Group | Exercises | Catalogue values |
| --- | --- | --- |
| Власна вага | 74 | Власна вага (58), Без обладнання (2), Килимок (8), Стіна (3), Дверний отвір (1), Сходинка (1), Сходи (1) |
| Гантелі | 48 | Гантелі (34), Гантеля (14) |
| Штанга | 39 | Штанга (30), EZ-гриф (2), Т-гриф (2), Трап-гриф (1), Лендмайн (2), Диск (2) |
| Тренажери | 47 | Машина Сміта (9), Жим ногами (5), Тренажер згинання ніг (4), Розгинання ніг (2), Тренажер для литок (3), Гравітрон (2), Грудний тренажер (2), Пек-дек (1), Зворотний пек-дек (1), Тренажер відведення (2), Тренажер приведення (1), Тяговий тренажер (2), Плечовий тренажер (1), Тренажер для дельт (1), Біцепс-тренажер (1), Трицепс-тренажер (1), Тренажер пуловер (1), Тренажер для преса (1), Тренажер для сідниць (1), Тренажер хіп-траст (1), Гак-машина (1), Маятниковий тренажер (1), Поясний тренажер (1), Тренажер гіперекстензії (1), GHD тренажер (1) |
| Блоки й кросовер | 36 | Кросовер (22), Верхній блок (9), Нижній блок (5) |
| Функціональний інвентар | 22 | Медбол (3), Фітбол (2), Сендбег (2), Бойові канати (2), Сани (2), Пліобокс (2), Платформа (3), Степ-платформа (1), Скакалка (1), Слайдери (1), Колесо для преса (1), Палиця (1), Ролик для зап'ясть (1) |
| Резинки й ролери | 19 | Еспандер (9), Міністрічка (6), Ролер (4) |
| Лави й стійки | 17 | Лава (12), Лава Скотта (1), Римський стілець (2), Стійка для преса (2) |
| Турнік, бруси, TRX | 17 | Турнік (8), Низька перекладина (1), Бруси (2), Паралетси (1), Кільця (1), TRX (4) |
| Гирі | 14 | Гиря (11), Гирі (3) |
| Кардіотренажери | 8 | Бігова доріжка (2), Велотренажер (1), Спін-байк (1), Гребний тренажер (1), Еліптичний тренажер (1), Степер (1), SkiErg (1) |

---

## 10. «Повідомити про помилку» — feedback during MVP testing

**[C] (2026-11-19).** Trainers can flag a problem with any catalogue exercise.

- **Entry:** the ⋯ button on Exercise Detail opens the system menu with «Повідомити про помилку» (see «Actions on an exercise» in §6). The ⋯ is a 48 × 48 target (CLAUDE.md §4.3), above the 44 × 44 pt minimum. The menu item is 44 pt high, as in the system menu, and every chip and button in the sheet has a target of at least 48.
- **Sheet:** «Що не так із вправою?», with the exercise name under it. Categories, **one or more**: «Ілюстрація», «Техніка або опис», «Назва або м'язи», «Відео», «Інше». An **optional** comment. «Надіслати» is enabled once a category is chosen; «Скасувати» closes without sending.
- **After sending:** the sheet closes, the toast «Дякуємо! Повідомлення надіслано» appears, and the trainer stays on the exercise. In Figma this is a shown state, not a working submission.
- **Record** (stack-independent):

  | Field | Source |
  | --- | --- |
  | `exercise_id` | taken automatically from the open exercise — the trainer never types it |
  | `categories` | the chosen chips, stored as stable keys: `illustration`, `technique`, `name_muscles`, `video`, `other` |
  | `comment` | optional free text |
  | `catalogue_version` | the v3 `version` the app holds |
  | `image_filename`, `video_url` | as shown at the moment of the report |
  | `reporter` | the trainer's account |
  | `app_version`, `locale`, `created_at` | from the device |

- **Delivery: [O] requirement for the future backend, not built or tested** (owner, 2026-11-30). Reports are never shown to clients and never change the exercise by themselves.
  1. The app sends the report to the Trenumi backend with an idempotency key made on the device, so a second tap on «Надіслати» or a retry never creates a duplicate.
  2. The backend validates it, stores it in the database with status `new` and answers the app. The app shows «Дякуємо! Повідомлення надіслано» only after this answer. Success never depends on Telegram.
  3. After saving, a backend job sends one message through the Telegram Bot API (`sendMessage`) to the Trenumi group `chat_id`, with the `message_thread_id` of the topic «❗ Баги та допомога». It never goes to the general chat, another group or a channel.
  4. The bot is a member of the group with permission to post in topics.
  5. The bot token, `chat_id` and `message_thread_id` live in server configuration only, never in the app or the repository.
  6. If Telegram is unavailable, the report stays stored and the job retries with backoff until it is delivered; the delivery state is kept on the report.
  7. Message format:

     ```
     🐞 Нова скарга · Trenumi
     Вправа: <name_uk>
     ID вправи: <exercise_id>
     Проблема: <categories>
     Коментар: <comment or «—»>
     ID скарги: <report id from the system>
     Дата: <date and time of sending>
     Статус: Нова
     ```

  8. No personal data of trainers or clients goes to Telegram: no names, emails or phone numbers. The reporter stays in the database only.
  9. Until this is connected and tested, it is described as a requirement, not as a working feature.
- **Figma:** LIBRARY / 04b (menu), 04c (sheet, `Exercise Report Sheet` `942:2867`), 04d (sent).

---

## 11. Deferred to the app-development phase — **[O]**

Nothing below is built now: no backend, and no extra technical screens without approval.

| # | Decision |
| --- | --- |
| O-1 | Technology stack (README decision 11, PRD NFR-10) |
| O-2 | Server storage for the catalogue and the 341 illustrations |
| O-3 | WebP support on target devices (Figma could not decode these files) |
| O-4 | Image sizes, optimisation and caching |
| O-5 | Backend for error reports |
| O-6 | The admin process for handling trainer feedback (who triages, how fixes reach the catalogue) |
| O-7 | Full English localisation of the technique text |
| O-8 | Whether the builder row menu also gets «Повідомити про помилку» (§6) |
| O-9 | The exact copy for «video could not open» (§5.2) |
