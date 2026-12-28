..
   # *******************************************************************************
   # Copyright (c) 2026 Contributors to the Eclipse Foundation
   #
   # See the NOTICE file(s) distributed with this work for additional
   # information regarding copyright ownership.
   #
   # This program and the accompanying materials are made available under the
   # terms of the Apache License Version 2.0 which is available at
   # https://www.apache.org/licenses/LICENSE-2.0
   #
   # SPDX-License-Identifier: Apache-2.0
   # *******************************************************************************

Annex A5 – Previous audits
==========================

Status as of 2026-12-10. Read-only research. Sources: GitHub issues/PRs (``gh``, live), process_description snapshot
``process_description/process`` (the audit-status file ``process/standards/iso26262/iso26262.rst`` is byte-identical to ``main`` at
`833046bce7 <https://github.com/eclipse-score/process_description/commit/833046bce7>`__, PR #906), score snapshot
``score/docs`` (``docs/quality/qms_report.rst`` and the :need:`wp__audit_report` row identical to ``main`` at 65c1ba3b4e), and the
published exida summary report R087 V4R0 (23 Nov 2026,
`process_description/process/release_notes/_assets/ECLIPSE-1902-152_2025-R087-Safety-Audit-Summary-SCORE-V4R0.pdf <https://github.com/eclipse-score/process_description/tree/main/process/release_notes/_assets>`__).

Legend for the confirmation column:

- **R087** – the topic is rated ``ok`` in the published summary R087 V4R0 (topic level, not finding level).
- **A<n> (ticket)** – the follow-up ticket of audit n states it was resolved/confirmed in that audit.
- **inferred** – the finding was listed for presentation in audit n and is not carried over into the
  next follow-up ticket. No written per-finding confirmation is public; the full exida report R086 (checklist
  V0R11) is not public.
- **no** – not confirmed (still open, or resolved after the last audit).

---

1. Previous audits

------------------

All audits are ISO 26262:2018 *functional safety audits* (ISO 26262-2 Annex C.3) by **exida** (A. Eggerer,
P. Müller), contracted by the Eclipse Foundation (formerly by BMW), project 19/02-152_2025. Full report R086 (checklist)
is not public; summary report R087 is versioned per audit round.

.. list-table::
   :header-rows: 1

   * - #

     - Date
     - Scope (process areas)
     - Report
     - Follow-up tracking
   * - 1+2
     - before 2025-02-05 (incubation phase, "two sessions")
     - Safety Mgt, Change Mgt, Requirements, Architecture, Verification
     - R087 V0R0 24 Feb 2025 / V1R0 7 Mar 2025 (not public)
     - `process_description#2 <https://github.com/eclipse-score/process_description/issues/2>`__ (copied to) `score#537 <https://github.com/eclipse-score/score/issues/537>`__
   * - 3 (interim)
     - ~March 2025 (ticket 2025-03-18)
     - Verification (plus new items in QM, Safety, Release, Req, Arch, Impl per `score#1085 <https://github.com/eclipse-score/score/issues/1085>`__ "also from audit number 3")
     - full report only
     - `score#724 <https://github.com/eclipse-score/score/issues/724>`__, `score#1085 <https://github.com/eclipse-score/score/issues/1085>`__
   * - 4
     - 2025-05-12
     - Problem Mgt, Safety anomalies, Change, Config, Documentation, Tool Mgt
     - full report only
     - `score#1085 <https://github.com/eclipse-score/score/issues/1085>`__ + subs `score#1137 <https://github.com/eclipse-score/score/issues/1137>`__–`#1147 <https://github.com/eclipse-score/score/issues/1147>`__; epic `score#1087 <https://github.com/eclipse-score/score/issues/1087>`__
   * - 5 (interim)
     - ~June 2025 (ticket 2025-06-27)
     - Safety Analysis (QM "considered in Audit #5" per `process_description#671 <https://github.com/eclipse-score/process_description/issues/671>`__)
     - full report only
     - `process_description#48 <https://github.com/eclipse-score/process_description/issues/48>`__
   * - 6
     - 2026-01-14..16
     - All process areas (Req, Arch, SA, Impl, Verif, Safety Mgt, Problem, Change, Release, Config, Doc, Tool) + initial Security Mgt
     - R087 V2R0 20 Feb 2026 / V2R1 18 Mar 2026
     - prep `process_description#77 <https://github.com/eclipse-score/process_description/issues/77>`__ (subs `process_description#78 <https://github.com/eclipse-score/process_description/issues/78>`__–89, #169); findings epic `process_description#518 <https://github.com/eclipse-score/process_description/issues/518>`__ (subs #532, #556–#568); feedback `discussion 2234 <https://github.com/orgs/eclipse-score/discussions/2234#discussioncomment-15536187>`__
   * - 7
     - 2026-04-14
     - Development processes (Req, SA, Impl, Verif) + carried-over Safety Mgt
     - R087 V3R0 May 2026 / V3R1 Jul 2026
     - `process_description#652 <https://github.com/eclipse-score/process_description/issues/652>`__; status page `process_description PR #685 <https://github.com/eclipse-score/process_description/pull/685>`__ (`score#2915 <https://github.com/eclipse-score/score/issues/2915>`__)
   * - 8
     - 2026-11-04..06
     - Safety Mgt incl. SW component qualification, Problem, QM, Change, Release, Req, Arch, SA, Impl, Verif, Tool Mgt, AI concept
     - **R087 V4R0, 23 Nov 2026 – published** in `process_description PR #901 <https://github.com/eclipse-score/process_description/pull/901>`__ (release note v2.3.0, `score#3544 <https://github.com/eclipse-score/score/issues/3544>`__)
     - prep `process_description#828 <https://github.com/eclipse-score/process_description/issues/828>`__; findings epic \*\*`process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__ – OPEN\*\* (sub-issue of `score#2276 <https://github.com/eclipse-score/score/issues/2276>`__); status page `process_description PR #906 <https://github.com/eclipse-score/process_description/pull/906>`__

Not performed / not found:

- **Security audit:** `score#2175 <https://github.com/eclipse-score/score/issues/2175>`__ "Perform Security Audit" closed 2026-08-26 "Closed for now" with no report; no ISO/SAE 21434 audit on record. The safety audit ticket `score#2173 <https://github.com/eclipse-score/score/issues/2173>`__ was closed the same way (the exida audit itself continued).
- **Internal platform process audit** (:need:`wf__exe_pltprocess_audit`): none found. The QMS report
  `score docs/quality/qms_report.rst <https://github.com/eclipse-score/score/blob/main/docs/quality/qms_report.rst>`__
  (:need:`doc__score_qms_report`, status **draft**) lists "Platform process audit – once for every platform release – **Open**"
  and the plan allows "Delta audit allowed to achieve 100%".
- :need:`wp__process_impr_report`: no report. The platform safety plan points to the process_description issue list;
  the QMS report row is "-". Lessons-learned epic `process_description#522 <https://github.com/eclipse-score/process_description/issues/522>`__ is open.

Inconsistencies to note:

- R087 V4R0 says "**seven** audit meetings have been conducted"; S-CORE numbers the Nov 2026 meeting as **#8**
  (`process_description#828 <https://github.com/eclipse-score/process_description/issues/828>`__/#869). Numbering of 1–5 is reconstructed from ticket titles (3 and 5 are "interim").
- The platform safety plan's :need:`wp__audit_report` row still points to the **closed** audit-6 epic `process_description#518 <https://github.com/eclipse-score/process_description/issues/518>`__ with status
  "intermediate" (`safety_management.rst L453–456 <https://github.com/eclipse-score/score/blob/main/docs/platform_management_plan/safety_management.rst>`__),
  not to `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__ or the published R087 V4R0.
- Release note v2.3.0 "Known Issues 2" says "8 open actions, 7 recommendations, 1 audit not started" (= R087 topic
  level). The per-clause status page gives 12 ``action``, 9 ``recommendation``, 2 ``open``, 0 ``deviation`` std_reqs (see 2.3).

---

2. Findings

-----------

2.1 Findings closed in tracker, from audits 1–5
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - ID / title (short)

     - Area
     - Source
     - Status
     - Evidence of resolution
     - Confirmed in subsequent audit
   * - Action_15 safety culture page; cybersecurity
     - Safety Mgt
     - A1/2 `score#537 <https://github.com/eclipse-score/score/issues/537>`__
     - closed
     - `score PR #329 <https://github.com/eclipse-score/score/pull/329>`__
     - inferred (A6); but R087: *Safety culture = Action* (now Action_88)
   * - Action_17 cybersecurity not addressed
     - Safety/Security Mgt
     - A1/2, `score#1085 <https://github.com/eclipse-score/score/issues/1085>`__
     - closed
     - `score#709 <https://github.com/eclipse-score/score/issues/709>`__
     - inferred (A6, `process_description#78 <https://github.com/eclipse-score/process_description/issues/78>`__)
   * - Action_18 safety anomalies page
     - Safety Mgt
     - A1/2
     - closed
     - `score PR #329 <https://github.com/eclipse-score/score/pull/329>`__
     - no – topic still *Action* in R087 (Action_19/89)
   * - Finding: role descriptions not detailed; roles not linked to WP/process
     - Safety Mgt
     - A1/2
     - closed
     - `score PR #329 <https://github.com/eclipse-score/score/pull/329>`__
     - inferred (A6); R087 roles = ok
   * - Action_20 ISO 26262-4 §7 applicability
     - Safety Mgt
     - A1/2
     - closed (tailored)
     - `score PR #329 <https://github.com/eclipse-score/score/pull/329>`__
     - R087 (Part 4 n/a items)
   * - Action_21 platform safety plan page
     - Safety Mgt
     - A1/2
     - closed
     - `score PR #399 <https://github.com/eclipse-score/score/pull/399>`__
     - R087 planning = ok
   * - Action_22 how safety plan objectives are reached
     - Safety Mgt
     - A1/2
     - closed
     - project board (no PR)
     - R087 planning = ok
   * - Action_5 classification PAS 8926 compliant
     - Safety Mgt
     - A1/2
     - closed
     - guideline_component_classification (no PR)
     - inferred (A6)
   * - Action_6 qualification process per classification
     - Safety Mgt
     - A1/2
     - closed → **reopened in substance**
     - module safety plan
     - **no** – A8 Action_94–97 on component qualification
   * - Action_7 classification page
     - Safety Mgt
     - A1/2
     - closed
     - `score PR #329 <https://github.com/eclipse-score/score/pull/329>`__
     - inferred (A6)
   * - Action_47 contributor cannot approve own CR
     - Change Mgt
     - A1/2
     - closed
     - CODEOWNERS, `process_description#84 <https://github.com/eclipse-score/process_description/issues/84>`__
     - inferred (A6); related open `reference_integration#430 <https://github.com/eclipse-score/reference_integration/issues/430>`__ (release approval not by project leads)
   * - Action_8 hash attribute tool (change impact)
     - Requirements
     - A1/2 → A6 → A7
     - closed 2026-10-12
     - `process_description#535 <https://github.com/eclipse-score/process_description/issues/535>`__, `process_description PR #827 <https://github.com/eclipse-score/process_description/pull/827>`__
     - inferred (A8, not in `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__)
   * - Action_9 tool requirements to be audited
     - Requirements/Tool
     - A1/2 → A6
     - closed (`process_description#568 <https://github.com/eclipse-score/process_description/issues/568>`__ closed 2026-11-02)
     - gd_temp__req_tool_req; docs-as-code tool reqs
     - inferred (A8)
   * - Action_10 AoU requirements to be audited
     - Requirements
     - A1/2
     - closed
     - `process_description#95 <https://github.com/eclipse-score/process_description/issues/95>`__, `score#1882 <https://github.com/eclipse-score/score/issues/1882>`__
     - R087 *TSR (AoU) = ok* (A7 corrected)
   * - Action_11 AoU auto-populated in safety manual
     - Requirements
     - A1/2
     - closed
     - safety manual template
     - inferred
   * - Action_12 feature-level safety manuals
     - Requirements
     - A1/2 → A6 as Action_65
     - closed
     - see Action_65
     - A7 (`process_description#556 <https://github.com/eclipse-score/process_description/issues/556>`__ "resolved 14Apr2026")
   * - 9 unnumbered Req findings (created/updated date, concept page, tool req template, GD_REQ linkage_safety, checklist Q2/Q5, 8-digit ID, formal inspection, CM of reqs)
     - Requirements
     - A1/2
     - closed
     - doc links in `score#537 <https://github.com/eclipse-score/score/issues/537>`__ (no PRs)
     - inferred; R087 req spec = ok
   * - Recommendation: tool-supported ASIL inheritance for decomposition
     - Requirements
     - A1/2
     - **open (deferred, "not relevant now")**
     - –
     - no
   * - Deviation_10 UML subset
     - Architecture
     - A1/2
     - closed
     - architecture_guideline
     - A8 agenda "Architecture – no findings" (`process_description#828 <https://github.com/eclipse-score/process_description/issues/828>`__)
   * - Action_29/30/31/33/34/35 dynamic views, negative cases, ASIL in diagrams, sub-component, fig. caption
     - Architecture
     - A1/2
     - closed
     - `process_description PR #414 <https://github.com/eclipse-score/process_description/pull/414>`__ (30/31), `process_description#82 <https://github.com/eclipse-score/process_description/issues/82>`__
     - A8 agenda "no findings"; R087 SW arch = *Recommendation*
   * - Deviation_11 req→design traceability; Deviation_12 arch↔code traceability
     - Architecture
     - A1/2
     - closed
     - traceability model, `process_description#82 <https://github.com/eclipse-score/process_description/issues/82>`__
     - as above
   * - Action_32 traceability between arch models
     - Architecture
     - A3/4
     - closed
     - metamodel
     - as above
   * - Action_36/38/39/40, Recommendation_3 checklists & inspections
     - Architecture
     - A1/2
     - closed
     - score_review_concept, `process_description#82 <https://github.com/eclipse-score/process_description/issues/82>`__
     - as above
   * - Action_37 complexity criteria (ARC_03_03)
     - Architecture
     - A1/2 → A6
     - closed 2026-03-20
     - `process_description#563 <https://github.com/eclipse-score/process_description/issues/563>`__
     - A8 agenda "no findings"
   * - Finding: language interface visible
     - Architecture
     - A1/2
     - closed
     - –
     - inferred
   * - Action_48 target-near test environment
     - Verification
     - A1/2
     - closed
     - software_verification.html
     - inferred
   * - Action_49 ISO methods explained
     - Verification
     - A1/2
     - closed
     - `score#497 <https://github.com/eclipse-score/score/issues/497>`__
     - inferred
   * - Action_50 coverage targets table 37
     - Verification
     - A1/2 → A6
     - closed
     - `process_description#643 <https://github.com/eclipse-score/process_description/issues/643>`__
     - inferred (A7)
   * - Action_51 physical location of reference system
     - Verification
     - A1/2 → A6 → A7
     - closed
     - `score#666 <https://github.com/eclipse-score/score/issues/666>`__, `score#608 <https://github.com/eclipse-score/score/issues/608>`__
     - **A8 (`process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__: "Resolved in latest report")**
   * - Action_53 Bazel test skipping
     - Verification/Tool
     - A1/2
     - closed
     - verification plan argument
     - inferred
   * - Action_54 test level attribute / methods recognisable
     - Verification
     - A1/2
     - closed 2025-12-18
     - `score#498 <https://github.com/eclipse-score/score/issues/498>`__
     - inferred (A6)
   * - Deviation_19 review of pre-existing OSS tests
     - Verification
     - A1/2
     - closed
     - verification plan
     - inferred; related open `process_description#505 <https://github.com/eclipse-score/process_description/issues/505>`__
   * - Action_55 verification independence; Action_56 number of reports
     - Verification
     - A1/2
     - closed
     - verification workflows
     - inferred
   * - Interim-3 items (test levels, methods, fault injection, fuzzing …)
     - Verification
     - A3 `score#724 <https://github.com/eclipse-score/score/issues/724>`__
     - closed 2025-05-15, **one item unticked**: "State that all test levels are also executed on the reference hardware"
     - `score#791 <https://github.com/eclipse-score/score/issues/791>`__, `score#821 <https://github.com/eclipse-score/score/issues/821>`__, `score#777 <https://github.com/eclipse-score/score/issues/777>`__
     - partly
   * - Deviation_1/2/3, Action_13/14 problem status, ASIL classification, competent verification, blocker list
     - Problem Mgt
     - A4
     - closed
     - `score#1137 <https://github.com/eclipse-score/score/issues/1137>`__, `process_description#86 <https://github.com/eclipse-score/process_description/issues/86>`__
     - inferred (A6 lists only new Action_66–69)
   * - Deviation_4 affected versions / recall / user notification
     - Safety anomalies
     - A4
     - closed
     - `score#1138 <https://github.com/eclipse-score/score/issues/1138>`__
     - inferred; but A6 Action_68 on same topic
   * - Deviation_5 safety manager bypass escalation
     - Safety anomalies
     - A4
     - closed
     - `score#1138 <https://github.com/eclipse-score/score/issues/1138>`__
     - inferred
   * - Deviation_17 impact analysis on element level
     - Change Mgt
     - A4 → A6
     - closed 2026-10-19
     - `process_description PR #834 <https://github.com/eclipse-score/process_description/pull/834>`__, `process_description#567 <https://github.com/eclipse-score/process_description/issues/567>`__
     - R087 *CR analysis = ok*
   * - Deviation_18 committer competence
     - Change/Safety Mgt
     - A4
     - closed
     - `score PR #2290 <https://github.com/eclipse-score/score/pull/2290>`__ (per `process_description#84 <https://github.com/eclipse-score/process_description/issues/84>`__)
     - **no** – R087 *Competence management = Action* (Action_70)
   * - Small finding, Deviation_15, Deviation_16 baselining across repos/companies
     - Config Mgt
     - A4
     - closed
     - `process_description#88 <https://github.com/eclipse-score/process_description/issues/88>`__, `score#1140 <https://github.com/eclipse-score/score/issues/1140>`__, `score#1392 <https://github.com/eclipse-score/score/issues/1392>`__
     - R087 *Configuration mgt = ok*
   * - Deviation_20, Action_1, Action_2 documentation plan, version/date
     - Doc Mgt
     - A4
     - closed
     - `process_description#87 <https://github.com/eclipse-score/process_description/issues/87>`__, `score#1141 <https://github.com/eclipse-score/score/issues/1141>`__
     - R087 *Documentation mgt = ok*
   * - Action (use-case example), Finding (TCL figure arrow), Action_4 tool list
     - Tool Mgt
     - A4
     - closed
     - `score#1142 <https://github.com/eclipse-score/score/issues/1142>`__
     - inferred
   * - Deviation_6 QM roles
     - Quality Mgt
     - A3/4
     - closed
     - `score#316 <https://github.com/eclipse-score/score/issues/316>`__ (per `score#1085 <https://github.com/eclipse-score/score/issues/1085>`__)
     - R087 *QMS = ok*
   * - Deviation_7/8/9 escalation, SW safety analysis role, PMP part 6 statement
     - Safety Mgt
     - A3/4
     - closed 2025-11-28
     - `score#1143 <https://github.com/eclipse-score/score/issues/1143>`__
     - inferred (A6)
   * - Action_23/24/25/26 release delta, verification report ref., safety package, signature
     - Release Mgt
     - A3/4
     - closed
     - `process_description#89 <https://github.com/eclipse-score/process_description/issues/89>`__, `score#1144 <https://github.com/eclipse-score/score/issues/1144>`__
     - R087 *Release for production = ok*
   * - Action_45 remove ASIL D
     - Requirements
     - A3/4
     - closed
     - `process_description#93 <https://github.com/eclipse-score/process_description/issues/93>`__
     - inferred
   * - Deviation_14 inspection participants/roles
     - Requirements
     - A3/4 → A6
     - closed
     - `process_description PR #229 <https://github.com/eclipse-score/process_description/pull/229>`__, `process_description#532 <https://github.com/eclipse-score/process_description/issues/532>`__, `score PRs #2480 <https://github.com/eclipse-score/score/pull/2480>`__, `#2677 <https://github.com/eclipse-score/score/pull/2677>`__
     - A8 agenda "Requirements – no findings"
   * - Action_46 CM/baselines of requirement sets
     - Requirements
     - A3/4
     - closed
     - `process_description#79 <https://github.com/eclipse-score/process_description/issues/79>`__
     - inferred
   * - Action_27 Rust coding guideline
     - Implementation
     - A3/4 → A6 → A7
     - **closed in tracker, partly in substance**
     - `score PR #1224 <https://github.com/eclipse-score/score/pull/1224>`__, `score PR #3202 <https://github.com/eclipse-score/score/pull/3202>`__; `score_rust_policies PR #11 <https://github.com/eclipse-score/score_rust_policies/pull/11>`__ **open**, `score PR #2984 <https://github.com/eclipse-score/score/pull/2984>`__ closed unmerged
     - inferred (A8, not in `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__); R087 *unit design & impl. = Recommendation*
   * - Action_28 C++17
     - Implementation
     - A3/4
     - closed (kept C++17, gcc12)
     - `score#1146 <https://github.com/eclipse-score/score/issues/1146>`__
     - inferred
   * - Action_41 reference Rust guideline in PMP
     - Implementation
     - A3/4
     - closed
     - `score PR #1224 <https://github.com/eclipse-score/score/pull/1224>`__
     - inferred
   * - Action_42 static analysis acceptance criteria
     - Implementation
     - A3/4 → A6 → A7
     - closed in tracker; #652 notes CodeQL rule set "to be clarified"
     - `process_description#676 <https://github.com/eclipse-score/process_description/issues/676>`__, `score PR #2769 <https://github.com/eclipse-score/score/pull/2769>`__
     - inferred (A8)
   * - Deviation_13 unit test method selection; Action_43 test-level mapping
     - Verification
     - A3/4
     - closed 2026-01-08
     - `score#1147 <https://github.com/eclipse-score/score/issues/1147>`__
     - inferred (A6)
   * - Action_44 test selection argument for a feature
     - Verification
     - A3/4
     - closed
     - "Resolved during audit" (`process_description#566 <https://github.com/eclipse-score/process_description/issues/566>`__), `process_description#489 <https://github.com/eclipse-score/process_description/issues/489>`__
     - A6 (`process_description#566 <https://github.com/eclipse-score/process_description/issues/566>`__)
   * - 15 Safety Analysis review comments (goals per level, acceptance criteria, DFA/FMEA examples, cascading failures …)
     - Safety Analysis
     - A5 `process_description#48 <https://github.com/eclipse-score/process_description/issues/48>`__
     - closed 2025-09-15
     - `process_description#48 <https://github.com/eclipse-score/process_description/issues/48>`__
     - R087 *Safety analyses = ok*
   * - Action_58/59/60/61 DFA/FMEA targets, cascading, systematic faults, timing
     - Safety Analysis
     - A5 (`process_description#83 <https://github.com/eclipse-score/process_description/issues/83>`__)
     - closed
     - `process_description#83 <https://github.com/eclipse-score/process_description/issues/83>`__
     - R087 ok
   * - Action_57 "conformance" check
     - Quality Mgt
     - A5 → A6
     - closed 2026-10-19
     - `process_description PR #835 <https://github.com/eclipse-score/process_description/pull/835>`__, `score PR #3348 <https://github.com/eclipse-score/score/pull/3348>`__
     - inferred (A8); R087 QMS ok

2.2 Findings from audits 6 and 7
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - ID / title (short)

     - Area
     - Source
     - Status
     - Evidence of resolution
     - Confirmed in subsequent audit
   * - Action_65 feature-level safety manuals
     - Safety Mgt
     - A6 `process_description#556 <https://github.com/eclipse-score/process_description/issues/556>`__
     - closed
     - safety_management_workproducts
     - **A7** (`process_description#556 <https://github.com/eclipse-score/process_description/issues/556>`__)
   * - Deviation_21 which documents ("deviations" section)
     - Safety Mgt
     - A6
     - closed
     - plan templates
     - **A7** (`process_description#556 <https://github.com/eclipse-score/process_description/issues/556>`__)
   * - Action_70 required skills not limited to safety people
     - Safety Mgt
     - A6
     - **OPEN** ("post-poned to future release")
     - –
     - no – in `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__ "still open"; R087 *Competence mgt = Action*
   * - Action_71 safety plan planning per release
     - Safety Mgt
     - A6
     - closed
     - `score#2465 <https://github.com/eclipse-score/score/issues/2465>`__ (open epic), templates
     - inferred (A7/A8)
   * - Action_72 confirmation review checklists refer to ISO 26262
     - Safety Mgt/SA
     - A6 → A7
     - closed
     - `process_description PR #587 <https://github.com/eclipse-score/process_description/pull/587>`__, `process_description PR #591 <https://github.com/eclipse-score/process_description/pull/591>`__
     - inferred (A8)
   * - Action_84 planning in concept description
     - Safety Mgt
     - A6
     - closed
     - safety_management_concept
     - inferred (A7)
   * - 15 "not started" clauses 2-5.4.2.5 … 8-12.4.3
     - Safety Mgt
     - A6 `process_description#556 <https://github.com/eclipse-score/process_description/issues/556>`__
     - closed (argued in ticket)
     - links in `process_description#556 <https://github.com/eclipse-score/process_description/issues/556>`__; 2-6.4.10.x later tailored `process_description PR #873 <https://github.com/eclipse-score/process_description/pull/873>`__, `score PR #3453 <https://github.com/eclipse-score/score/pull/3453>`__
     - partly – R087: *Confirmation reviews = Recommendation*, *SW component qualification = Action*
   * - Action_66/67/68 topic, notification, derived faulty versions
     - Problem Mgt
     - A6 `process_description#557 <https://github.com/eclipse-score/process_description/issues/557>`__
     - closed 2026-10-16
     - `process_description PR #832 <https://github.com/eclipse-score/process_description/pull/832>`__, `score PR #3343 <https://github.com/eclipse-score/score/pull/3343>`__, `.github PR #126 <https://github.com/eclipse-score/.github/pull/126>`__
     - inferred (A8)
   * - Action_69 clarify "safety/security experts"
     - Problem Mgt
     - A6
     - closed
     - as above
     - **A8** (`process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__ "resolved in latest report")
   * - 2-5.4.3.3 / 2-5.4.3.4 (not started)
     - Problem Mgt / safety anomalies
     - A6
     - **OPEN**
     - –
     - no – std_req management_5431/5432 = *action*
   * - Action_76/77 AoU platform test completion / note
     - Requirements
     - A6 `process_description#559 <https://github.com/eclipse-score/process_description/issues/559>`__
     - closed
     - `score PR #2456 <https://github.com/eclipse-score/score/pull/2456>`__, `score PR #2584 <https://github.com/eclipse-score/score/pull/2584>`__
     - inferred
   * - Action_85 assumed safety mechanisms as stkh req/AoU
     - Requirements
     - A6
     - closed
     - stkh_req__dependability__safety_features\_\*
     - inferred
   * - 4-6.4.1.2/1.3/1.4/2.2 (not started)
     - Requirements
     - A6
     - closed (argued)
     - `process_description#559 <https://github.com/eclipse-score/process_description/issues/559>`__
     - R087 *TSR (AoU) = ok*
   * - Action_64 persistency AoU inconsistency
     - Safety Analysis
     - A6 → A7
     - closed 2026-10-01
     - `persistency PR #442 <https://github.com/eclipse-score/persistency/pull/442>`__
     - inferred (A8)
   * - Action_73 failure mode EX_01_01
     - Safety Analysis
     - A6
     - closed
     - `process_description PR #591 <https://github.com/eclipse-score/process_description/pull/591>`__
     - inferred (A7)
   * - 6-7.4.10/11/12 (not started)
     - Safety Analysis
     - A6
     - closed ("will be rolled out")
     - `process_description#560 <https://github.com/eclipse-score/process_description/issues/560>`__
     - R087 ok
   * - Action_74 complexity metric criteria
     - Implementation
     - A6 `process_description#561 <https://github.com/eclipse-score/process_description/issues/561>`__
     - closed
     - –
     - inferred
   * - Action_75 "100%" in quality metrics
     - Implementation
     - A6
     - closed
     - `score PR #2769 <https://github.com/eclipse-score/score/pull/2769>`__
     - inferred
   * - Hint: document compiler checks
     - Implementation
     - A6
     - closed
     - `process_description#676 <https://github.com/eclipse-score/process_description/issues/676>`__
     - inferred
   * - 6-5.4.2 / 6-5.4.3 (not started)
     - Implementation
     - A6
     - closed
     - `score PR #2663 <https://github.com/eclipse-score/score/pull/2663>`__
     - R087 *General topics = ok*
   * - Action_80 interface-based testing
     - Verification
     - A6 `process_description#566 <https://github.com/eclipse-score/process_description/issues/566>`__
     - closed
     - `process_description#625 <https://github.com/eclipse-score/process_description/issues/625>`__, `process_description PR #626 <https://github.com/eclipse-score/process_description/pull/626>`__
     - inferred
   * - Action_81 static code analysis meaning
     - Verification
     - A6
     - closed
     - `process_description PR #648 <https://github.com/eclipse-score/process_description/pull/648>`__
     - inferred
   * - Action_82 reference integration triggered on component change
     - Verification
     - A6
     - closed in tracker (process req added)
     - `process_description PR #644 <https://github.com/eclipse-score/process_description/pull/644>`__; implementation `reference_integration PR #190 <https://github.com/eclipse-score/reference_integration/pull/190>`__ **closed unmerged**
     - partly
   * - 8-9.4.2.2, 8-9.4.3.3 (partly covered)
     - Verification
     - A6
     - 9.4.2.2 ok after #906; **9.4.3.3 = action (Action_90)**
     - `process_description#707 comment <https://github.com/eclipse-score/process_description/issues/707>`__
     - no
   * - Action_78 who accepts CRs for feature/component
     - Change Mgt
     - A6 `process_description#567 <https://github.com/eclipse-score/process_description/issues/567>`__
     - closed 2026-10-19
     - `process_description PR #834 <https://github.com/eclipse-score/process_description/pull/834>`__
     - inferred (A8)
   * - 8.4.1.2/1.3/2.2/3.1/4.2 (not started)
     - Change Mgt
     - A6
     - closed
     - `process_description PR #834 <https://github.com/eclipse-score/process_description/pull/834>`__
     - R087: CR analysis/evaluation ok, **Change requests = Recommendation**
   * - Action_3 tool evaluation in progress
     - Tool Mgt
     - A4 → A6
     - closed in tracker; **open in substance**: clang-analyzer, CodeQL, gcovr, llvmcov, GitHub Actions, Ferrocene, Rust not evaluated
     - `score#3418 <https://github.com/eclipse-score/score/issues/3418>`__ **open**
     - no
   * - Action_63 functional description of tool features
     - Tool Mgt
     - A6
     - closed
     - `score PR #3451 <https://github.com/eclipse-score/score/pull/3451>`__, `process_description PR #871 <https://github.com/eclipse-score/process_description/pull/871>`__
     - ticked in `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__ after A8 (confirmation pending)
   * - Action_83 user verifies tool version/usage
     - Tool Mgt
     - A6
     - closed in tracker; requirement added `process_description PR #856 <https://github.com/eclipse-score/process_description/pull/856>`__; :need:`gd_req__tool_version_check` **not implemented** (`process_description#858 <https://github.com/eclipse-score/process_description/issues/858>`__)
     - –
     - no – continued as Action_92
   * - 8-11.4.2 … 8-11.4.6.2 (not started)
     - Tool Mgt
     - A6 `process_description#568 <https://github.com/eclipse-score/process_description/issues/568>`__
     - closed (argued)
     - `process_description#568 <https://github.com/eclipse-score/process_description/issues/568>`__
     - no – R087: 11.4.2/11.4.3/11.4.4 = Action, 11.4.5/11.4.6 = Recommendation
   * - Action_86 example test report
     - Verification
     - A7 `process_description#652 <https://github.com/eclipse-score/process_description/issues/652>`__
     - closed
     - `platform verification report <https://eclipse-score.github.io/reference_integration/main/verification_report/platform_verification_report.html>`__
     - inferred (A8)
   * - Action_87 ISO reqs addressed by process description
     - Verification
     - A7
     - closed
     - verification_specification guidance
     - inferred (A8)
   * - 6-7.4.7 component qualification (arch)
     - Safety Mgt
     - A7
     - closed (argued)
     - module safety plan
     - **no** – A8 Action_94–97
   * - Action_89 safety manager participates in FT meetings / bug classification check
     - Safety Mgt / Problem
     - A7 (first listed in `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__)
     - **OPEN**
     - –
     - no
   * - Action_19 when a safety anomaly is "managed"
     - Safety Mgt / Problem
     - A4 → A6 → A7 → A8
     - **OPEN** ("missed to discuss in audit Nr. 8")
     - –
     - no – 4th audit open

2.3 Findings from audit 8 (tracked in `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__, OPEN epic)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - ID / title (short)

     - Area
     - Status
     - Evidence
     - Confirmed
   * - Action_88 systematic identification of process improvement need
     - Process Mgt / Safety culture
     - closed in tracker
     - `process_description PR #872 <https://github.com/eclipse-score/process_description/pull/872>`__
     - no – management_5426 = *action*, confirmation in next audit (`process_description#899 <https://github.com/eclipse-score/process_description/issues/899>`__)
   * - Confirmation reviews tailoring (2-6.4.10.1–5), AoU to user
     - Safety Mgt
     - closed in tracker
     - `process_description PR #873 <https://github.com/eclipse-score/process_description/pull/873>`__, `score PR #3453 <https://github.com/eclipse-score/score/pull/3453>`__
     - no – R087 *Recommendation* (management_64101)
   * - Action_94 qualification methods for pre-existing SW components; rework LoLa safety plan
     - Safety Mgt (component qualification)
     - **OPEN**
     - –
     - no
   * - Action_95 module safety plan forbids development on qualified components
     - Safety Mgt
     - **OPEN**
     - –
     - no
   * - Action_96 version of qualified components documented
     - Safety Mgt
     - **OPEN**
     - –
     - no
   * - Action_97 configuration of qualified component documented
     - Safety Mgt
     - **OPEN**
     - –
     - no
   * - 8-12.4.3 tailoring (intended use unknown) + AoU
     - Safety Mgt
     - **OPEN**
     - –
     - no
   * - Action_90 verification report traces failed/skipped tests to bug tickets
     - Verification
     - **OPEN** (assigned, in implementation)
     - `score#2521 <https://github.com/eclipse-score/score/issues/2521>`__ open
     - no
   * - Action_91 Ferrocene qualification vs. S-CORE use cases
     - Tool Mgt
     - **OPEN**
     - –
     - no
   * - Action_92 automated tool usage check (version, tool list)
     - Tool Mgt
     - **OPEN**
     - `process_description PR #856 <https://github.com/eclipse-score/process_description/pull/856>`__ (requirement only)
     - no
   * - Action_93 ASIL/TCL classification of tools incl. tool chains (sphinx/sphinx-needs)
     - Tool Mgt
     - **OPEN**
     - –
     - no
   * - 8-11.4.9.1 / 8-11.4.9.2 validation of software tool
     - Tool Mgt
     - **audit not started**
     - –
     - no
   * - 6 exida recommendations not tracked in `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__: SW architectural design (6-7.4.14), SW unit design & impl. (6-8.4.5), attributes of safety reqs (8-6.4.2.2), change requests (8-8.4.2.2), tool evaluation by analysis (8-11.4.5.2), tool qualification (8-11.4.6.2)
     - Arch, Impl, Req, Change, Tool
     - **untracked** – exida: "required that the issue is fixed before the next audit"
     - std_req tags (``recommendation``) in `iso26262.rst <https://github.com/eclipse-score/process_description/blob/main/process/standards/iso26262/iso26262.rst>`__
     - no

Per-clause audit status on ``main`` (after `process_description PR #906 <https://github.com/eclipse-score/process_description/pull/906>`__), ``std_req__iso26262__*`` tags:

.. list-table::
   :header-rows: 1

   * - ISO 26262 part

     - ok
     - n/a
     - action
     - recommendation
     - open
     - untagged
   * - Part 2 management
     - 38
     - 31
     - 4 (5426, 5431, 5432, 5441)
     - 1 (64101)
     - 0
     - 0
   * - Part 4 system
     - 4
     - 5
     - 0
     - 0
     - 0
     - 0
   * - Part 6 software
     - 33
     - 10
     - 0
     - 2 (7414, 845)
     - 0
     - 5 (Annex C 4.1–4.5)
   * - Part 8 support
     - 42
     - 11
     - 8 (9433, 1142, 1143, 11441, 11442, 12422, 12424, 12425)
     - 4 (6422, 8422, 11452, 11462)
     - 2 (11491, 11492)
     - 3 (8451–8453)
   * - Part 9 analysis
     - –
     - –
     - –
     - –
     - –
     - 23 (no audit status)

No ``deviation`` (major finding) is open in any part.

2.4 Counts
^^^^^^^^^^

- Audits: **8** numbered exida audit meetings (1+2 combined in one report round; 3 and 5 interim), 5 report versions
  (V0/V1 2025, V2 Feb 2026, V3 May/Jul 2026, V4 Nov 2026). **0** security audits, **0** internal platform process audits.
- Numbered findings traced: Deviation_1–21, Action_1–97 (IDs 52, 62, 79 not found in any public ticket).

  - Closed in tracker: all Deviations (21) and ~70 Actions.
  - **Open: 13 items** – Action_19, 70, 89, 90, 91, 92, 93, 94, 95, 96, 97, plus 2-5.4.3.3/4, 8-12.4.3 tailoring, 8-11.4.9.1/2 (not started);
    plus 1 deferred A1/2 recommendation (ASIL inheritance) and 6 untracked A8 recommendations.
  - **Closed in tracker but open/partial in substance: 5** – Action_3 (tool evaluations, `score#3418 <https://github.com/eclipse-score/score/issues/3418>`__), Action_27 (Rust policies PR open),
    Action_82 (CI trigger PR unmerged), Action_83 (version check not implemented), Action_6/6-7.4.7 (reopened as Action_94–97).
  - Closed after A8 and awaiting confirmation: Action_63, Action_88, confirmation-review tailoring.

---

3. Per process area: v1.0 target vs. evidence of what is open

-------------------------------------------------------------

Targets from `score#2276 <https://github.com/eclipse-score/score/issues/2276>`__ (status v0.10 → target v1.0; TLC 2026-03-23: "Target v1.0: being certifiable").
Current rating = card colour in `process_description process/index.rst <https://github.com/eclipse-score/process_description/blob/main/process/index.rst>`__;
release note v2.3.0 (`process_description PR #901 <https://github.com/eclipse-score/process_description/pull/901>`__) lists ML3 achieved for the 9 areas marked ✔.

.. list-table::
   :header-rows: 1

   * - Process area

     - v0.10
     - Target v1.0
     - Current (index / RN v2.3.0)
     - Gap
     - Open evidence
   * - Platform Management
     - ML2
     - ML3
     - ML3 ✔
     - –
     - no ML3 epic found
   * - **Safety Management**
     - ML2
     - ML3
     - **ML2**
     - **yes**
     - Audit: Action_19, 70, 88 (confirmation), 89, 94–97, 8-12.4.3, 2-5.4.3.3/4; R087 Part 2: safety culture, anomalies, competence = Action; confirmation reviews = Recommendation. Epic `score#2465 <https://github.com/eclipse-score/score/issues/2465>`__ open (stkh/AoU inspection, formal reviews, tool evaluation/qualification), `score#2655 <https://github.com/eclipse-score/score/issues/2655>`__ platform DFA not valid, `score#3483 <https://github.com/eclipse-score/score/issues/3483>`__ stkh req review, `process_description#849 <https://github.com/eclipse-score/process_description/issues/849>`__. No Safety Mgt ML3 epic found.
   * - Security Management
     - ML1
     - ML1
     - ML1
     - met
     - ML2 epics open: `process_description#441 <https://github.com/eclipse-score/process_description/issues/441>`__ (+ #452, #543, #544); RN v2.3.0 known issue 3. No security audit (`score#2175 <https://github.com/eclipse-score/score/issues/2175>`__).
   * - Quality Management
     - ML2
     - ML3
     - ML3 ✔
     - –
     - `process_description#671 <https://github.com/eclipse-score/process_description/issues/671>`__ closed; but QMS report draft, platform process audit "Open"
   * - Change Management
     - ML2
     - ML3
     - ML3 ✔
     - –
     - `process_description#668 <https://github.com/eclipse-score/process_description/issues/668>`__ closed with 13 repo deployment items unticked; R087 *Change requests = Recommendation* (untracked)
   * - **Problem Resolution**
     - ML2
     - ML3
     - **ML2**
     - **yes**
     - Action_19, Action_89, 2-5.4.3.3/4 (std_req 5431/5432 = action). No Problem Resolution ML3 epic found.
   * - Release Management
     - ML2
     - ML3
     - ML3 ✔
     - –
     - `process_description#738 <https://github.com/eclipse-score/process_description/issues/738>`__ closed; `reference_integration#430 <https://github.com/eclipse-score/reference_integration/issues/430>`__ (release approval by project leads) and `score#3534 <https://github.com/eclipse-score/score/issues/3534>`__ open
   * - Process Management
     - ML2
     - ML3
     - ML3 ✔
     - –
     - `process_description#900 <https://github.com/eclipse-score/process_description/issues/900>`__ closed 2026-12-10; `process_description#896 <https://github.com/eclipse-score/process_description/issues/896>`__, `process_description#897 <https://github.com/eclipse-score/process_description/issues/897>`__ open; 5426 = action (Action_88 confirmation)
   * - Requirements Engineering
     - ML3
     - ML3
     - ML3 ✔
     - –
     - `process_description#664 <https://github.com/eclipse-score/process_description/issues/664>`__ closed; `process_description#838 <https://github.com/eclipse-score/process_description/issues/838>`__ (gd_req__req_suspicious) open; R087 *attributes of safety reqs = Recommendation*
   * - **Architecture Design**
     - ML2
     - ML3
     - **ML2**
     - **yes**
     - `score#3025 <https://github.com/eclipse-score/score/issues/3025>`__ open – removed from v0.10 epic, "stays ML2 … done after S-CORE 1.0" (2026-12-01); :need:`gd_req__arch_linkage_aou` not implemented; `score#3026 <https://github.com/eclipse-score/score/issues/3026>`__ open (platform arch review); `process_description#812 <https://github.com/eclipse-score/process_description/issues/812>`__; R087 SW arch = Recommendation
   * - **Implementation**
     - ML2
     - ML3
     - **ML2**
     - **yes**
     - `process_description#766 <https://github.com/eclipse-score/process_description/issues/766>`__ open – implementation inspection missing for persistency and baselibs; Rust policies PR open; R087 unit design & impl. = Recommendation
   * - **Verification**
     - ML2
     - ML3
     - **ML2**
     - **yes**
     - `process_description#707 <https://github.com/eclipse-score/process_description/issues/707>`__ open (4 of 5 DoD unticked); subs `process_description#505 <https://github.com/eclipse-score/process_description/issues/505>`__, `process_description#703 <https://github.com/eclipse-score/process_description/issues/703>`__, `process_description#428 <https://github.com/eclipse-score/process_description/issues/428>`__, `score#2521 <https://github.com/eclipse-score/score/issues/2521>`__ open; Action_90 (8-9.4.3.3 = action)
   * - Safety Analysis
     - ML3
     - ML3
     - ML3 ✔
     - –
     - `process_description#672 <https://github.com/eclipse-score/process_description/issues/672>`__ closed; `process_description#917 <https://github.com/eclipse-score/process_description/issues/917>`__ open; platform DFA not valid (`score#2655 <https://github.com/eclipse-score/score/issues/2655>`__)
   * - Security Analysis
     - ML1
     - ML1
     - ML1
     - met
     - `process_description#440 <https://github.com/eclipse-score/process_description/issues/440>`__ ML2 epic open
   * - Configuration Management
     - ML2
     - ML3
     - ML3 ✔
     - –
     - `process_description#736 <https://github.com/eclipse-score/process_description/issues/736>`__ closed; R087 ok
   * - **Tool Management**
     - ML2
     - ML3
     - **ML2**
     - **yes – highest risk**
     - `process_description#858 <https://github.com/eclipse-score/process_description/issues/858>`__ open (all 4 DoD unticked); `score#3418 <https://github.com/eclipse-score/score/issues/3418>`__ open (evaluations + TCL qualifications missing); `process_description#520 <https://github.com/eclipse-score/process_description/issues/520>`__ open; Action_3, 83, 91, 92, 93; 11.4.9 not started; RN v2.3.0: "major findings for Confidence in the use of software tools"
   * - Documentation Management
     - ML3
     - ML3
     - ML3 ✔
     - –
     - `process_description#670 <https://github.com/eclipse-score/process_description/issues/670>`__ closed with 2 DoD items unticked (checklist not used; gd_req__doc_attr_status unclear)

**Result: 6 of 15 ML3-target areas miss ML3 at v1.0** (Safety Mgt, Problem Resolution, Architecture, Implementation,
Verification, Tool Mgt). The epic carrying the v1.0 safety-audit target, `score#2276 <https://github.com/eclipse-score/score/issues/2276>`__, is open with all three DoD items unticked.
