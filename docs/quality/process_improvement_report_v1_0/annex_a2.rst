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

Annex A2 – Quality management, software verification, configuration management
==============================================================================

Audit workflow: :need:`wf__exe_pltprocess_audit`. Criteria: :need:`gd_chklst__review_checklist`
(process_description/process/process_areas/quality_management/guidance/quality_review_checklist.rst, rows QMP 192–260, CMP 276–304, SWV 378–406).

Baseline:

- score docs at upstream/main 65c1ba3 (2026-12-10); paths below are relative to ``score/docs/``.
- process_description at upstream/main 2d56850.
- reference_integration (RI): branches ``main`` (32826262ce), ``releases/1_0`` (56dfddd2af), ``release_candidate_1_0`` (b87e162a62),
  tag ``v1.0.0-pre`` (00205d1256, GitHub pre-release 2026-12-09), rendered docs https://eclipse-score.github.io/reference_integration/v1.0.0-pre/.
- GitHub state queried 2026-12-10 (read-only). GitHub Projects boards (orgs/eclipse-score/projects/7, /21) were **not** readable (token lacks ``read:project``); not evaluated.

Verdict counts: see summary at the end.

---

1 Quality Management plan (:need:`doc__platform_quality_plan`, platform_management_plan/quality_management.rst, status valid, version 2)
----------------------------------------------------------------------------------------------------------------------------------------

Related: :need:`doc__score_qms_report` (quality/qms_report.rst, **status draft**, version 1), :need:`doc__platform_quality_manager`
(platform_management_plan/role_assignment/platform_quality_manager.rst, valid).

.. list-table::
   :header-rows: 1

   * - Review Id

     - passed
     - Remarks with concrete evidence
     - Proposed finding
   * - QMP_00_01
     - yes
     - Purpose and quality-assurance approach quality_management.rst:27–36; standards table (ASPICE 4.0, ISO 26262:2018, ISO/SAE 21434:2021, ISO PAS 8926:2024) :56–77; scope :187–201 refers to :need:`doc__project_mgt_plan` (SEooC) and tailoring to the ASPICE 4.0 page; quantitative goals derive from :need:`stkh_req__safety__asil_b_support` :121–159. Editorial: ":ISO 262626:2018" typo at :70 (also qms_report.rst:62).
     - Correct the standard name "ISO 262626:2018" to "ISO 26262:2018" in quality_management.rst:70 and qms_report.rst:62.
   * - QMP_00_02
     - partly
     - Work product quality goals defined: quality_management.rst:162–185 (all WPs available and valid, templates/checklists used, plans up to date; target 100 %, no variation). Reachability/execution not shown: 4 of the platform management plans are still ``draft`` (index.rst :need:`doc__platform_mgt_plan`, problem_resolution.rst, release_management.rst, safety_management.rst), as are :need:`doc__stakeholder_requirements`, :need:`doc__score_platform_safety_manual`, :need:`doc__score_platform_dfa`; 106 rst files in score/docs carry ``:status: draft``. Issue `score#3043 <https://github.com/eclipse-score/score/issues/3043>`__ "Work products have to be available and valid" (quality label, opened 2026-06-30, no assignee, no milestone) still open. qms_report.rst rows for :need:`wp__platform_arch`, :need:`wp__platform_security_plan`, :need:`wp__platform_security_manual`, :need:`wp__sw_platform_sbom`, :need:`wp__platform_sw_release_note`, :need:`wp__process_impr_report`, :need:`wp__tool_verification_report`, :need:`wp__verification_platform_ver_report` show "-" (:313–355, :415–429).
     - The work product quality goal "100 % available and valid, no variation" is not met for v1.0 (platform management, problem resolution, release management and safety plans in draft; `score#3043 <https://github.com/eclipse-score/score/issues/3043>`__ open without owner).
   * - QMP_00_03
     - partly
     - Roles named: :need:`rl__quality_manager`, :need:`rl__project_lead` (quality_management.rst:41–43, :228–240), escalation roles :281–289, role needtable :214–223. QM role assigned to Markus Schu (masc2023), Volker Häussler (pandaedo), Philipp Ahmann (pahmann), platform_quality_manager.rst:29–35. Skill evidence "not published openly … checked in a dedicated review meeting" (:43–44); no record of that meeting found. Committer skill check "recorded/checked in the role assignment document" (quality_management.rst:239–240) – no committer training record exists in role_assignment/ (only QM, safety engineer, safety manager, security manager files).
     - The committer training check required by quality_management.rst:234–240 is not recorded in any role assignment document.
   * - QMP_01_01
     - partly
     - Metrics with target/variation/metric defined (quality_management.rst:109–159). Tracking: qms_report.rst:85–108 lists all six QA activities as "Open" (activity 5 "On the job, not explicitly documented yet"); §1.4 "Test coverage" is an empty template (:431–435). Issue tracking: only 4 issues ever carried the ``quality`` label in eclipse-score/score (#3043 open; #3049, #3265, #3271 closed); 0 issues carry ``quality``+``community:process``, which is the query qms_report.rst:446–447 uses for process improvement; label ``quality`` does not exist in process_description.
     - Quality metrics are defined but not tracked: the QMS report shows every quality activity as "Open" and the quality label is used on 4 issues in total.
   * - QMP_01_02
     - yes
     - Every quantitative goal (1–6) has target value and allowed variation, quality_management.rst:121–159; WP quality goals target 100 %/no variation :175–181. Goal 1 wording "has be done" (:124).
     - 
   * - QMP_01_03
     - partly
     - Reporting: "reported as defined in the platform management plan" (quality_management.rst:277), but project_management.rst defines no cadence or recipients for :need:`wp__qms_report` (no hit for qms_report/quality report). qms_report.rst:39–41 says it is updated at least with every platform release and approved by PL (quality_management.rst:42–43). For v1.0: qms_report is ``draft`` v1, content last changed 2026-12-01 (2ecfbb4a025, stakeholder rename) and 2026-10-08 (f5799964aab); the v1.0 release note (RI release_candidate_1_0 docs/s_core_v_1/releases/release_note_score_v1_0.rst) does not reference :need:`wp__qms_report`, although qms_report.rst:31–32 requires it. Open issue `score#3541 <https://github.com/eclipse-score/score/issues/3541>`__ (2026-11-27) "adapt the q-plan … QMS Report is up to date".
     - Quality reporting has no defined cadence or recipients in the PMP, and the v1.0 QMS report is a draft not referenced by the v1.0 release note.
   * - QMP_02_01
     - partly
     - Plan delegates schedule to GitHub issues/project management (quality_management.rst:254–255). Milestone v1.0 (score, due 2026-12-14, 32 open/16 closed) contains `score#2276 <https://github.com/eclipse-score/score/issues/2276>`__ "Safety Audit: S-Core v1.0" (assigned masc2023, PandaeDo; quality ML targets per process area) and #3418 "Tool Verification for S-CORE v1.0", but no issue for the platform process audit, feature conformance checks, WP reviews or the platform release verification/approval (:need:`wf__vy_ap_pltrelease`) required by table 3.2 (:83–106). Earlier cycle issues exist without milestone: `score#2141 <https://github.com/eclipse-score/score/issues/2141>`__ conformance checks, #2115 WP reviews, #2158 quality trainings (all closed 2025-11-14/2026-08-26, #2141/#2158 closed with "Closed for now. Can be reopened"). Project boards 7/21 not readable.
     - The QA activities of table 3.2 (process audit, conformance checks, WP reviews, release approval) are not planned as issues in milestone v1.0.
   * - QMP_03_01
     - partly
     - WP review approach: review via PR + checklists (quality_management.rst:183–185), release management requires WP reviews (:need:`wf__exe_wp_review`) documented in verification reports (release_management.rst:115–118). Execution: `score#2115 <https://github.com/eclipse-score/score/issues/2115>`__ "Execute Work Product Reviews" closed 2025-11-14, `process_description#564 <https://github.com/eclipse-score/process_description/issues/564>`__ "EPIC: Work Product Reviews" closed 2026-04-29 – neither links a review record; v1.0.0-pre platform verification report shows work products "68/180" found over expected (Verification Overview, "All features").
     - No record of the work product reviews (:need:`wf__exe_wp_review`) for v1.0 exists; the platform verification report shows 68 of 180 expected work products.
   * - QMP_03_02
     - partly
     - Process audit approach: table 3.2 row 1 and goal 1 point to :need:`wf__exe_pltprocess_audit` (quality_management.rst:89–91, :121–126); no description of who audits what, checklist use, or report location in the plan itself. Workflow output is :need:`wp__process_impr_report` (process_description quality_workflow.rst:45), which qms_report.rst:415–417 lists as "-". Execution evidence: PR `score#3348 <https://github.com/eclipse-score/score/issues/3348>`__ "Fix audit findings pmp qlm" (2026-10-19) and `process_description#835 <https://github.com/eclipse-score/process_description/issues/835>`__ show a previous plan audit; external exida audits tracked (`process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__ "Resolve #8 Audit Findings" open, no assignee/milestone).
     - The output of the platform process audit (:need:`wp__process_impr_report`) does not exist; the plan does not say where audit results are recorded.
   * - QMP_04_01
     - partly
     - Non-conformance handling stated only as goal 6 ("100 % of quality improvement, non-conformance issues are closed", quality_management.rst:154–159) and the ``quality`` label (:264); the plan does not reference the problem resolution plan (:need:`doc__platform_problem_resolution_plan`, itself draft) for non-conformances. Related issues: 4 ``quality`` issues in score (see QMP_01_01).
     - The plan defines no handling procedure for non-conformances beyond a label; link it to the problem resolution process.
   * - QMP_04_02
     - partly
     - Resolution target: goal 6, 100 % closed, no variation (quality_management.rst:154–159). Tracking evidence: `score#3043 <https://github.com/eclipse-score/score/issues/3043>`__ open since 2026-06-30 without assignee; `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__ open without assignee or milestone; 23 open process_description issues with "improv/finding/audit" in the title (e.g. `process_description#477 <https://github.com/eclipse-score/process_description/issues/477>`__, `#478 <https://github.com/eclipse-score/process_description/issues/478>`__ since 2025-12-19).
     - Non-conformance issues (`score#3043 <https://github.com/eclipse-score/score/issues/3043>`__, `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__) are open without owner or due date, contrary to goal 6.
   * - QMP_04_03
     - yes
     - Three-step escalation QM → PL → project lead circle → Eclipse Foundation, with example causes incl. conflicts with safety/security managers: quality_management.rst:279–289.
     - 
   * - QMP_04_04
     - partly
     - Mechanism: "Quality Manager is independent of the product delivery process", escalation to PL (quality_management.rst:41–43, :279–283), cross-company review (:50–51). Facts against independence: the three elected QMs author the audited plans – quality_management.rst: commits by Volker Häussler/PandaeDo (e.g. 4e8b93a7d77, f5799964aab, 511abb4db9f) and Markus Schu (32bcd2b7aa5); software_verification.rst: Philipp Ahmann (e.g. cbe0d93539d, 85fbccf2b83, 37bef00a1f1) and Volker Häussler (70ecbc589fc); config_management.rst: the last five commits by PandaeDo (444dc07c93c … d890236ab61, 2026-11-06 to 2026-12-03, incl. the release-branch naming rule); qms_report.rst largely by Volker Häussler. QMs also act as module approvers in the release check (check_release_approvals log run 48533751952: score_persistency "PandaeDo", score_crypto "masc2023, PandaeDo"). The plan does not state that a QM may not audit a plan they authored.
     - Independence is not ensured at person level: the QMs author the plans they audit and approve module releases; the plan should require that an audit is performed by a QM who did not author the audited work product.
   * - QMP_05_01
     - no
     - Planned as table 3.2 row 6 "Process monitoring / Process improvement – continuously" (quality_management.rst:104–106); qms_report status "Open" (:105–108). :need:`wp__process_impr_report` not available (qms_report.rst:415–417). The qms_report query for improvements (``quality`` + ``community:process``) returns 0 issues. Improvements are tracked in process_description instead (`process_description#801 <https://github.com/eclipse-score/process_description/issues/801>`__, `#608 <https://github.com/eclipse-score/process_description/issues/608>`__, `#869 <https://github.com/eclipse-score/process_description/issues/869>`__ open; #872, #796 closed) without milestone or due date.
     - Process improvement is not documented in the designated work product (:need:`wp__process_impr_report`) and not tracked with the label set the QMS report names.

Execution of table 3.2 (quality_management.rst:83–106) for v1.0:

.. list-table::
   :header-rows: 1

   * - #

     - Activity
     - Evidence
     - Status
   * - 1
     - Platform process audit
     - this audit (in progress); previous: `score#3348 <https://github.com/eclipse-score/score/issues/3348>`__, `process_description#835 <https://github.com/eclipse-score/process_description/issues/835>`__, `process_description#562 <https://github.com/eclipse-score/process_description/issues/562>`__
     - in progress, no :need:`wp__process_impr_report`
   * - 2
     - Feature process conformance checks
     - `score#2141 <https://github.com/eclipse-score/score/issues/2141>`__ closed 2026-08-26 "Closed for now"; nothing for v1.0 features
     - not evidenced for v1.0
   * - 3
     - Work product review
     - `score#2115 <https://github.com/eclipse-score/score/issues/2115>`__, `process_description#564 <https://github.com/eclipse-score/process_description/issues/564>`__ closed without records
     - not evidenced for v1.0
   * - 4
     - Platform release verification and approval
     - RI PR #565 (release_candidate_1_0 → releases/1_0) open; QM review by masc2023 only "COMMENTED" (2026-12-09, 2026-12-10); v0.10: PR #415 approved by PandaeDo among others
     - open
   * - 5
     - Process consulting / quality trainings
     - `score#2158 <https://github.com/eclipse-score/score/issues/2158>`__ closed "for now"; #710 epic closed; no attendance record
     - not evidenced
   * - 6
     - Process monitoring / improvement
     - see QMP_05_01
     - not evidenced

---

2 Software Verification plan (:need:`doc__verification_plan`, platform_management_plan/software_verification.rst, status valid, version 1)
------------------------------------------------------------------------------------------------------------------------------------------

Execution evidence: RI ``docs/verification_report/`` (platform report ``doc__platform_verification_report_latest``, :status: valid, :safety: QM, report_version v1.0) on ``releases/1_0`` (37 lines, no overview) and on ``release_candidate_1_0``/tag ``v1.0.0-pre`` (87 lines, adds ``doc__verification_overview``); rendered at .../v1.0.0-pre/verification_report/.

v1.0.0-pre figures (rendered pages):

- Verification Overview "All features": feature requirements 97 % valid, **1 % fully / 9 % partly** test-covered; component requirements 98 % valid, **13 % fully / 47 % partly**; line 91 %, branch 86 %; work products **68/180**.
- Coverage Analysis Summary (lines/functions/branches): baselibs 88.2/90.8/80.1, persistency 88.8/91.5/90.2, kyron 88.8/81.6/80.8, lifecycle 90.2/93.5/82.7, logging 89.9/88.2/82.9, time 88.8/90.2/82.3, **crypto 54.9/66.2/52.0** – every row marked "✅ pass". No coverage for communication, config_management, diagnostics.
- Unit Test Execution Summary: 0 failed; skipped baselibs 52, crypto 30, communication 6, lifecycle 3, logging 2.
- Module verification reports (baselibs, persistency, lifecycle, crypto checked): every "Static Code Analysis" section reads "No static analysis data available for this module" (baselibs 16/16 components, lifecycle 2/2, persistency 1/1, crypto 1/1); no section on compiler warnings; no deviation/justification text.
- GitHub release v1.0.0-pre assets: SBOMs, test report zip, binaries – no SARIF; SARIF was attached only to v0.5.0-beta.

.. list-table::
   :header-rows: 1

   * - Review Id

     - passed
     - Remarks with concrete evidence
     - Proposed finding
   * - SWV_00_01
     - yes
     - Objectives (7 items) software_verification.rst:44–59; scope and constraints :61–67; three verification levels and ISO 26262-6 cl. 9–11 tailoring note :121–150; consistent set of verifications in RI :152–184.
     - 
   * - SWV_00_02
     - partly
     - Methods table with level and QM/ASIL B applicability :263–307, tool-supported metadata :203–233, level by test path :237–261, optional methods :330–344. Followed only in part: inspection is required for ASIL B (:287–290) but the v1.0.0-pre overview shows 68/180 work products (requirements/architecture/implementation inspection, DFA, FMEA) present; static code analysis (:271–274) has no data in any module report checked.
     - Mandatory methods "inspection" and "static code analysis" are not evidenced in the v1.0.0-pre verification reports.
   * - SWV_00_03
     - partly
     - Derivation techniques table :350–377, QM rigor :385–390, optional techniques :392–397. Use is not visible: the platform and module reports show test links and fully/partly verification, not the ``DerivationTechnique`` distribution, so application per level cannot be checked; justification for non-use (note :381–383) not found.
     - The verification reports do not show which derivation techniques were applied, so the "applicable … must be used" rule (:381–383) cannot be verified.
   * - SWV_00_04
     - no
     - Criteria defined :399–449 (statement/branch 85 % QM, 100 % safety; requirement test coverage 100 %; executed/passed 100 %; no critical/high static findings; no compiler warnings), deviation rule :575–579, SARIF as release artifact :570–573. Reports (v1.0.0-pre): requirement coverage 1 %/13 % fully; line coverage 54.9–90.2 %, branch 52.0–90.2 % (below 100 % for ASIL B modules and crypto below the 85 % QM goal) yet all rows "✅ pass"; skipped tests 93 total without documented reasoning (:609–610); static analysis "No static analysis data available" in all checked module reports; no compiler-warning figure anywhere; no deviation rationale; no SARIF in release assets. qms_report.rst §1.4 test coverage empty (:431–435).
     - None of the quality criteria of software_verification.rst:405–448 is shown as met for v1.0, deviations carry no rationale, and the coverage summary marks values below the plan's goals as "pass".
   * - SWV_00_05
     - partly
     - Plan tools :726–767 (Bazel, GoogleTest, llvm-cov/llvm-profdata, ITF, Rust test); static analysis CodeQL/Clippy :536–561. Tool list score_tools/score_tools_evaluation_list.rst: gtest ``doc_tool__gtest``, ITF ``doc_tool__itf``, pytest, Bazel, clippy ``doc_tool__clippy``, llvm-cov (2a-6/2b-4) listed; **CodeQL (2a-4) version "T.B.D.", verification report "<link tbd>"** (:181–186); Ferrocene (5b-1, used for Rust coverage per plan :755) "<link tbd>" (:599–605); gcovr listed (2a-5) though plan moved to llvm-cov. Miri and clang-tidy are named in the v1.0 release note (line 149–150) but not in the verification plan. `score#3418 <https://github.com/eclipse-score/score/issues/3418>`__ "Tool Verification for S-CORE v1.0" open.
     - CodeQL and Ferrocene, used for v1.0 verification, have no tool verification report and no version in the tool list.
   * - SWV_00_06
     - partly
     - Setups GoogleTest/Rust/ITF :769–779; environment QNX/Linux on aarch64/x86_64 :782–800; **"The reference hardware is not yet decided."** :802 and placeholder section :804–809. RI runs further variants not described in the plan: workflows build_and_test_qnx, _linux, _linux_target, _ebclfsa, _autosd; v1.0.0-pre assets for EB aarch64 and Linux aarch64/x86_64.
     - Verification setups and variants for v1.0 (EB corbos Linux, AutoSD, QNX/Linux targets) and the reference hardware are not described in the verification plan.

---

3 Configuration Management plan (:need:`doc__config_mgt_plan`, platform_management_plan/config_management.rst, status valid, version 1)
---------------------------------------------------------------------------------------------------------------------------------------

.. list-table::
   :header-rows: 1

   * - Review Id

     - passed
     - Remarks with concrete evidence
     - Proposed finding
   * - CMP_00_01
     - yes
     - Purpose :27–31, ten objectives :34–48, configuration item definition referenced (:50).
     - 
   * - CMP_00_02
     - yes
     - CM in place in concept, development and maintenance (:59–63); all work products in GitHub with sphinx-needs ids (:66–85); evidence: score, process_description, RI all tagged and released from GitHub (score v0.7.x tags, process_description v2.3.x tags, RI v0.5.0-alpha … v1.0.0-pre). The lifecycle statement is one sentence and does not say what changes between phases.
     - 
   * - CMP_00_03
     - partly
     - Retrieval via GitHub history/blame and tags (:88–100). Gaps: "For release versioning rules check the respective section of release guideline" (:98) without a link; "For other artifacts: these are pulled into S-CORE integration repository by forking" (:100) is not what RI does (modules are referenced via Bazel registry/known_good). Followed: tags v0.7.0–v0.10.0 retrievable; v1.0.0-pre tag on release_candidate_1_0 (see CMP_00_04).
     - Retrieval of "other artifacts" (:100) does not describe the actual mechanism (Bazel registry, pinned versions) and the versioning reference (:98) has no target.
   * - CMP_00_04
     - no
     - Rule (:122–131, :150–155): from v1.0 release branches are ``release/<major>.<minor>``, older ones ``releases/v_<major>_<minor>``; baseline tag ``v<major>.<minor>.<patch>[-pre]`` created **on the release branch**. Practice in RI: release branch is ``releases/1_0`` (matches neither form); tag ``v1.0.0-pre`` (00205d1256) sits on ``release_candidate_1_0`` – compare: releases/1_0 is 7 commits behind it, i.e. the tag is not on the release branch; ``release_candidate_1_0`` has no ruleset (GET rules/branches → empty) while ``releases/1_0`` has deletion/non_fast_forward/linear_history/pull_request/status_checks. GitHub pre-release v1.0.0-pre published 2026-12-09 15:53 while release PR #565 (release_candidate_1_0 → releases/1_0) is open and ``check_release_approvals`` failed 4 times (runs 48272357323, 48276394595, 48287635664, 48533751952: all 14 modules + Testing, Infrastructure, Technical_Leads "No approvals"). The workflow fires only for ``startsWith(base.ref, 'releases/')`` (check_release_approvals.yml) – it would not run for the plan's ``release/1.0``. Plan line :140 names PL, the check requires "Technical_Leads" (antonkri, FScholPer, qor-lb). Earlier: v0.6.0 on ``release/v0_6`` (retracted). releases/1_0 is 0 ahead of main (:164–165 followed).
     - Release branch naming, tag location and the approval check contradict config_management.rst:124–154 for v1.0 (branch ``releases/1_0``, tag on unprotected ``release_candidate_1_0``, approval workflow bound to ``releases/``).
   * - CMP_00_05
     - partly
     - Backup/recovery delegated to the Eclipse Foundation (:171); long-term storage "additional measures are taken, see :need:`gd_req__config_workproducts_storage`" (:172), which requires every platform release stored permanently incl. used OSS tooling on project-owned servers (process_description configuration_process_req.rst:42–43). The plan names no measure, location or owner; no evidence of such storage found (GitHub release assets only: v1.0.0-pre 9 assets, v0.10.0 2, earlier 0–1). No reference to an Eclipse Foundation backup statement.
     - The long-term storage required by :need:`gd_req__config_workproducts_storage` is neither described nor evidenced.
   * - CMP_00_06
     - partly
     - Tooling: GitHub (versioning), sphinx-needs, Bazel as CI build tool (:195–209). Not named: GitHub Actions, which the plan itself relies on for approval control (``check_release_approvals``, :142–144), and the S-CORE Bazel registry used for module versions (:137).
     - GitHub Actions and the S-CORE Bazel registry, on which configuration control relies, are not listed as configuration management tools.

---

Summary of verdicts
-------------------

.. list-table::
   :header-rows: 1

   * - Area

     - yes
     - partly
     - no
     - n.a.
   * - QMP (14 rows)
     - 3 (00_01, 01_02, 04_03)
     - 10
     - 1 (05_01)
     - 0
   * - SWV (6 rows)
     - 1 (00_01)
     - 4
     - 1 (00_04)
     - 0
   * - CMP (6 rows)
     - 2 (00_01, 00_02)
     - 3
     - 1 (00_04)
     - 0
   * - **Total (26)**
     - **6**
     - **17**
     - **3**
     - **0**

Most important findings:

1. SWV_00_04: v1.0.0-pre reports meet none of the verification quality criteria (requirement coverage 1 %/13 % fully, crypto line coverage 54.9 %, no static analysis data, no compiler-warning figures, 93 skipped tests, no deviation rationale) while the coverage summary shows "pass".
2. CMP_00_04: release branch ``releases/1_0``, tag ``v1.0.0-pre`` on the unprotected ``release_candidate_1_0``, published before any release approval; the approval workflow only matches ``releases/``, not the plan's ``release/<major>.<minor>``.
3. QMP_04_04: the QMs author the plans under audit (config_management.rst last 5 commits, quality_management.rst, software_verification.rst) and approve module releases.
4. QMP table 3.2 execution: no v1.0 evidence for conformance checks, WP reviews, trainings, improvement report; QMS report draft and not referenced by the v1.0 release note.
