# Thesis Project

This folder contains a friend's thesis project, written collaboratively with Claude using the Academic Research Skills toolkit.

---

## Installed Skills (local to this project)

Four skills are installed in `.claude/commands/` and are available **only within this project folder**:

| Command | Purpose |
|---------|---------|
| `/deep-research` | 13-agent literature review & research system (7 modes) |
| `/academic-paper` | 12-agent paper writing pipeline (10 modes) |
| `/academic-paper-reviewer` | 7-agent peer review simulator (5 reviewer personas) |
| `/academic-pipeline` | Full 10-stage orchestrator: research → write → review → finalize |

**Recommended entry point:** `/academic-pipeline` — it coordinates all three other skills in sequence, with mandatory integrity checkpoints between each stage.

---

## Thesis Info

- **Author:** Leander Hunold (Matrikelnummer: 586403)
- **Institution:** Deutsche Sporthochschule Köln — Institut Kreislaufforschung und Sportmedizin, Abt. 2
- **Supervisor:** Dr. rer. nat. Nadira Gunasekara
- **Studiengang:** B.A. Sport und Gesundheit in Prävention und Therapie
- **Field / Discipline:** Exercise Oncology / Sports Science
- **Topic:** Auswirkungen von Ausdauertraining auf das kardiovaskuläre System bei Menschen mit Bronchialkarzinom – Eine systematische Literaturarbeit
- **Paper type:** Systematische Literaturarbeit (no own data collection — pure literature review)
- **Citation format:** APA 7.0 (in running text: "und" written out, not "&")
- **Length:** 30–40 pages
- **Primary outcome:** VO₂max — all other cardiovascular parameters secondary, mentioned but not elaborated
- **Key addition from supervisor:** Wearables (pulse trackers, HR monitors) for training intensity monitoring — must include studies using wearable devices
- **PICO:**
  - P: Menschen mit Bronchialkarzinom (all stages, pre/post-surgical AND during active treatment); mixed cancer populations OK if outcomes relevant
  - I: Ausdauertraining / aerobes Training; incl. wearable-monitored interventions
  - C: Keine Intervention / Standardversorgung / andere Trainingsform
  - O: Primär VO₂max; sekundär: HR, 6MWT, HRV, körperliche Belastbarkeit
- **Exclusion criteria confirmed:** Systematic reviews + meta-analyses excluded as primary result sources (OK in intro/theory/discussion); resistance-only/flexibility-only; no cardio outcome; non-cancer lung disease; animal studies
- **Leander's outline (from Gliederung BA docx):** 1. Einleitung | 2. Theoretischer Hintergrund (2.1 Bronchialkarzinom Epidemiologie/Pathophysiologie, 2.2 Kardiovaskuläres System + Auswirkungen, 2.3 Bedeutung körperlicher Aktivität, 2.4 Kardiovaskuläre Effekte akut/chronisch, 2.5 Trainingswiss. Grundlagen incl. Belastungssteuerung/Intensitätsbereiche, 2.6 Spezifische Effekte bei Bronchialkarzinom, 2.7 Klinische Besonderheiten) | 3. Methodik (3.1–3.7: Design, Suchstrategie, Kriterien, PRISMA, Datenextraktion, Qualitätsbewertung, Datensynthese) | 4. Ergebnisse (4.1–4.4) | 5. Diskussion (5.1–5.2) | 6. Fazit (6.1–6.3) | Literaturverzeichnis | Anhang

## Key Documents

| Document | Link / Path |
|----------|------------|
| Exposé v2 (FINAL — send to Dr. Gunasekara) | https://docs.google.com/document/d/15e3v-GY8vfBNsp17SV9NcQaxYGnZMkar0DbHqPALWto/edit |
| Source review / decisions Google Doc | https://docs.google.com/document/d/1BnhNyPJ5M5MerSPE_FPmjlfLRwbuLayOMoGcce6lD0o/edit |
| Literature search (local) | `projects/thesis/literature-search.md` |

## Next Steps (priority order)

1. **Leander fills in** Exposé v2: Postanschrift, E-Mail, Telefon → sends to Dr. Gunasekara for approval
2. **Once approved:** Finalise source list — answer pending Q12–Q17 in Google Doc (systematic review decision for B1/B2/B4/B5; decisions on A2, A6, A9, C9; PRISMA search numbers from PubMed)
3. **Find wearables studies** — search PubMed for wearable devices + exercise training + cancer/lung cancer
4. **Build PRISMA flowchart** — needs PubMed search numbers (Q15–Q17 in Google Doc)
5. **Start writing** — begin with Theoretischer Hintergrund (section 2) once source list is locked

---

## Progress Log

Track where we left off after each session so we can resume without losing context.

---

### Session 4 — 2026-06-11

**What was completed:**
- Read Exposé **v3** (FINAL — already submitted to Dr. Gunasekara). Contact fields filled. Noted 3 internal inconsistencies for the thesis (VO₂max vs VO₂peak; "Scott 2021" cited but only Scott 2018 in biblio; PICO P narrowed to "postoperativ" while text discusses during-treatment studies).
- **Applied post-operative population screen** (Leander's rule: every result-corpus study must include a post-op cohort). KEEP 10, RULED OUT 6 (Jones 2007, Patel 2023, Quist 2012/2015/2005, Gouez 2026). Documented in `literature-search.md` → "Post-Operative Population Screen (2026-06-11)".
- ⚠️ **Open conflict:** post-op rule excludes Gouez 2026 (primary wearable RCT, cited in submitted exposé). Recommended keeping wearable/intensity sources (Gouez, Schneider, Gil-Rey, Quevedo-Jerez) as theory+discussion background only. **Awaiting Leander's decision.**
- Reviewed ChatGPT Zeitplan; rebuilt it as `projects/thesis/timeline.md` (11.06→04.08): systematic search front-loaded, data extraction + quality appraisal given real time, supervisor check-in buffer added, intro written last.

**Where we stopped:** Source corpus screened; timeline rebuilt. Wearable conflict needs Leander's call before search strings are finalized.

**Blocking next steps:** (1) Wearable decision; (2) finalize search strings + run systematic PubMed search → lock PRISMA numbers.

### Session 3 — 2026-05-11/15

**What was completed:**
- Read Leander's filled-in exposé screenshot: confirmed Matrikelnummer 586403, DSHS Köln, Institut Kreislaufforschung Abt. 2
- Read Leander's outline docx — used his exact chapter structure
- Prof. Dr. Gunasekara requested wearables be included in scope
- Wrote Exposé v2 (Google Doc) — correct university, Leander's outline, wearables added, full 22-source APA bibliography, placeholders for address/email/phone

**Where we stopped:** Exposé v2 ready to send. Leander needs to add 3 contact fields then submit to Dr. Gunasekara.

**Blocking next steps:** Exposé approval → then source finalisation + PRISMA numbers → then writing begins.

### Session 2 — 2026-05-05

**Stage reached:** Source consolidation
**What was completed:** Integrated friend's Word doc (17 sources) with our 25 original sources. Applied updated inclusion/exclusion criteria from Google Doc responses. Identified systematic review contradiction (B1/B2/B4/B5 marked Include but should be excluded per Q7). Appended full updated status to Google Doc.
**Where we stopped:** Friend needs to answer Q12–Q17 in Google Doc (systematic review decision + 7 pending sources + PRISMA numbers).
**Next step:** Once Google Doc is answered → finalise source list → build PRISMA diagram → draft Methods section
**Key decisions confirmed:** APA 7.0 | 30-40 pages | VO₂max = primary outcome | both post-surgical + active treatment patients | German studies OK | NO systematic reviews (Q7) | mixed cancer populations OK if relevant
**Files produced/updated:** `literature-search.md` (needs update), Google Doc updated

### Session 1 — 2026-04-27

**Stage reached:** Pre-research / literature collection
**What was completed:** 25 sources identified and evaluated across 3 groups (A: core RCTs/trials, B: systematic reviews/meta-analyses, C: related/supporting). All sources are real and verified. Saved to `literature-search.md`.
**Where we stopped:** Sources identified and grouped. Exclusion criteria not yet formally applied. PRISMA diagram not yet created.
**Next step:** (1) Apply exclusion criteria to narrow to final included set; (2) Create PRISMA flowchart; (3) Verify [VERIFY]-flagged items against full texts
**Key decisions made:** PICO defined. Inclusion criteria: bronchial carcinoma/lung cancer population, aerobic/endurance intervention, cardiorespiratory outcome (VO₂max preferred, 6MWT/exercise capacity accepted). Exclusion criteria: other lung diseases without cancer, resistance-only or flexibility-only interventions, no cardiovascular outcome, no control or pre/post measure, animal studies.
**Files produced:** `literature-search.md`

---

> Add a new session block above each time you resume. Keep the most recent session at the top.

---

## Pipeline State

Current stage in the Academic Pipeline (update as we progress):

```
Stage 1  RESEARCH         [>] In progress — 17 confirmed sources; 7 pending; PRISMA numbers outstanding
Stage 2  WRITE            [ ] Not started
Stage 2.5 INTEGRITY CHECK [ ] Not started
Stage 3  REVIEW           [ ] Not started
Stage 4  REVISE           [ ] Not started
Stage 3' RE-REVIEW        [ ] Not started
Stage 4' RE-REVISE        [ ] Not started
Stage 4.5 FINAL INTEGRITY [ ] Not started
Stage 5  FINALIZE         [ ] Not started
Stage 6  PROCESS SUMMARY  [ ] Not started
```

### Current source tally
- Confirmed INCLUDE: 17
- Pending decision: 7 (A2, A6, A9, C9 + NEW-2/3/4/5/6/7 from Word doc)
- Confirmed EXCLUDE: 12
- Open question: systematic reviews B1/B2/B4/B5 (friend must confirm exclusion per Q7)

### Friend's prior sources (Bach Quellen 2.docx) — 17 total
Brunelli 2025, Campbell 2019, Coma 2023, Gil-Rey 2014, Gouez 2022, Gouez 2026, Ha 2019, Herrero 2006, Hiensch 2024, Himbert 2020, Humpel 2005, Patel 2023, Quevedo-Jerez 2019, Quist 2005, Schmitz 2010, Schneider 2020, Segal 2008

Mark stages `[x]` when complete, `[>]` when in progress.

---

## Notes & Decisions

> Running log of important choices made during the project (citation format, paper structure, key argument, etc.)

