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

Process Improvement Report S-CORE v1.0.0
========================================

.. document:: Process Improvement Report S-CORE v1.0.0
   :id: doc__score_process_impr_report_v1_0_0
   :status: valid
   :version: 1
   :safety: ASIL_B
   :security: YES
   :realizes: wp__process_impr_report[version==1]
   :tags:

Work product: :need:`wp__process_impr_report`, output of the platform process audit :need:`wf__exe_pltprocess_audit`
(process_description 2.3.1). Target location: ``score/docs/quality/``, listed in the :need:`wp__qms_report` under "Lists of all
reports".

Result in brief
---------------

- ``v1.0.0`` was approved in `reference_integration PR #565 <https://github.com/eclipse-score/reference_integration/pull/565>`__ by the Project Leads and a Quality Manager and published on
  2026-12-15, "approved with known quality deviations". The evidence does not support the confirmations that this
  approval stands for (release_management.rst:150–159): the platform quality activities for v1.0 were not performed
  (I-01), 7 of 15 platform plans are draft (I-02), the verification criteria are not met (I-03), and of 112 planned
  component inspections and safety analyses 16 are valid (I-21). The release note names none of the findings.
- None of the four Preview modules meets Preview as the release management plan defines it (release_management.rst:64–75)
  together with its release verification (:150–159): Baselibs lacks 5 of its 55 planned work products, and in all four
  most work products present are draft or template (section 3.3). The maturity rests on DR-003-Strat, which is still
  proposed, and nobody checks it (I-18).
- 24 findings; the improvements are planned in the score milestones v1.01 to v1.05 (section 5). A process-conforming
  next official release needs the priority A improvements, or each open one listed as a known deviation per module
  in its release note, and the release verification and approval performed.
- The report rests on samples and is not a complete audit (section 1).

1. Method, assumptions and involved persons

-------------------------------------------

- **Method:** delta platform process audit per quality goal 1 of the :need:`wp__qms_plan` ("Delta audit allowed to achieve
  100%"), with the checklists below; inspection of the plans and their execution evidence; samples of 8 tool
  verification reports, 8 problem reports and 8 change requests (annex A4) and of the 14 pull requests changing the
  plans, quality, safety and tool documents since v0.10.0 (annex A6); recount of the component work products and the
  quality criteria of all integrated modules from the published documentation of ``v1.0.0`` (annex A7).
- **Quality plan:** :need:`doc__platform_quality_plan` version 2 (score 65c1ba3), quality goals 1–6.
- **Workflows and process requirements** of the audited process areas in process_description 2d56850.
- **Checklists:**

  - ``gd_chklst__qlm_platform_process_audit``, proposed in `process_description PR #919 <https://github.com/eclipse-score/process_description/pull/919>`__ and not yet part of the process
    description, to structure the ratings of section 3; each rating rests on the plan or process requirement cited;
  - :need:`gd_chklst__review_checklist` for the plans: general rows PMP_00_00–05 on all 19 platform management plan
    documents (15 plans, 4 role assignments), rows PJP, QMP, CMP, RMP and SWV, and the checklists it delegates to: :need:`gd_chklst__safety_plan`,
    :need:`gd_chklst__security_plan` (module_template 5f75bbc0), :need:`gd_chklst__tool_cr_review`,
    :need:`gd_chklst__problem_cr_review`, :need:`gd_chklst__change_cr_review` (annex A1–A4).

- **Evidence sources:** plan content with file and line at the baseline commits; issues, milestones, pull requests,
  releases, tags, rulesets and workflow runs on GitHub in eclipse-score/score, process_description,
  reference_integration and the module repositories; the :need:`wp__qms_report`; the verification reports of v1.0.0-pre and v1.0.0.
- **Baseline:**

  - release: reference_integration ``v1.0.0`` (5b94fd01b, protected ``releases/1_0``, `reference_integration PR #565 <https://github.com/eclipse-score/reference_integration/pull/565>`__),
    published 2026-12-15; pre-release ``v1.0.0-pre``, published 2026-12-14;
  - platform documentation in the release: score 0.8.0 (f6eda5f, 2026-12-11); the plans were audited at score
    65c1ba3 (2026-12-10), which it contains. Plan file and line references are to score ``main`` at 50a224ac5b4
    (2026-12-15), the plans in force when ``v1.0.0`` was approved; from 65c1ba3 to it, only release_management.rst and
    glossary.rst (`score PR #3580 <https://github.com/eclipse-score/score/pull/3580>`__) and the platform DFA (`score PR #3545 <https://github.com/eclipse-score/score/pull/3545>`__) changed;
  - modules at the versions of ``known_good.json`` of ``v1.0.0`` (annex A7 section 1); process description 2.3.1 in the
    release, the process requirements read at process_description 2d56850 (2026-12-10, released as 2.3.2). The
    11 commits between them change security analysis, security management and release management; where a rating
    depends on them, annex A3 says so (security tailoring).

- **Previous reports checked:**

  - No previous ``wp__platform_process_audit_report`` exists; this is the first internal platform process audit. A plan
    review was done in October 2026 (`score PR #3348 <https://github.com/eclipse-score/score/pull/3348>`__).
  - External audits: exida ISO 26262 functional safety audits #1–#8, the last on 2026-11-04 to 06, summary report
    R087 V4R0 (published with process_description v2.3.0, `process_description PR #901 <https://github.com/eclipse-score/process_description/pull/901>`__). The delta starts from its
    baseline. Details in annex A5.

- **Involved persons:** Volker Häussler as Quality Manager (author). He is also a nominated Safety Manager and
  Security Manager and gave the input of these roles (``:supported_by:`` of :need:`wf__exe_pltprocess_audit`). He authored
  parts of the audited documents (config_management.rst, quality_management.rst, parts of safety_management.rst, the
  FDR templates, the release types in release_management.rst) and three of the pull requests sampled in annex A6
  (`score PR #3443 <https://github.com/eclipse-score/score/pull/3443>`__, `#3516 <https://github.com/eclipse-score/score/pull/3516>`__, `#3580 <https://github.com/eclipse-score/score/pull/3580>`__), and approved `score PR #3545 <https://github.com/eclipse-score/score/pull/3545>`__ as Safety Engineer.
- **Assumptions and limitations:**

  - This is not a complete audit. It checks the plans, the samples of annexes A4 and A6 and the evidence published for
    ``v1.0.0``; the process areas listed as not audited in section 2 and module-internal processes are not covered. A
    topic without a finding is therefore not confirmed as conforming.
  - GitHub Projects boards could not be read (no ``read:project`` access); planning evidence comes from milestones and
    issues only.
  - Annexes A1–A6 read the module repositories at their state of 2026-12-10; annex A7 reads the versions pinned in
    ``v1.0.0``.
  - Work product counts are recounted from ``needs.json`` (annex A7 section 2). Requirement test coverage, line and
    branch coverage and static analysis figures are taken from the generated reports of ``v1.0.0`` and not recounted.
  - PPA_01_01 and PPA_01_02 are rated on the pull requests of annex A6 and the samples of annex A4; areas without a
    pull request in that period are not rated for them.
  - Rating scale: F fulfilled, P partly fulfilled, N not fulfilled, n.a. not applicable; "–" not rated.

2. Scope

--------

- **Audited process areas (platform level):** project management, quality management, configuration management,
  release management, verification, safety management, security management (with vulnerability management), tool
  management, problem resolution, change management; documentation management by a brief observation only.
- **Not audited, with reason:**

  - requirements engineering, architecture design, safety analysis, security analysis, implementation: their work
    products are made per feature and module; they are covered by the process conformance checks per feature
    release (`score#3593 <https://github.com/eclipse-score/score/issues/3593>`__). Their open items are listed in annex A5,
    section 3.
  - process management: the process description itself is input to this audit, not audited process execution.
  - module-internal processes beyond the sampled items; product content.

- **Modules:** all modules integrated in ``v1.0.0`` for work products and quality criteria (annex A7); module-internal
  processes beyond that and product content are not in scope.

3. Where we stand at v1.0.0

---------------------------

3.1 Quality goals of the :need:`wp__qms_plan`
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Check

     - Goal
     - Rating
     - Evidence / remarks
     - Finding
   * - PPA_02_01
     - 1 Platform process audit per release
     - P
     - This delta audit, performed after ``v1.0.0`` was published, so the release approval could not rest on it; it is not a complete audit (section 1).
     - I-01
   * - PPA_02_01
     - 2 Conformance check per feature release
     - N
     - No conformance check performed for v1.0 (A2 QMP_02_01). Under the variation of `score PR #3589 <https://github.com/eclipse-score/score/pull/3589>`__ (merged 2026-12-15, after the release), the Preview modules baselibs, persistency, lifecycle and logging need one.
     - I-01, I-17
   * - PPA_02_01
     - 3 Quality-assured work products
     - N
     - Verification criteria not met (A2 SWV_00_04); plan documents, safety work products and tool verification reports draft (A1 PMP_00_05, A3, A4); no deviation stated in a release note.
     - I-02, I-03, I-04, I-05
   * - PPA_02_01
     - 4 Quality-assured releases
     - N
     - v1.0.0-pre is a pre-release, which needs no approval (release_management.rst:106–108). v1.0.0 was approved in `reference_integration PR #565 <https://github.com/eclipse-score/reference_integration/pull/565>`__ by the Project Leads and a Quality Manager (masc2023) and published on 2026-12-15, with the statement "approved with known quality deviations". The confirmations the approval stands for (release_management.rst:150–159: process conformance check in the :need:`wp__qms_report`, work product reviews passed, no work product draft) are not supported by the evidence (I-01 to I-05).
     - I-01, I-18
   * - PPA_02_01
     - 5 Trained committers
     - –
     - Not checked; quality activity 5 is "on the job, not explicitly documented yet" in the :need:`wp__qms_report`.
     - –
   * - PPA_02_01
     - 6 Non-conformances closed
     - N
     - `score#3043 <https://github.com/eclipse-score/score/issues/3043>`__ and `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__ open without owner or due date (A2 QMP_04_02).
     - I-02, I-07
   * - PPA_02_02
     - Quality activities in cadence
     - N
     - Platform process audit, conformance checks and work product reviews for v1.0 neither planned nor performed (A2 QMP_02_01, QMP_03_01); process improvement not documented (A2 QMP_05_01).
     - I-01

3.2 Process execution per process area
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Ratings of ``gd_chklst__qlm_platform_process_audit`` section PPA_01: 01 workflows performed by the responsible role,
02 results approved by the approving role, 03 process requirements met, 04 work products available and valid,
05 reviews and inspections performed, 06 deviations argued and approved.

.. list-table::
   :header-rows: 1

   * - Process area

     - 01
     - 02
     - 03
     - 04
     - 05
     - 06
     - Evidence (annex)
     - Findings
   * - Project management
     - F
     - F
     - P
     - P
     - –
     - –
     - Plan maintenance by and approved by the roles (A6: `score PR #3533 <https://github.com/eclipse-score/score/pull/3533>`__, `#3559 <https://github.com/eclipse-score/score/pull/3559>`__); plan changes without issue (A1 PMP_00_02, `score PR #3533 <https://github.com/eclipse-score/score/pull/3533>`__); plan valid but outdated, index and glossary draft (A1 PMP_00_01, PMP_00_05, PJP rows)
     - I-02, I-14, I-15
   * - Quality management
     - N
     - F
     - P
     - N
     - N
     - –
     - Plan change approved by the Project Lead (A6: `score PR #3525 <https://github.com/eclipse-score/score/pull/3525>`__); quality activities of table 3.2 not performed (A2 QMP_02_01); QMS report draft, process improvement report missing (A2 QMP_01_03, QMP_05_01); no work product review record (A2 QMP_03_01)
     - I-01, I-17
   * - Configuration management
     - N
     - P
     - N
     - P
     - –
     - –
     - Plan changes without the Project Lead as responsible role (A6: `score PR #3443 <https://github.com/eclipse-score/score/pull/3443>`__, `#3546 <https://github.com/eclipse-score/score/pull/3546>`__); release approval check failed before the tag (A2 CMP_00_04); branch name and tag location against the plan (A2 CMP_00_04); long-term storage not evidenced (A2 CMP_00_05); merge gate does not require the CI checks (I-19)
     - I-06, I-19, I-20
   * - Release management
     - P
     - N
     - P
     - N
     - –
     - –
     - Release plan changed without the Project Lead's approval in 2 of 3 (A6: `score PR #3443 <https://github.com/eclipse-score/score/pull/3443>`__, `#3580 <https://github.com/eclipse-score/score/pull/3580>`__); release notes incomplete against the template (A1 RMP_00_01); plan draft and against the TLC decision (A1 PMP_00_01, PMP_00_05); module maturity without decided basis (I-18)
     - I-02, I-08, I-18, I-20
   * - Verification
     - F
     - F
     - N
     - P
     - P
     - N
     - Plan change by a committer, approved by the Project Lead (A6: `score PR #3137 <https://github.com/eclipse-score/score/pull/3137>`__); criteria not met and reported as pass (A2 SWV_00_04); derivation techniques and setups not shown (A2 SWV_00_03, SWV_00_06); of 112 planned component inspections and safety analyses 88 present, 16 valid (A7 section 2); no deviation rationale (A2 SWV_00_04)
     - I-03, I-21, I-23
   * - Safety management
     - F
     - F
     - P
     - N
     - N
     - P
     - Plan and DFA changes by and approved by the roles (A6: `score PR #3453 <https://github.com/eclipse-score/score/pull/3453>`__, `#3545 <https://github.com/eclipse-score/score/pull/3545>`__); safety plan checklist 4 F / 7 P (A3 section 1); plan, safety manual, DFA and FDR reports draft (A3 F-S5, F-S10); FDRs not performed (A3 F-S3); tailoring stated, "Deviations" empty (A3)
     - I-04, I-07
   * - Security management
     - –
     - –
     - N
     - N
     - n.a.
     - N
     - Security plan checklist 3 F / 5 P / 6 N (A3 section 2); security and vulnerability plans draft (A1 PMP_00_05); formal security review tailored out (A3 section 4); tailoring contradictory (security_management.rst:227 vs :307)
     - I-02, I-12, I-13
   * - Tool management
     - F
     - N
     - N
     - N
     - –
     - –
     - Reports created and approved by committers (A6: `score PR #3451 <https://github.com/eclipse-score/score/pull/3451>`__, `#3547 <https://github.com/eclipse-score/score/pull/3547>`__), but 0 of 13 approved by Safety and Security Manager and released (A4 TM-2); TCL LOW tools not qualified, no version check (A4 TM-1, TM-2); 6 tools without report (A4 TM-4)
     - I-05
   * - Problem resolution
     - N
     - –
     - P
     - N
     - –
     - –
     - Relevance never confirmed by Safety or Security Manager (A4 PR-3); template fields missing (A4 PR-2); plan draft (A4 PR-1)
     - I-02, I-10
   * - Change management
     - P
     - N
     - P
     - P
     - –
     - –
     - Plan change without the Project Lead (A6: `score PR #3437 <https://github.com/eclipse-score/score/pull/3437>`__); accept/reject not documented (A4 CM-3); `score PR #3554 <https://github.com/eclipse-score/score/pull/3554>`__ merged before the decision on `score#3552 <https://github.com/eclipse-score/score/issues/3552>`__ (A4 CM-3); impact analysis missing in 5 of 8 (A4 CM-2); component CR not implementable (A4 CM-1)
     - I-11
   * - Software development (plan only)
     - F
     - P
     - –
     - –
     - –
     - –
     - Development plan changed without the Project Lead's approval in 1 of 2 (A6: `score PR #3516 <https://github.com/eclipse-score/score/pull/3516>`__, `#3521 <https://github.com/eclipse-score/score/pull/3521>`__)
     - I-20
   * - Documentation management
     - –
     - –
     - –
     - F
     - –
     - –
     - Brief observation only: plan valid (A1 PMP_00_05, A4 section 5.1)
     - –

3.3 Modules
^^^^^^^^^^^

Maturity as stated in the ``mod`` need; work products planned in the module safety plan (annex A7 section 2);
requirement test coverage from the verification overview. Preview requires all process artifacts present
(release_management.rst:64–75); the release verification excludes work products in draft or template state (:150–159).

.. list-table::
   :header-rows: 1

   * - Module

     - Maturity
     - Work products planned / present / valid
     - Feature / component requirements fully tested
     - Line / branch coverage
     - Meets its maturity
   * - Baselibs
     - preview
     - 55 / 50 / 14
     - 0 % / 3 %
     - 72–100 % / 71–100 % per component
     - no (I-21, I-22)
   * - Persistency
     - preview
     - 5 / 5 / 2
     - 3 % / 24 %
     - 95 % / 90 %
     - no (I-21)
   * - Lifecycle
     - preview
     - 10 / 10 / 0
     - 4 % / 36 %
     - 88–96 % / 81–94 %
     - no (I-21)
   * - Logging
     - preview
     - 4 / 4 / 0
     - 3 % / 28 % (feature Log and Trace)
     - 90 % / 83 %
     - no (I-21)
   * - Kyron
     - experimental
     - 6 / 6 / 0
     - 0 % / 0 %
     - 87–96 % / 77–91 %
     - yes
   * - Crypto
     - experimental
     - 5 / 5 / 0
     - 0 % / 0 %
     - no data
     - yes
   * - Time
     - experimental
     - 18 / 8 / 0 (no plan)
     - 0 % / 0 %
     - no data
     - yes
   * - Diagnostics
     - experimental
     - 9 / 0 / 0 (no plan)
     - 0 % / 0 %
     - no data
     - yes
   * - Communication, Configuration Management
     - not stated
     - not in the build
     - –
     - no data
     - – (I-24)

3.4 Quality criteria of the verification plan
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

None of the criteria of software_verification.rst:399–449 is met or evaluated for v1.0.0 (I-03, annex A7 section 3).

3.5 Non-conformances
^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Check

     - Rating
     - Evidence / remarks
     - Finding
   * - PPA_03_01 non-conformances recorded with responsible and milestone
     - P
     - Recorded in `score#3043 <https://github.com/eclipse-score/score/issues/3043>`__ and `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__, both without owner or milestone; only 4 issues ever carried the ``quality`` label (A2 QMP_01_01, QMP_04_02).
     - I-02, I-07
   * - PPA_03_02 escalation
     - P
     - :need:`doc__platform_quality_plan` defines three escalation steps (Project Lead, Project Lead Circle, Eclipse Foundation) "if needed", without a trigger for non-conformances not resolved in time; the non-conformances carry no milestone (I-02), so "in time" is undefined. No escalation is recorded in score, process_description or reference_integration issues since 2026-06-01. The release with known quality deviations was decided by the Project Leads' approval of `reference_integration PR #565 <https://github.com/eclipse-score/reference_integration/pull/565>`__, not recorded as an escalation.
     - I-02
   * - PPA_03_03 open non-conformances in the release note
     - P
     - ``release_note_score_v1_0.rst`` at ``v1.0.0`` states that the release "is approved with known quality deviations" and that safety packages are not completed, but names none of the open non-conformances and links neither them nor a :need:`wp__qms_report` (I-01). The exida actions are referenced through the process description release note v2.3.0.
     - I-01
   * - PPA_03_04 improvements planned and validated
     - N
     - No :need:`wp__process_impr_report`; the query of the QMS report for improvements returns no issue (A2 QMP_05_01).
     - I-01

3.6 Previous findings
^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Check

     - Rating
     - Evidence / remarks
     - Finding
   * - PPA_04_01 findings of the previous platform process audit report
     - n.a.
     - No previous report.
     - –
   * - PPA_04_02 findings of external audits
     - P
     - exida R087 V4R0: no deviation open; 13 actions open in `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__; 6 recommendations not tracked; 5 findings closed in the tracker but open in substance; the safety plan links the closed `process_description#518 <https://github.com/eclipse-score/process_description/issues/518>`__ (A5).
     - I-07

4. Findings

-----------

.. list-table::
   :header-rows: 1

   * - ID

     - Finding (evidence in annex)
     - Affected process / work product
     - Cause
     - Repository
     - Issue
   * - I-01
     - Quality activities of QMS plan table 3.2 not planned or performed for v1.0. No milestone issues; :need:`wp__qms_report` draft, all activities "Open", not referenced by the release note. (A2 QMP_02_01, 03_01, 05_01)
     - Quality management: :need:`wp__qms_report`, quality activities 1–4
     - The quality activities are not planned as issues in the release milestones, so nobody is assigned to them.
     - score
     - `score#3592 <https://github.com/eclipse-score/score/issues/3592>`__, `#3593 <https://github.com/eclipse-score/score/issues/3593>`__, `#3594 <https://github.com/eclipse-score/score/issues/3594>`__, `#3595 <https://github.com/eclipse-score/score/issues/3595>`__; QMS report: `score#3541 <https://github.com/eclipse-score/score/issues/3541>`__
   * - I-02
     - 7 platform plan documents draft: index, safety, security, vulnerability, problem resolution, release management, glossary. `score#3043 <https://github.com/eclipse-score/score/issues/3043>`__ open without owner (A1 PMP_00_05)
     - Platform management: :need:`wp__platform_mgmt` (7 plan documents)
     - Bringing the plans to valid is tracked in one issue without owner (`score#3043 <https://github.com/eclipse-score/score/issues/3043>`__).
     - score
     - `score#3043 <https://github.com/eclipse-score/score/issues/3043>`__
   * - I-03
     - Verification quality criteria not met and not evaluated against the plan targets (A7 section 3): no ASIL B component reaches 100 % line and branch coverage; no coverage data for Time, Crypto, Diagnostics, Communication and Configuration Management; requirement test coverage 1 % of feature and 14 % of component requirements fully; high static analysis findings in 12 of 21 measured entries; no compiler-warning figures; no deviation rationale. At v1.0.0-pre the coverage summary rated values below the target as pass (A2 SWV_00_04)
     - Verification: :need:`wp__verification_platform_ver_report`, module verification reports
     - The verification report rates criteria as pass without comparing them with the plan targets.
     - score, reference_integration, module repositories
     - `score#3597 <https://github.com/eclipse-score/score/issues/3597>`__
   * - I-04
     - Safety: the three FDRs not performed (templates, no reviewer); in v1.0.0 (score 0.8.0) the platform DFA is the template, its content was merged after the release (`score PR #3545 <https://github.com/eclipse-score/score/pull/3545>`__) and is not finished (6 of 12 entries with a mitigation not yet sufficient, which the process allows with an open mitigation issue); "Deviations" section empty; safety manual draft although `score#2715 <https://github.com/eclipse-score/score/issues/2715>`__ is closed (A3 F-S3, F-S5, F-S10)
     - Safety management: FDRs, :need:`doc__score_platform_dfa`, safety plan, safety manual
     - The formal reviews are not planned; the pool of safety managers has authored the plan, so no independent reviewer is named.
     - score
     - `score#2465 <https://github.com/eclipse-score/score/issues/2465>`__, `score#2655 <https://github.com/eclipse-score/score/issues/2655>`__
   * - I-05
     - Tools: 0 of 13 tool verification reports released; TCL LOW tools not qualified; report versions differ from the versions used (docs-as-code 8.1.2 vs 10.0.0, Bazel 8.3.0 vs 8.8.2); security evaluation TBD in 12 reports; Ferrocene/Rust without a report; `score#3418 <https://github.com/eclipse-score/score/issues/3418>`__ unassigned (A4 TM-1..4)
     - Tool management: :need:`wp__tool_verification_report`
     - The tool verification epic `score#3418 <https://github.com/eclipse-score/score/issues/3418>`__ has no assignee; no check compares the report version with the used version.
     - score
     - `score#3418 <https://github.com/eclipse-score/score/issues/3418>`__
   * - I-06
     - Release configuration: ``v1.0.0-pre`` is tagged on the unprotected ``release_candidate_1_0``, 43 commits ahead of the release branch, although config_management.rst:154 places tags on the release branch; ``v1.0.0`` is on ``releases/1_0`` as required. Branch ``releases/1_0`` (protected) contradicts config_management.rst:124–127 (``release/<major>.<minor>``); the approval workflow matches only ``releases/``. Publishing the pre-release without approval conforms since release_management.rst:106–108 (`score PR #3580 <https://github.com/eclipse-score/score/pull/3580>`__) (A2 CMP_00_04)
     - Configuration management: release branch and baseline tag in reference_integration
     - The release branch and the approval workflow in reference_integration were not aligned after the plan rule was set on 2026-12-03.
     - reference_integration
     - `reference_integration#590 <https://github.com/eclipse-score/reference_integration/issues/590>`__
   * - I-07
     - Previous audit: 13 open actions (`process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__); 6 exida recommendations untracked; 5 findings reopened in substance; safety plan links the closed `process_description#518 <https://github.com/eclipse-score/process_description/issues/518>`__ (A5)
     - Safety management: external audit findings (exida R087)
     - Not every item of the exida report R087 V4R0 was transferred into the tracking issue.
     - process_description
     - `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__
   * - I-08
     - Release management plan contradicts the TLC decision of 2026-11-23 on platform versioning (`score#3534 <https://github.com/eclipse-score/score/issues/3534>`__; release_management.rst:128 required the same major version until `score PR #3596 <https://github.com/eclipse-score/score/pull/3596>`__, merged 2026-12-15 after the release). Release notes incomplete against the template (v0.10, v0.8, v0.5-beta, v0.6). Several modules have no template-based release note (A1 PMP_00_01, RMP_00_01)
     - Release management: :need:`doc__platform_release_management_plan`
     - The plan was not updated after the Technical Lead Circle decision of 2026-11-23.
     - score
     - `score#3534 <https://github.com/eclipse-score/score/issues/3534>`__ (closed by `score PR #3596 <https://github.com/eclipse-score/score/pull/3596>`__)
   * - I-10
     - Problem resolution: the Bug template lacks fields of :need:`gd_temp__problem_template` (stakeholder, detection version, safety-closure rationale, escalation). Safety/security relevance is never confirmed by the Safety/Security Manager in the sample (A4 PR-2, PR-3)
     - Problem resolution: problem report template and handling
     - The issue template is not derived from :need:`gd_temp__problem_template`; the plan has no confirmation step for the managers.
     - score
     - `score#3598 <https://github.com/eclipse-score/score/issues/3598>`__
   * - I-11
     - Change management: component CR type not implementable (no issue type or labels); impact analysis missing in 5 of 8 CRs; accept/reject missing in 5 of 8; CRs closed without closure conditions; `score PR #3554 <https://github.com/eclipse-score/score/pull/3554>`__ merged before the decision on `score#3552 <https://github.com/eclipse-score/score/issues/3552>`__ (A4 CM-1..4)
     - Change management: change requests
     - No issue type or labels implement the component change request; the decision is not a required field.
     - score
     - `score#3599 <https://github.com/eclipse-score/score/issues/3599>`__
   * - I-12
     - Security plan: tailoring list incomplete and contradictory (security_management.rst:227 vs :307); no security analysis WP; no responsible per activity; placeholders. `score PR #3512 <https://github.com/eclipse-score/score/pull/3512>`__ (open) resolves part of this (A3 SecMP)
     - Security management: :need:`doc__score_platform_security_plan`
     - The security plan update (`score PR #3512 <https://github.com/eclipse-score/score/pull/3512>`__) is not merged.
     - score
     - `score PR #3512 <https://github.com/eclipse-score/score/pull/3512>`__
   * - I-13
     - GitHub private vulnerability reporting is disabled on score and reference_integration, although the vulnerability management plan (:115, :422) and the organisation's SECURITY.md offer it as a reporting channel
     - Security management: vulnerability reporting channel
     - The plan and SECURITY.md name a channel that the repository settings do not enable.
     - score, reference_integration
     - `score#3600 <https://github.com/eclipse-score/score/issues/3600>`__
   * - I-14
     - Project management plan outdated: dead minutes, template and backlog links; teams missing; release cadence 6 vs 8–9 weeks; no metrics or reports although the QMS plan refers to them; Project Lead holders not documented (A1 PJP_00_05, PJP_01_01, PJP_04_01)
     - Project management: :need:`doc__project_mgt_plan`
     - The plan is not maintained with the organisation changes.
     - score
     - `score#3601 <https://github.com/eclipse-score/score/issues/3601>`__
   * - I-15
     - Planning hygiene: plan changes without an issue (`score PRs #3437 <https://github.com/eclipse-score/score/pull/3437>`__, `#3443 <https://github.com/eclipse-score/score/pull/3443>`__, `#3419 <https://github.com/eclipse-score/score/pull/3419>`__, `#3137 <https://github.com/eclipse-score/score/pull/3137>`__, `#3533 <https://github.com/eclipse-score/score/pull/3533>`__; 10 of the 14 pull requests of annex A6); open issues in closed milestones (`score#2467 <https://github.com/eclipse-score/score/issues/2467>`__, `score#3418 <https://github.com/eclipse-score/score/issues/3418>`__); stale issues (`score#3043 <https://github.com/eclipse-score/score/issues/3043>`__, `score#2640 <https://github.com/eclipse-score/score/issues/2640>`__); four v1.0 issues without assignee (A1 PMP_00_02/03/04); milestone v1.0 closed while `score#3592 <https://github.com/eclipse-score/score/issues/3592>`__ to `score#3595 <https://github.com/eclipse-score/score/issues/3595>`__ are open
     - Project management: planning of plan changes, milestones
     - The rule that every pull request is linked to an issue is not checked.
     - score
     - `score#3602 <https://github.com/eclipse-score/score/issues/3602>`__
   * - I-16
     - Inconsistencies: safety plan "no QMS implemented" (:199) vs security plan "implemented" (:133); :need:`doc__platform_security_plan` reference (:316); process description maturity "ML 1-2" (safety_management.rst:364); release guide step numbering; orphaned release-plan drawing
     - Several plan documents (editorial)
     - Editorial errors not caught in review.
     - score
     - `score PR #3605 <https://github.com/eclipse-score/score/pull/3605>`__ (ML 1-2 cell open)
   * - I-17
     - Release with incomplete evidence: the QMS plan (valid) allows "Feature is released as experimental" as variation of quality goals 2–4, and goal 2 applies to "stable feature releases" (quality_management.rst:127–147; copied in qms_report.rst:129–146). "Stable" is not defined, and "experimental" now names the lowest module maturity of DR-003-Strat (`score PR #3577 <https://github.com/eclipse-score/score/pull/3577>`__) as well as the feature-flag prefix (feature_flags.rst:170). The release management plan requires verification and approval of every official release of every maturity (release_management.rst:77–79, `score PR #3580 <https://github.com/eclipse-score/score/pull/3580>`__). Which quality goals bind a module of maturity Experimental or Preview in an official release is therefore not determined
     - Quality management: :need:`doc__platform_quality_plan` goals 2–4, :need:`doc__score_qms_report`
     - The release types were changed (`score PR #3577 <https://github.com/eclipse-score/score/pull/3577>`__, `#3580 <https://github.com/eclipse-score/score/pull/3580>`__) without adapting the quality goals.
     - score
     - `score#3590 <https://github.com/eclipse-score/score/issues/3590>`__ (closed by `score PR #3589 <https://github.com/eclipse-score/score/pull/3589>`__)
   * - I-18
     - Module maturity: DR-003-Strat is ``:status: proposed`` (version 2), yet the release management plan uses it as the definition of maturity (release_management.rst:64–75). Its open points are unresolved: who assigns and checks a module's maturity, the criteria between minor and major deviation, downgrading. Modules declare the level themselves in their ``mod`` need; the reference_integration release-note generator derives a level of its own (`reference_integration PR #574 <https://github.com/eclipse-score/reference_integration/pull/574>`__, open). No module in v1.0 has the level Release; whether the four Preview modules (baselibs, persistency, lifecycle, logging) provide all mandated artifacts, as Preview requires, was not checked by anybody (A2). In v1.0.0 the maturity "preview" of Baselibs and Persistency is set by reference_integration patches, not by the modules, and the platform release note states the maturity of no module (A7 section 1)
     - Release management: module maturity (DR-003-Strat)
     - DR-003-Strat is still proposed; its governance open points are not decided.
     - score, reference_integration
     - `score#3535 <https://github.com/eclipse-score/score/issues/3535>`__ (comment)
   * - I-19
     - Merge gate: the ruleset of score ``main`` requires only the status check ``eclipsefdn/eca`` and does not require the branch to be up to date. The common PR checks, the documentation build and the commit-message check do not gate the merge. `score PR #3333 <https://github.com/eclipse-score/score/pull/3333>`__ was merged on 2026-12-14 on checks of 2026-11-24, before the copyright check was extended to Markdown (`score PR #3532 <https://github.com/eclipse-score/score/pull/3532>`__); every later PR failed it (fixed by `score PR #3591 <https://github.com/eclipse-score/score/pull/3591>`__). `score#3308 <https://github.com/eclipse-score/score/issues/3308>`__ is the same class of defect. The plans state otherwise: "Only valid work products can be merged … script based checks are implemented" (quality_management.rst:185), "strict branch protection requirements" (vulnerability_management.rst:135). Guidance exists (`cicd-workflows PR #295 <https://github.com/eclipse-score/cicd-workflows/pull/295>`__), `cicd-workflows#220 <https://github.com/eclipse-score/cicd-workflows/issues/220>`__ is open
     - Configuration management: merge gate of score ``main``
     - The ruleset requires only the ECA check and no up-to-date branch.
     - score, cicd-workflows
     - `cicd-workflows#220 <https://github.com/eclipse-score/cicd-workflows/issues/220>`__
   * - I-20
     - Approving role not enforced: CODEOWNERS of ``docs/platform_management_plan/`` and ``docs/quality/`` name the Quality and Safety Managers, but no Project Lead, although the workflows for the quality, safety, security, verification, development and release plans require the Project Lead's approval. The ruleset requires a code owner approval per matched CODEOWNERS line, and any one owner of a line suffices; required reviewers per file pattern (``required_reviewers``) are not used. A Project Lead's approval on these plans is therefore neither counted as code owner approval nor required. 3 of 14 sampled pull requests were merged without the approving role (`score PR #3443 <https://github.com/eclipse-score/score/pull/3443>`__ and `#3580 <https://github.com/eclipse-score/score/pull/3580>`__ release plan, #3516 development plan); in 4 the responsible Project Lead took no part (A6). The CODEOWNERS file also has an unknown owner (``@sunildevda``, line 21, GitHub ``codeowners/errors``)
     - Release management, platform management: approvals of plan changes
     - The approving role of a workflow is implemented by the code owner review (process_description score_review_concept.rst:108, :128; the generated "Approver" of a document is the last code owner reviewing, documentation_management.rst:62). CODEOWNERS are set per directory and were not derived from the approving roles; the last change (e8c6bbab9a7, 2026-11-12) moved other paths to the Project Leads but not the plans. No record of a decision to deviate was found.
     - score
     - `score#3603 <https://github.com/eclipse-score/score/issues/3603>`__
   * - I-21
     - Component work products present but not completed (A7 section 2): of 112 planned inspections and safety analyses 88 exist and 16 are valid. Preview modules: Baselibs 14 of 55 valid (vajson none), Persistency 2 of 5 (requirements inspection invalid), Lifecycle 0 of 10, Logging 0 of 4
     - Verification and safety analysis: component inspections, DFA, FMEA
     - Inspection and analysis documents are created from the templates but not completed; nothing ties the maturity or the release to their status.
     - module repositories
     - per-document issues in the module repositories, e.g. `baselibs#1130 <https://github.com/eclipse-score/baselibs/issues/1130>`__; `persistency#321 <https://github.com/eclipse-score/persistency/issues/321>`__
   * - I-22
     - Module safety plans: Baselibs tailoring differs between module safety plan, safety manual and component safety classes, with no rationale for hash, scope_exit, json_wrapper, containers_rust and memory; the SafeCpp implementation inspection links the architecture inspection; Crypto has one unfilled component set for 4 components; Time (ASIL B components) and Diagnostics have no module safety plan in the integrated version (A7 section 2)
     - Safety management: :need:`wp__module_safety_plan` of the modules
     - The tailoring is stated in the plan, the manual and the needs separately, and no check compares them.
     - baselibs, crypto, time, diagnostics
     - 
   * - I-23
     - The verification overview of the platform verification report counts component work products incorrectly (A7 section 2): it expects five per component regardless of tailoring and safety class, matches documents by the component title instead of ``belongs_to``, and counts draft and invalid documents; it showed Persistency 0/5 and Lifecycle 10/10 where 5 exist and 0 are valid. Coverage is shown green from 85 % for all components, while the verification plan requires 100 % for safety-related ones
     - Verification: ``doc__verification_overview`` (docs-as-code ``verification_overview``)
     - The overview was introduced without the tailoring and the targets of the verification plan as input.
     - docs-as-code, reference_integration
     - 
   * - I-24
     - Communication 0.7.0 and Configuration Management 0.3.8 are integrated modules of the release note, but the reference integration build has no ``mod`` need, components or module verification report for them; their features show requirements only (A7 section 1)
     - Release management: platform verification evidence of integrated modules
     - The documentation of the two modules is not included in the reference integration build.
     - communication, config_management, reference_integration
     - 
   * - I-25
     - Safety analysis process: step 10 of :need:`gd_guidl__safety_analysis` asks for a mitigation issue for every insufficient mitigation, while :need:`gd_req__saf_attr_mitigation_issue` asks for one only when a new mitigation is needed; :need:`gd_req__saf_attr_mitigated_by` does not define "not yet implemented" (A3, re-check of F-S5)
     - Process description: safety analysis process requirements and guideline
     - Guideline and process requirement were written separately.
     - process_description
     - 

5. Improvements

---------------

Priority A is needed for a process-conforming next official release, B within v1.x, C is an improvement. Effort: S ≤
4 h, M ≤ 16 h, L > 16 h. Milestones of score: v1.01 2027-01-25, v1.02 2027-02-08, v1.03 2027-02-22,
v1.04 2027-03-08, v1.05 2027-03-22. The approval of this report by the Project Lead is the commitment; the
person committing per improvement is entered in its issue.

.. list-table::
   :header-rows: 1

   * - ID

     - Improvement and goal
     - Prio
     - Effort
     - Milestone
     - Commitment (role)
     - Effectiveness measure
   * - I-01
     - Plan conformance checks, WP reviews and release approval as issues in each release milestone. Update the QMS report per release and reference it in the release note
     - A
     - M
     - v1.01
     - Quality Manager
     - Each release milestone contains the QA issues; the QMS report is valid at release
   * - I-08
     - Apply :need:`gd_temp__rel_plat_rel_note` / :need:`gd_temp__rel_mod_rel_note` to v1.0 and all modules
     - A
     - L
     - v1.01
     - Project Lead
     - v1.0 platform and module release notes complete against the template
   * - I-13
     - Enable it, or remove it from plan and SECURITY.md
     - B
     - S
     - v1.01
     - Security Manager
     - Channel in plan = channel enabled
   * - I-15
     - Link each plan change to an issue; close or move issues when a milestone is closed
     - C
     - S
     - v1.01
     - Project Lead
     - No open issue in a closed milestone
   * - I-16
     - Correct them
     - C
     - S
     - v1.01
     - Document authors
     - –
   * - I-17
     - Apply the variation of goals 2–4 by module maturity (`score PR #3589 <https://github.com/eclipse-score/score/pull/3589>`__) in the QMS report
     - A
     - S
     - v1.01
     - Quality Manager
     - QMS plan, release management plan and QMS report use one rule; the QMS report evaluates goals 2–4 per module
   * - I-18
     - Decide DR-003-Strat; define who confirms the maturity and when (for example in the module release approval), and the minor/major criteria
     - A
     - M
     - v1.01
     - Project Lead
     - Every module in the platform release note has a maturity that a named role confirmed against the criteria
   * - I-19
     - Make the CI checks required and validate against the latest ``main`` before merge (merge queue or up-to-date rule)
     - B
     - S
     - v1.01
     - Infrastructure & Tooling Community
     - A PR cannot be merged with failed or outdated checks
   * - I-20
     - Derive the CODEOWNERS line of each plan document from the approving role of its workflow (Project Lead for the quality, safety, security, verification, development and release plans), and require that role with required reviewers per file pattern in the ruleset where a second, qualified approval must also stay required; correct the unknown owner in line 21
     - B
     - S
     - v1.01
     - Project Lead
     - Sampled plan changes carry the approval of the workflow's approving role
   * - I-23
     - Count against the component sets of the module safety plan and the safety class; require ``belongs_to`` on component work product documents; show present and valid separately; colour coverage by the targets of the verification plan
     - B
     - L
     - v1.01
     - Infrastructure & Tooling Community
     - The overview equals a recount from ``needs.json``
   * - I-02
     - Bring the plans to valid, or record them as known deviation in the release note
     - A
     - L
     - v1.02
     - Project Lead
     - No draft plan at release tag
   * - I-06
     - Rename the release branch to the plan's ``release/<major>.<minor>`` and align the approval workflow, as intended when the rule was set; tag on the protected release branch
     - B
     - S
     - v1.02
     - Infrastructure & Tooling Community + Project Lead
     - Every release tag reachable from the protected release branch of its minor version
   * - I-21
     - Complete and approve the inspections and safety analyses, first those of the Preview modules (Persistency 3, Logging 4, Lifecycle 10, Baselibs 41), then the Experimental ones
     - A
     - L
     - v1.02
     - Committers of the modules; Safety Manager for DFA and FMEA
     - Every work product in the safety plan of a Preview or Release module is valid at the release tag
   * - I-22
     - Align plan, safety manual and component safety classes in Baselibs with a rationale for each component without a set; correct the SafeCpp link; fill the Crypto sets per component; create the module safety plan of Time and decide on Diagnostics
     - A
     - L
     - v1.02
     - Safety Manager
     - For every integrated module, the component sets of the safety plan match its components and safety manual
   * - I-04
     - Perform the FDRs with an independent reviewer, finish the platform DFA, record the deviations, release the plan and the manual
     - A
     - L
     - v1.03
     - Safety Manager
     - FDR reports valid; deviations listed; safety package WPs valid
   * - I-07
     - Track every R087 item in `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__; correct the audit link; close before the next exida audit
     - A
     - L
     - v1.03
     - Safety Manager
     - `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__ complete and closed with evidence
   * - I-10
     - Align the issue template; add a manager confirmation step
     - B
     - M
     - v1.03
     - Safety Manager + Security Manager
     - Sampled problem reports carry a relevance decision
   * - I-11
     - Provide issue type and labels; make impact analysis and decision mandatory fields; check closure conditions
     - B
     - M
     - v1.03
     - Project Lead (change management)
     - Sampled CRs carry impact analysis and decision before implementation
   * - I-05
     - Assign `score#3418 <https://github.com/eclipse-score/score/issues/3418>`__; qualify TCL LOW tools or record the deviation; add a version-match check (:need:`gd_req__tool_version_check`)
     - A
     - L
     - v1.04
     - Safety Manager + Security Manager (:need:`wf__tool_approve_tool_verification_report`)
     - Every used tool has a released report matching the used version
   * - I-12
     - Complete `score PR #3512 <https://github.com/eclipse-score/score/pull/3512>`__; add the missing items
     - B
     - M
     - v1.04
     - Security Manager
     - Security plan checklist without "no"
   * - I-14
     - Update the plan; define progress metrics and reports; document the role holders
     - B
     - M
     - v1.04
     - Project Lead
     - PJP rows "yes" in the next audit
   * - I-24
     - Include the documentation of Communication and Configuration Management in the reference integration build, or state in the release note that they are integrated without verification evidence
     - B
     - M
     - v1.04
     - Project Lead
     - Every module of the release note has a ``mod`` need and a verification report in the build
   * - I-03
     - Report every criterion with target, actual value and pass/fail against the target, for every integrated module; record the deviation rationale for an official release (software_verification.rst:575–579)
     - A
     - L
     - v1.05
     - Testing Community / committers
     - Verification report shows every criterion with target, actual and rationale
   * - I-25
     - Align the guideline step with :need:`gd_req__saf_attr_mitigation_issue`; define "implemented" in :need:`gd_req__saf_attr_mitigated_by`
     - C
     - S
     - v1.05
     - Process community
     - One reading of when a mitigation issue is needed

Annex
-----

.. toctree::
   :maxdepth: 1

   process_improvement_report_v1_0_0/annex_a1
   process_improvement_report_v1_0_0/annex_a2
   process_improvement_report_v1_0_0/annex_a3
   process_improvement_report_v1_0_0/annex_a4
   process_improvement_report_v1_0_0/annex_a5
   process_improvement_report_v1_0_0/annex_a6
   process_improvement_report_v1_0_0/annex_a7
