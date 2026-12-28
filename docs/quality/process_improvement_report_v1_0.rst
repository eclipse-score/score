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

Process Improvement Report S-CORE v1.0
======================================

.. document:: Process Improvement Report S-CORE v1.0
   :id: doc__score_process_impr_report_v1_0
   :status: valid
   :version: 1
   :safety: ASIL_B
   :security: YES
   :realizes: wp__process_impr_report[version==1]
   :tags:

Work product :need:`wp__process_impr_report`, output of the platform process audit :need:`wf__exe_pltprocess_audit`.

Result in brief
---------------

- ``v1.0.0`` was approved in `reference_integration PR #565 <https://github.com/eclipse-score/reference_integration/pull/565>`__ and published on 2026-12-15 "with known quality
  deviations". The evidence does not support the confirmations this approval stands for
  (release_management.rst:150–159): the quality activities were not performed (I-01), 7 of 15 platform plans are
  draft (I-02), the verification criteria are not met (I-03), and 16 of 112 planned component inspections and safety
  analyses are valid (I-21). The release note names none of the findings.
- None of the four Preview modules meets Preview (I-21); the maturity has no decided basis and no check (I-18).
- 25 findings, improvements planned in the score milestones v1.01 to v1.05 (section 5). A process-conforming next
  official release needs each finding resolved or listed as a known deviation in the release note of the module, and
  the release verification and approval performed.
- The audit rests on samples and is not complete (section 1).

1. Method and baseline

----------------------

- **Method:** delta platform process audit, as quality goal 1 of the :need:`wp__qms_plan` allows. Checklists:
  ``gd_chklst__qlm_platform_process_audit``, proposed in `process_description PR #919 <https://github.com/eclipse-score/process_description/pull/919>`__ and not yet part of the process
  description, structures section 3, and each rating rests on the plan or process requirement cited;
  :need:`gd_chklst__review_checklist` with the checklists it delegates to, for the 15 plans and 4 role assignments of the
  platform management plan (annexes A1–A4). Samples: 8 tool verification reports, 8 problem reports, 8 change
  requests (A4); the 14 pull requests changing plans, quality, safety and tool documents since v0.10.0 (A6). Recount
  of the component work products and quality criteria of all integrated modules (A7).
- **Baseline:**

  - release ``v1.0.0`` of reference_integration (5b94fd01b, 2026-12-15) and pre-release ``v1.0.0-pre`` (2026-12-14);
    modules at the versions of its ``known_good.json`` (A7 section 1);
  - plans audited at score 65c1ba3 (2026-12-10), contained in score 0.8.0 of the release. File and line references
    are to score ``main`` at 50a224ac5b4 (2026-12-15), the plans in force when ``v1.0.0`` was approved; in between, only
    release_management.rst and glossary.rst (`score PR #3580 <https://github.com/eclipse-score/score/pull/3580>`__) and the platform DFA (`score PR #3545 <https://github.com/eclipse-score/score/pull/3545>`__) changed;
  - process description 2.3.1 in the release, read at 2d56850 (2.3.2); where the difference matters (security
    tailoring), annex A3 says so.

- **Previous audits:** no previous internal platform process audit; a plan review in October 2026 (`score PR #3348 <https://github.com/eclipse-score/score/pull/3348>`__);
  exida functional safety audits #1–#8, summary report R087 V4R0 (`process_description PR #901 <https://github.com/eclipse-score/process_description/pull/901>`__), the baseline of this
  delta (A5).
- **Involved persons:** Volker Häussler, Quality Manager, author; as nominated Safety Manager and Security Manager he
  also gave the input of these roles. He authored parts of the audited plans (configuration, quality, parts of safety
  management, FDR templates, release types) and three sampled pull requests (`score PR #3443 <https://github.com/eclipse-score/score/pull/3443>`__, `#3516 <https://github.com/eclipse-score/score/pull/3516>`__, `#3580 <https://github.com/eclipse-score/score/pull/3580>`__), and
  approved `score PR #3545 <https://github.com/eclipse-score/score/pull/3545>`__ as Safety Engineer.
- **Limitations:** a topic without a finding is not confirmed as conforming. GitHub Projects boards could not be read;
  planning evidence comes from milestones and issues. Annexes A1–A6 read the repositories on 2026-12-10, A7 the
  versions pinned in ``v1.0.0``. Coverage and static analysis figures are taken from the generated reports, not
  recounted. Workflow roles and approvals (section 3.2, columns 01 and 02) are rated only where the samples of A4
  and A6 contain a pull request.
- **Ratings:** F fulfilled, P partly fulfilled, N not fulfilled, n.a. not applicable, – not rated.

2. Scope

--------

- **Audited:** at platform level project, quality, configuration, release, safety, security (with vulnerability),
  tool and change management, verification and problem resolution; documentation management by a brief observation.
  For all integrated modules: work products and verification quality criteria.
- **Not audited:** requirements engineering, architecture design, safety and security analysis and implementation,
  whose work products are made per feature and module and are checked by the process conformance checks per feature
  release (`score#3593 <https://github.com/eclipse-score/score/issues/3593>`__); process management, since the process description is input to this audit; module-internal
  processes and product content.

3. Ratings

----------

3.1 Quality goals of the :need:`wp__qms_plan`
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Goal

     - Rating
     - Findings
   * - 1 Platform process audit per release
     - P: this audit, performed after the release and not complete
     - I-01
   * - 2 Conformance check per feature release
     - N
     - I-01, I-17
   * - 3 Quality-assured work products
     - N
     - I-02, I-03, I-04, I-05, I-21
   * - 4 Quality-assured releases
     - N
     - I-01, I-18
   * - 5 Trained committers
     - –: training is "on the job, not explicitly documented yet" (:need:`wp__qms_report`)
     - –
   * - 6 Non-conformances closed
     - N
     - I-02, I-07

3.2 Process areas
^^^^^^^^^^^^^^^^^

Columns of ``gd_chklst__qlm_platform_process_audit`` PPA_01: 01 workflows performed by the responsible role,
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
     - Basis
     - Findings
   * - Project management
     - F
     - F
     - P
     - P
     - –
     - –
     - A1, A6
     - I-02, I-14, I-15
   * - Quality management
     - N
     - F
     - P
     - N
     - N
     - –
     - A2, A6
     - I-01, I-17
   * - Configuration management
     - N
     - P
     - N
     - P
     - –
     - –
     - A2 CMP_00_03 to 06, A6
     - I-06, I-19, I-20, I-26
   * - Release management
     - P
     - N
     - P
     - N
     - –
     - –
     - A1 RMP_00_01, A6, A7
     - I-02, I-08, I-18, I-20, I-24
   * - Verification
     - F
     - F
     - N
     - P
     - P
     - N
     - A2 SWV_00_03 to 06, A6, A7
     - I-03, I-21, I-23
   * - Safety management
     - F
     - F
     - P
     - N
     - N
     - P
     - A3 section 1, A6
     - I-04, I-07, I-22
   * - Security management
     - –
     - –
     - N
     - N
     - n.a.
     - N
     - A3 sections 2 and 4
     - I-02, I-12, I-13
   * - Tool management
     - F
     - N
     - N
     - N
     - –
     - –
     - A4 TM-1 to 4, A6
     - I-05
   * - Problem resolution
     - N
     - –
     - P
     - N
     - –
     - –
     - A4 PR-1 to 3
     - I-02, I-10
   * - Change management
     - P
     - N
     - P
     - P
     - –
     - –
     - A4 CM-1 to 4, A6
     - I-11
   * - Software development (plan only)
     - F
     - P
     - –
     - –
     - –
     - –
     - A6
     - I-20
   * - Documentation management
     - –
     - –
     - –
     - F
     - –
     - –
     - A1 PMP_00_05
     - –

3.3 Non-conformances and previous findings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Check

     - Rating
     - Findings
   * - PPA_03_01 recorded with responsible and milestone
     - P
     - I-02, I-07
   * - PPA_03_02 escalation
     - P: the quality plan defines escalation steps "if needed", without a trigger for a non-conformance not resolved in time; none is recorded since 2026-06-01
     - I-02
   * - PPA_03_03 open non-conformances in the release note
     - P
     - I-01
   * - PPA_03_04 improvements planned and validated
     - N
     - I-01
   * - PPA_04_02 findings of external audits
     - P
     - I-07

4. Findings

-----------

.. list-table::
   :header-rows: 1

   * - ID

     - Finding (evidence)
     - Affected process / work product
     - Cause
     - Issue
   * - I-01
     - Quality activities 1–4 of the QMS plan neither planned nor performed for v1.0; :need:`wp__qms_report` draft, all activities "Open"; the release note references neither it nor any open non-conformance; committer skill check not recorded (A2 QMP_00_03, QMP_02_01, QMP_03_01, QMP_05_01)
     - Quality management: quality activities, :need:`wp__qms_report`
     - The quality activities are not planned as issues in the release milestones, so nobody is assigned to them.
     - `score#3609 <https://github.com/eclipse-score/score/issues/3609>`__; `score#3592 <https://github.com/eclipse-score/score/issues/3592>`__ to `score#3595 <https://github.com/eclipse-score/score/issues/3595>`__; `score#3541 <https://github.com/eclipse-score/score/issues/3541>`__
   * - I-02
     - 7 of 15 platform plans draft: index, safety, security, vulnerability, problem resolution, release management, glossary (A1 PMP_00_05)
     - Platform management: :need:`wp__platform_mgmt`
     - Bringing the plans to valid is tracked in one issue without owner.
     - `score#3043 <https://github.com/eclipse-score/score/issues/3043>`__
   * - I-03
     - Verification quality criteria not met and not evaluated against the plan targets: no ASIL B component reaches 100 % line and branch coverage; no coverage data for Time, Crypto, Diagnostics, Communication, Configuration Management; 1 % of feature and 14 % of component requirements fully tested; high static analysis findings in 12 of 21 entries; no compiler-warning figures; no deviation rationale; inspection, static code analysis, derivation techniques and setups not evidenced (A2 SWV_00_02, SWV_00_03, SWV_00_06; A7 section 3)
     - Verification: platform and module verification reports
     - The reports rate criteria as pass without comparing them with the plan targets (A2 SWV_00_04).
     - `score#3597 <https://github.com/eclipse-score/score/issues/3597>`__
   * - I-04
     - The three FDRs not performed (templates, no reviewer); the platform DFA in the release is the template, its content merged after the release (`score PR #3545 <https://github.com/eclipse-score/score/pull/3545>`__) and not finished, as the process allows with an open mitigation issue; "Deviations" empty; safety manual draft although `score#2715 <https://github.com/eclipse-score/score/issues/2715>`__ is closed; further plan and manual items in A3 (A3 F-S1 to F-S5, F-S7 to F-S11, F-S14)
     - Safety management: FDRs, :need:`doc__score_platform_dfa`, safety plan, safety manual
     - The formal reviews are not planned; all safety managers authored the plan, so no independent reviewer is named.
     - `score#2465 <https://github.com/eclipse-score/score/issues/2465>`__, `score#2655 <https://github.com/eclipse-score/score/issues/2655>`__
   * - I-05
     - 0 of 13 tool verification reports released; TCL LOW tools not qualified; report versions differ from the versions used (docs-as-code 8.1.2 vs 10.0.0, Bazel 8.3.0 vs 8.8.2); security evaluation TBD in 12; Ferrocene/Rust without a report (A4 TM-1 to 4, minor items in section 7)
     - Tool management: :need:`wp__tool_verification_report`
     - The tool verification epic has no assignee; no check compares report and used version.
     - `score#3418 <https://github.com/eclipse-score/score/issues/3418>`__
   * - I-06
     - ``v1.0.0-pre`` is tagged on the unprotected ``release_candidate_1_0``, 43 commits ahead of the release branch, although tags belong on the release branch (config_management.rst:154); the branch ``releases/1_0`` does not follow ``release/<major>.<minor>`` (:124–127), and the approval workflow matches only ``releases/`` (A2 CMP_00_04)
     - Configuration management: release branch and tag in reference_integration
     - Branch and approval workflow were not aligned after the plan rule was set on 2026-12-03.
     - `reference_integration#590 <https://github.com/eclipse-score/reference_integration/issues/590>`__
   * - I-07
     - 13 actions of R087 open; 6 recommendations untracked; 5 findings closed in the tracker but open in substance; the safety plan links the closed `process_description#518 <https://github.com/eclipse-score/process_description/issues/518>`__ (A5)
     - Safety management: external audit findings
     - Not every item of R087 V4R0 was transferred into the tracking issue.
     - `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__
   * - I-08
     - Release notes incomplete against the template (v0.10, v0.8, v0.5-beta, v0.6); several modules without a template-based release note. Until `score PR #3596 <https://github.com/eclipse-score/score/pull/3596>`__ (after the release) the plan contradicted the TLC decision of 2026-11-23 on platform versioning (A1 PMP_00_01, RMP_00_01)
     - Release management: platform and module release notes, :need:`doc__platform_release_management_plan`
     - The plan was not updated after the TLC decision; the templates are not applied.
     - `score#3610 <https://github.com/eclipse-score/score/issues/3610>`__; `score#3534 <https://github.com/eclipse-score/score/issues/3534>`__
   * - I-10
     - The Bug template lacks fields of :need:`gd_temp__problem_template` (stakeholder, detection version, safety-closure rationale, escalation); safety and security relevance never confirmed by the managers in the sample (A4 PR-2, PR-3, minor items in section 7)
     - Problem resolution: problem reports
     - The template is not derived from :need:`gd_temp__problem_template`; the plan has no confirmation step.
     - `score#3598 <https://github.com/eclipse-score/score/issues/3598>`__
   * - I-11
     - Component change request not implementable (no issue type or labels); impact analysis and accept/reject missing in 5 of 8; closure conditions not checked; `score PR #3554 <https://github.com/eclipse-score/score/pull/3554>`__ merged before the decision on `score#3552 <https://github.com/eclipse-score/score/issues/3552>`__ (A4 CM-1 to 4, minor items in section 7; A1 PMP_00_00 change_management.rst)
     - Change management: change requests
     - Impact analysis and decision are not required fields.
     - `score#3599 <https://github.com/eclipse-score/score/issues/3599>`__
   * - I-12
     - Security plan: tailoring incomplete and contradictory (security_management.rst:227 vs :307); no security analysis work product; no responsible per activity; placeholders (A3 section 2)
     - Security management: :need:`doc__score_platform_security_plan`
     - The plan update (`score PR #3512 <https://github.com/eclipse-score/score/pull/3512>`__) is not merged.
     - `score PR #3512 <https://github.com/eclipse-score/score/pull/3512>`__
   * - I-13
     - Private vulnerability reporting disabled on score and reference_integration, although the vulnerability management plan (:115, :422) and SECURITY.md offer it
     - Security management: reporting channel
     - Plan and repository settings were not compared.
     - `score#3600 <https://github.com/eclipse-score/score/issues/3600>`__
   * - I-14
     - Project management plan outdated: dead minutes, template and backlog links; teams missing; release cadence 6 vs 8–9 weeks; no metrics or reports; Project Lead holders not documented (A1 PJP_00_05, PJP_01_01, PJP_04_01)
     - Project management: :need:`doc__project_mgt_plan`
     - The plan is not maintained with organisation changes.
     - `score#3601 <https://github.com/eclipse-score/score/issues/3601>`__
   * - I-15
     - 10 of 14 sampled plan changes without an issue; open issues in closed milestones (`score#2467 <https://github.com/eclipse-score/score/issues/2467>`__, `score#3418 <https://github.com/eclipse-score/score/issues/3418>`__); stale issues (`score#3043 <https://github.com/eclipse-score/score/issues/3043>`__, `score#2640 <https://github.com/eclipse-score/score/issues/2640>`__); milestone v1.0 closed with `score#3592 <https://github.com/eclipse-score/score/issues/3592>`__ to `score#3595 <https://github.com/eclipse-score/score/issues/3595>`__ open (A1 PMP_00_02 to 04, A6)
     - Project management: planning
     - The rule that every pull request is linked to an issue is not checked.
     - `score#3602 <https://github.com/eclipse-score/score/issues/3602>`__
   * - I-16
     - Editorial inconsistencies: safety plan "no QMS implemented" (:199) vs security plan "implemented" (:133); reference :need:`doc__platform_security_plan` (:316); maturity "ML 1-2" (safety_management.rst:364); release guide numbering; orphaned drawing
     - Plan documents
     - Not caught in review.
     - `score PR #3605 <https://github.com/eclipse-score/score/pull/3605>`__
   * - I-17
     - The quality plan relaxes goals 2–4 for "Feature is released as experimental" and applies goal 2 to "stable feature releases" (quality_management.rst:127–147); "stable" is undefined, and "experimental" now also names the lowest module maturity (`score PR #3577 <https://github.com/eclipse-score/score/pull/3577>`__). Which goals bind an Experimental or Preview module in an official release is not determined
     - Quality management: :need:`doc__platform_quality_plan` goals 2–4, :need:`wp__qms_report`
     - The release types were changed (`score PR #3577 <https://github.com/eclipse-score/score/pull/3577>`__, `#3580 <https://github.com/eclipse-score/score/pull/3580>`__) without adapting the quality goals; corrected by `score PR #3589 <https://github.com/eclipse-score/score/pull/3589>`__ after the release.
     - `score#3611 <https://github.com/eclipse-score/score/issues/3611>`__; `score#3590 <https://github.com/eclipse-score/score/issues/3590>`__
   * - I-18
     - DR-003-Strat is ``proposed``, yet the release management plan uses it as the definition of maturity (release_management.rst:64–75). Undecided: who assigns and checks the maturity, minor vs major deviation, downgrading. Modules declare their level themselves; reference_integration patches set "preview" for Baselibs and Persistency; the release note states no maturity (A2, A7 section 1)
     - Release management: module maturity
     - DR-003-Strat and its governance points are not decided.
     - `score#3535 <https://github.com/eclipse-score/score/issues/3535>`__
   * - I-19
     - The ruleset of score ``main`` requires only the ``eclipsefdn/eca`` check and no up-to-date branch; CI, documentation build and commit-message check do not gate the merge. `score PR #3333 <https://github.com/eclipse-score/score/pull/3333>`__ was merged on checks three weeks old and broke the copyright check for every later PR. The plans claim otherwise (quality_management.rst:185, vulnerability_management.rst:135)
     - Configuration management: merge gate
     - The ruleset does not require the CI checks.
     - `cicd-workflows#220 <https://github.com/eclipse-score/cicd-workflows/issues/220>`__
   * - I-20
     - CODEOWNERS of ``docs/platform_management_plan/`` and ``docs/quality/`` name Quality and Safety Managers but no Project Lead, although the workflows of the quality, safety, security, verification, development and release plans require the Project Lead's approval; any one code owner suffices. 3 of 14 sampled pull requests merged without the approving role (`score PR #3443 <https://github.com/eclipse-score/score/pull/3443>`__, `#3580 <https://github.com/eclipse-score/score/pull/3580>`__, `#3516 <https://github.com/eclipse-score/score/pull/3516>`__). Unknown owner in line 21 (A6)
     - Platform management: approval of plan changes
     - CODEOWNERS were set per directory, not derived from the approving roles.
     - `score#3603 <https://github.com/eclipse-score/score/issues/3603>`__
   * - I-21
     - 88 of 112 planned component inspections and safety analyses exist, 16 are valid. Preview modules: Baselibs 50 of 55 present, 14 valid; Persistency 2 of 5 valid; Lifecycle 0 of 10; Logging 0 of 4. None of the four meets Preview, which requires all process artifacts present (release_management.rst:64–75) and none in draft or template state (:150–159) (A7 section 2)
     - Verification and safety analysis: component inspections, DFA, FMEA
     - Documents are created from templates but not completed; nothing ties maturity or release to their status.
     - `score#3612 <https://github.com/eclipse-score/score/issues/3612>`__; per-document issues in the module repositories, e.g. `baselibs#1130 <https://github.com/eclipse-score/baselibs/issues/1130>`__; `persistency#321 <https://github.com/eclipse-score/persistency/issues/321>`__
   * - I-22
     - Baselibs: module safety plan, safety manual and component safety classes state different tailorings, no rationale for hash, scope_exit, json_wrapper, containers_rust, memory; the SafeCpp implementation inspection links the architecture inspection. Crypto: one unfilled component set for 4 components. Time (ASIL B) and Diagnostics: no module safety plan (A7 section 2)
     - Safety management: :need:`wp__module_safety_plan`
     - The tailoring is stated in three places, and nothing compares them.
     - `baselibs#1204 <https://github.com/eclipse-score/baselibs/issues/1204>`__; crypto#540; time#489; diagnostics#129
   * - I-23
     - The verification overview counts component work products against five per component regardless of tailoring and safety class, matches documents by title instead of ``belongs_to``, and counts draft and invalid documents (Persistency 0/5 and Lifecycle 10/10 where 5 exist and 0 are valid); it colours coverage green from 85 % for all components, while safety-related ones need 100 % (A7 section 2)
     - Verification: ``doc__verification_overview`` (docs-as-code)
     - Tailoring and plan targets were not input to the overview.
     - `docs-as-code#1189 <https://github.com/eclipse-score/docs-as-code/issues/1189>`__
   * - I-24
     - Communication 0.7.0 and Configuration Management 0.3.8 are in the release note, but the build has no ``mod`` need, components or verification report for them (A7 section 1)
     - Release management: verification evidence of integrated modules
     - Their documentation is not included in the reference integration build.
     - `reference_integration#594 <https://github.com/eclipse-score/reference_integration/issues/594>`__
   * - I-25
     - Step 10 of :need:`gd_guidl__safety_analysis` asks for a mitigation issue for every insufficient mitigation, :need:`gd_req__saf_attr_mitigation_issue` only when a new mitigation is needed; :need:`gd_req__saf_attr_mitigated_by` does not define "not yet implemented" (A3)
     - Process description: safety analysis
     - Guideline and requirement were written separately.
     - `process_description#923 <https://github.com/eclipse-score/process_description/issues/923>`__
   * - I-26
     - The configuration management plan describes retrieval of other artifacts by forking (config_management.rst:100), not the Bazel registry and pinned versions used; the versioning reference (:98) has no target; the long-term storage of :need:`gd_req__config_workproducts_storage` (:172) names no measure, location or owner and is not evidenced; GitHub Actions and the S-CORE Bazel registry are not listed as tools (A2 CMP_00_03, CMP_00_05, CMP_00_06)
     - Configuration management: :need:`doc__config_mgt_plan`
     - The plan was not compared with the configuration control as performed.
     - `score#3613 <https://github.com/eclipse-score/score/issues/3613>`__

5. Improvements

---------------

Due dates of the score milestones: v1.01 2027-01-25, v1.02 2027-02-08, v1.03 2027-02-22, v1.04 2027-03-08, v1.05
2027-03-22. The approval of this report by the Project Lead is the commitment; priority, effort and the person
committing are in the issue of each finding.

.. list-table::
   :header-rows: 1

   * - ID

     - Improvement
     - Milestone
     - Commitment (role)
     - Effectiveness measure
   * - I-01
     - Plan conformance checks, work product reviews and release approval as issues in each release milestone; update the QMS report per release and reference it in the release note
     - v1.01
     - Quality Manager
     - Each release milestone contains the quality issues; the QMS report is valid at release
   * - I-08
     - Apply :need:`gd_temp__rel_plat_rel_note` and :need:`gd_temp__rel_mod_rel_note` to v1.0 and all modules
     - v1.01
     - Project Lead
     - v1.0 release notes complete against the template
   * - I-13
     - Enable the channel, or remove it from plan and SECURITY.md
     - v1.01
     - Security Manager
     - Channel in the plan is enabled
   * - I-15
     - Link each plan change to an issue; close or move open issues when closing a milestone
     - v1.01
     - Project Lead
     - No open issue in a closed milestone
   * - I-16
     - Correct them
     - v1.01
     - Document authors
     - –
   * - I-17
     - Evaluate goals 2–4 per module maturity in the QMS report (`score PR #3589 <https://github.com/eclipse-score/score/pull/3589>`__)
     - v1.01
     - Quality Manager
     - The QMS report evaluates goals 2–4 per module
   * - I-18
     - Decide DR-003-Strat; define who confirms the maturity, when, and the minor/major criteria
     - v1.01
     - Project Lead
     - Every module in the release note has a maturity confirmed by a named role
   * - I-19
     - Make the CI checks required and validate against the latest ``main`` before merge
     - v1.01
     - Infrastructure & Tooling Community
     - No merge with failed or outdated checks
   * - I-20
     - Derive the CODEOWNERS line of each plan from the approving role of its workflow; require that role per file pattern; correct line 21
     - v1.01
     - Project Lead
     - Sampled plan changes carry the approving role's approval
   * - I-23
     - Count against the component sets of the module safety plan and the safety class; require ``belongs_to``; show present and valid separately; colour coverage by the plan targets
     - v1.01
     - Infrastructure & Tooling Community
     - The overview equals a recount from ``needs.json``
   * - I-02
     - Bring the plans to valid, or list them as known deviation in the release note
     - v1.02
     - Project Lead
     - No draft plan at the release tag
   * - I-06
     - Rename the release branch to ``release/<major>.<minor>``, align the approval workflow, tag on the protected release branch
     - v1.02
     - Infrastructure & Tooling Community, Project Lead
     - Every release tag is reachable from its protected release branch
   * - I-21
     - Complete and approve the inspections and safety analyses, Preview modules first
     - v1.02
     - Committers of the modules; Safety Manager for DFA and FMEA
     - Every planned work product of a Preview or Release module is valid at the release tag
   * - I-22
     - Align the Baselibs tailoring with a rationale per component without a set; correct the SafeCpp link; fill the Crypto sets; create the module safety plan of Time; decide on Diagnostics
     - v1.02
     - Safety Manager
     - Component sets of every integrated module match its components and safety manual
   * - I-04
     - Perform the FDRs with an independent reviewer, finish the DFA, record the deviations, release plan and manual
     - v1.03
     - Safety Manager
     - FDR reports valid; deviations listed; safety package work products valid
   * - I-07
     - Track every R087 item in `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__; correct the audit link; close before the next exida audit
     - v1.03
     - Safety Manager
     - `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__ complete and closed with evidence
   * - I-10
     - Align the issue template; add a confirmation step for the managers
     - v1.03
     - Safety Manager, Security Manager
     - Sampled problem reports carry a relevance decision
   * - I-11
     - Provide issue type and labels; make impact analysis and decision required; check closure conditions
     - v1.03
     - Project Lead
     - Sampled change requests carry impact analysis and decision before implementation
   * - I-05
     - Assign the epic; qualify TCL LOW tools or record the deviation; check report against used version (:need:`gd_req__tool_version_check`)
     - v1.04
     - Safety Manager, Security Manager
     - Every used tool has a released report of the used version
   * - I-12
     - Complete `score PR #3512 <https://github.com/eclipse-score/score/pull/3512>`__ and add the missing items
     - v1.04
     - Security Manager
     - Security plan checklist without "no"
   * - I-14
     - Update the plan; define progress metrics and reports; document the role holders
     - v1.04
     - Project Lead
     - PJP rows "yes" in the next audit
   * - I-24
     - Include their documentation in the build, or state in the release note that they are integrated without verification evidence
     - v1.04
     - Project Lead
     - Every module of the release note has a ``mod`` need and a verification report
   * - I-26
     - Describe retrieval, long-term storage and tools as performed; store every platform release
     - v1.04
     - Project Lead
     - Every platform release retrievable from the described long-term storage
   * - I-03
     - Report every criterion with target, actual value and result, for every integrated module; record the deviation rationale (software_verification.rst:575–579)
     - v1.05
     - Testing Community
     - Every criterion shown with target, actual value and rationale
   * - I-25
     - Align the guideline step with :need:`gd_req__saf_attr_mitigation_issue`; define "implemented" in :need:`gd_req__saf_attr_mitigated_by`
     - v1.05
     - Process Community
     - One rule for when a mitigation issue is needed

Annex
-----

.. toctree::
   :maxdepth: 1

   process_improvement_report_v1_0/annex_a1
   process_improvement_report_v1_0/annex_a2
   process_improvement_report_v1_0/annex_a3
   process_improvement_report_v1_0/annex_a4
   process_improvement_report_v1_0/annex_a5
   process_improvement_report_v1_0/annex_a6
   process_improvement_report_v1_0/annex_a7
