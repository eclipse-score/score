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

Annex A1 – General rows, project management, release notes
==========================================================

Baseline: eclipse-score/score upstream/main 65c1ba3 (2026-12-10), process_description upstream/main 2d56850; checklist gd_chklst__review_checklist. GitHub state read 2026-12-10. Last release taken as v0.10.0 (reference_integration release 2026-11-05, score milestone #35 'v0.10', closed). All paths below ``docs/platform_management_plan/`` unless stated.

Reading of the rows: PMP_00_02 'yes' = every change since v0.10 is planned by an issue; PMP_00_04 'yes' = no open issue of the last release concerns the document. Checklist note: the template has no PJP_00_03 row.

PMP_00 general rows
-------------------

.. list-table::
   :header-rows: 1

   * - Review Id

     - Document
     - passed
     - Remarks with evidence
     - Proposed finding
   * - PMP_00_00
     - index.rst
     - yes
     - gd_temp__platform_mgmt_plan (process_description platform_management/guidance/platform_management_template.rst:17-73): header id :need:`doc__platform_mgt_plan` matches (docs/platform_management_plan/index.rst:16); toctree index.rst:29-46 contains all 12 plans the template lists under 'Content' plus vulnerability management and glossary.
     - 
   * - PMP_00_01
     - index.rst
     - partly
     - Last change e164b44 2026-07-21 (toctree only). No open issue against the index. Status still draft (index.rst:17) although the template says 'Adjust status to be valid' (template:47); `#3043 <https://github.com/eclipse-score/score/issues/3043>`__ lists 'Platform Management Plan' as draft since 2026-06-30.
     - 
   * - PMP_00_02
     - index.rst
     - n.a.
     - No change since the last release v0.10.0 (RI release 2026-11-05).
     - 
   * - PMP_00_03
     - index.rst
     - yes
     - `#3043 <https://github.com/eclipse-score/score/issues/3043>`__ (open) lists Platform Management Plan as draft; document is draft - consistent.
     - 
   * - PMP_00_04
     - index.rst
     - yes
     - No open issue of milestone v0.10 (#35) refers to the index.
     - 
   * - PMP_00_05
     - index.rst
     - no
     - ``:status: draft`` (index.rst:17).
     - The Platform Management Plan index doc__platform_mgt_plan is still draft for release v1.0.
   * - PMP_00_00
     - project_management.rst
     - partly
     - No dedicated gd_temp for wp__project_mgt; the generic 'Content per plan document' of gd_temp__platform_mgmt_plan (template:77-108) applies: Purpose (project_management.rst:29) and Objectives and Scope (:39) present; no 'Approach' heading and no '<Plan> work products' table.
     - The Project Management Plan does not contain the 'Approach' and 'Plan Work Products' sections required by gd_temp__platform_mgmt_plan.
   * - PMP_00_01
     - project_management.rst
     - no
     - Last change aad3777 2026-11-26 (PR #3533). Open update requests: `#3179 <https://github.com/eclipse-score/score/issues/3179>`__ (Work Product Inspection, open since 2026-08-12, PMP still has no 'Inspection' text), `#3439 <https://github.com/eclipse-score/score/issues/3439>`__, `#2593 <https://github.com/eclipse-score/score/issues/2593>`__. Outdated/broken content: meeting-minutes links to wiki pages TLCM/ARCM/INFM/PRCM/TSTM/INTM/BASM/PERM... (lines 83,133,139,145,152,158,320-368) all redirect (HTTP 302) to the wiki root, while line 585 says minutes are in GitHub Discussions; INT Slack/backlog placeholders ``archives/INT``, ``projects/INT`` (159-160, 404); MCM row labelled 'Integration & Release Community' (290-293); Feature Teams table (372-534) has no Time or Security & Crypto team although Time has a meeting (634) and v1.0 PIs `#3014 <https://github.com/eclipse-score/score/issues/3014>`__, `#3300 <https://github.com/eclipse-score/score/issues/3300>`__; issue-template links (762,774,790,809,824,836) miss ``blob/main`` and return 404, Epic link points to 3_ProductIncrement.yml (809) and the Component Request file is named 1b_ComponentenRequest.yml; line 899 announces a label list that does not follow; 'Release every 3rd iteration' (720) differs from practice (RI releases 2026-05-11, 07-15, 09-07, 11-05; milestones v1.01-v1.05 two-weekly).
     - The Project Management Plan is not up to date: dead minutes/template/backlog links, missing feature teams and a release cadence that differs from practice.
   * - PMP_00_02
     - project_management.rst
     - partly
     - Change since v0.10: aad3777 via PR #3533 (merged 2026-11-27, 'Project at a Glance'), which closes no issue and only mentions #3534/#3535/#911; the PMP rule 'all PRs linked to issues' (project_management.rst:941) is not met for this change.
     - The PMP change of PR #3533 was not planned by an issue.
   * - PMP_00_03
     - project_management.rst
     - yes
     - `#3179 <https://github.com/eclipse-score/score/issues/3179>`__, `#3439 <https://github.com/eclipse-score/score/issues/3439>`__, `#2593 <https://github.com/eclipse-score/score/issues/2593>`__ open and the corresponding content is not yet in the PMP - consistent.
     - 
   * - PMP_00_04
     - project_management.rst
     - yes
     - No open issue of milestone v0.10 (#35: #2467, #3025, #3033) refers to the PMP.
     - 
   * - PMP_00_05
     - project_management.rst
     - yes
     - ``:status: valid`` (project_management.rst:17).
     - 
   * - PMP_00_00
     - quality_management.rst
     - yes
     - gd_temp__qlm_plan (process_description quality_plan_template.rst:44-181) headings Purpose, Statement of Independence, Objectives and scope 3.1-3.6, 4.1-4.4 with Platform/Feature/Module/Component work products are all present 1:1 (quality_management.rst:27-442).
     - 
   * - PMP_00_01
     - quality_management.rst
     - partly
     - Last change 2ecfbb4 2026-12-01 (PR #3525). Open `#3541 <https://github.com/eclipse-score/score/issues/3541>`__ (2026-11-27, assigned anmittag): 'adapt the q-plan', DoD 'Quality Management Plan is adapted and QMS report is up to date'. quality_management.rst:277 says reporting is 'as defined in the platform management plan', but the PMP defines no reporting (see PJP_04_01).
     - The Quality Management Plan has an open adaptation request (#3541) and refers to a reporting definition that does not exist in the PMP.
   * - PMP_00_02
     - quality_management.rst
     - yes
     - PR #3525 closes `#3483 <https://github.com/eclipse-score/score/issues/3483>`__ (milestone v1.0).
     - 
   * - PMP_00_03
     - quality_management.rst
     - yes
     - `#3541 <https://github.com/eclipse-score/score/issues/3541>`__ open, plan not yet adapted - consistent.
     - 
   * - PMP_00_04
     - quality_management.rst
     - yes
     - No open v0.10 issue on the quality plan.
     - 
   * - PMP_00_05
     - quality_management.rst
     - yes
     - ``:status: valid`` (quality_management.rst:20).
     - 
   * - PMP_00_00
     - safety_management.rst
     - yes
     - gd_temp__platform_safety_plan -> doc__platform_safety_plan (process_description folder_templates/platform/docs/safety_mgt/platform_safety_plan.rst:42-183): all 25 headings present in the same order (safety_management.rst:27-502); only 'Platform Safety Plan - Feature Work Product Lists' is titled 'Platform Management Plan - Feature Work Product Lists' (:477).
     - 
   * - PMP_00_01
     - safety_management.rst
     - partly
     - Last change 5d0abeb 2026-11-11 (PR #3453). Open `#3439 <https://github.com/eclipse-score/score/issues/3439>`__ (adapt feature WP lists :477-490 to module deletion), `#2593 <https://github.com/eclipse-score/score/issues/2593>`__ (codeowner election), Epic `#2465 <https://github.com/eclipse-score/score/issues/2465>`__ (milestone v1.0, 1/2 sub-issues). Status draft.
     - 
   * - PMP_00_02
     - safety_management.rst
     - yes
     - PR #3453 'Tailor out confirmation review' relates to eclipse-score/`process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__ (open, audit findings).
     - 
   * - PMP_00_03
     - safety_management.rst
     - yes
     - `#2465 <https://github.com/eclipse-score/score/issues/2465>`__ open, checklist items 'Stakeholder Requirements and AoU Inspection', 'formal document reviews', 'tool evaluation and qualification' open; `#3043 <https://github.com/eclipse-score/score/issues/3043>`__ lists Platform Safety Plan as draft - consistent with draft status.
     - 
   * - PMP_00_04
     - safety_management.rst
     - partly
     - No open v0.10 milestone issue, but the v0.10 release note (reference_integration release_note_score_v0_10.rst:668) states 'Safety Package(s) not completed for modules and platform'; carried forward as `#2465 <https://github.com/eclipse-score/score/issues/2465>`__ in v1.0.
     - 
   * - PMP_00_05
     - safety_management.rst
     - no
     - ``:status: draft`` (safety_management.rst:17).
     - The Platform Safety Plan doc__score_platform_safety_plan is still draft for release v1.0.
   * - PMP_00_00
     - security_management.rst
     - yes
     - gd_temp__platform_security_plan -> doc__platform_security_plan (process_description folder_templates/platform/docs/security_mgt/platform_security_plan.rst:41-160): all headings present (security_management.rst:24-326), plus 'Security Work Products Status Charts' (:333).
     - 
   * - PMP_00_01
     - security_management.rst
     - partly
     - Last change a2d0b8b 2026-10-16; before that 91bdea9 2026-06-19 (versioning only). Status draft. The Security Management meeting referenced by the PMP has no minutes since 2026-05-04 (discussion #2226). `#2640 <https://github.com/eclipse-score/score/issues/2640>`__ (v1.0) open.
     - 
   * - PMP_00_02
     - security_management.rst
     - n.a.
     - No change since v0.10.0.
     - 
   * - PMP_00_03
     - security_management.rst
     - no
     - `#2640 <https://github.com/eclipse-score/score/issues/2640>`__ (v1.0, open): checkbox 'Create SECURITY.md' unticked, although SECURITY.md exists in eclipse-score/.github and security/vulnerability plans were aligned to it in a2d0b8b (2026-10-16).
     - The status of #2640 does not reflect the alignment with SECURITY.md already done in the plans.
   * - PMP_00_04
     - security_management.rst
     - yes
     - No open v0.10 issue on the security plan.
     - 
   * - PMP_00_05
     - security_management.rst
     - no
     - ``:status: draft`` (security_management.rst:17).
     - The Platform Security Plan doc__score_platform_security_plan is still draft for release v1.0.
   * - PMP_00_00
     - vulnerability_management.rst
     - partly
     - No template for a vulnerability management plan in process_description; it realizes wp__platform_security_plan and wp__prm_plan (:21) but does not follow gd_temp__platform_security_plan; generic structure Purpose/Objectives and Scope/Approach present (:44-101); no work products table (gd_temp__platform_mgmt_plan).
     - 
   * - PMP_00_01
     - vulnerability_management.rst
     - partly
     - Last change a2d0b8b 2026-10-16. `#2640 <https://github.com/eclipse-score/score/issues/2640>`__ (v1.0, open, 4 assignees) 'Setup Tools/Documentation for vulnerability Management' - all 5 actions unticked. Status draft.
     - 
   * - PMP_00_02
     - vulnerability_management.rst
     - n.a.
     - No change since v0.10.0.
     - 
   * - PMP_00_03
     - vulnerability_management.rst
     - no
     - Same as security plan: `#2640 <https://github.com/eclipse-score/score/issues/2640>`__ checkboxes not updated after a2d0b8b.
     - 
   * - PMP_00_04
     - vulnerability_management.rst
     - yes
     - No open v0.10 issue on the plan.
     - 
   * - PMP_00_05
     - vulnerability_management.rst
     - no
     - ``:status: draft`` (vulnerability_management.rst:17).
     - The Platform Vulnerability Management Plan is still draft for release v1.0.
   * - PMP_00_00
     - config_management.rst
     - yes
     - gd_temp__config_mgt_plan (process_description configuration_templates.rst:44-175): Purpose, Objectives and scope, Approach with Lifecycle, Identification and Properties, Retrieval, Control and Modification, Branches and Baselines, Backup and Recovery, Status and Reporting, CM Tooling all present (config_management.rst:27-195).
     - 
   * - PMP_00_01
     - config_management.rst
     - yes
     - Last change d890236 2026-12-03 (release branch naming from v1.0, PR #3443). No open issue requesting a change.
     - 
   * - PMP_00_02
     - config_management.rst
     - partly
     - PR #3443 (5 commits, merged 2026-12-03) closes no issue; it references only eclipse-score/`process_description#867 <https://github.com/eclipse-score/process_description/issues/867>`__, which is a pull request. PR #3546 (status valid) closes no issue.
     - The release-branch changes to the configuration and release management plans (PR #3443) were not planned by an issue.
   * - PMP_00_03
     - config_management.rst
     - no
     - `#3043 <https://github.com/eclipse-score/score/issues/3043>`__ (open, updated 2026-12-04) still lists 'Configuration Management Plan' as draft, while the plan is valid since PR #3546 (2026-11-27).
     - Issue #3043 is not updated to the valid Configuration Management Plan.
   * - PMP_00_04
     - config_management.rst
     - yes
     - No open v0.10 issue on the plan.
     - 
   * - PMP_00_05
     - config_management.rst
     - yes
     - ``:status: valid`` (config_management.rst:17).
     - 
   * - PMP_00_00
     - change_management.rst
     - partly
     - No gd_temp for wp__chm_plan in process_description; generic structure Purpose/Objectives and Scope/Approach present (:31-326); work products section states only 'not applicable' (:448-451) without justification, contrary to the work products table of gd_temp__platform_mgmt_plan.
     - The Change Management Plan declares its work products 'not applicable' without justification.
   * - PMP_00_01
     - change_management.rst
     - yes
     - Last change bcfa589 2026-11-06 (PR #3437). No open issue requesting a change ('change management plan' search: only closed issues besides #1782).
     - 
   * - PMP_00_02
     - change_management.rst
     - no
     - PR #3437 'Update chm plan' (merged 2026-11-06) closes and references no issue.
     - The Change Management Plan update (PR #3437) is not linked to a planning issue.
   * - PMP_00_03
     - change_management.rst
     - n.a.
     - No open issue related to the plan.
     - 
   * - PMP_00_04
     - change_management.rst
     - yes
     - No open v0.10 issue on the plan.
     - 
   * - PMP_00_05
     - change_management.rst
     - yes
     - ``:status: valid`` (change_management.rst:17).
     - 
   * - PMP_00_00
     - documentation_management.rst
     - partly
     - gd_temp__document_mgt_plan (process_description documentation_plan_template.rst:36-95): Purpose, Objectives and scope, Approach and Document list present; the six Approach sub-sections (Work product types, Document attributes, Document lifecycle, Review and approval, Build and versioning, Scheduling) are covered only as unstructured prose (documentation_management.rst:41-108).
     - 
   * - PMP_00_01
     - documentation_management.rst
     - yes
     - Last change 26e4b1f 2026-10-07 (PR #3309); generated document tables; no open issue requesting a change.
     - 
   * - PMP_00_02
     - documentation_management.rst
     - n.a.
     - No change since v0.10.0.
     - 
   * - PMP_00_03
     - documentation_management.rst
     - n.a.
     - No open issue related to the plan.
     - 
   * - PMP_00_04
     - documentation_management.rst
     - yes
     - No open v0.10 issue on the plan.
     - 
   * - PMP_00_05
     - documentation_management.rst
     - yes
     - ``:status: valid`` (documentation_management.rst:17).
     - 
   * - PMP_00_00
     - problem_resolution.rst
     - yes
     - No gd_temp for wp__prm_plan (gd_temp__problem_template is for problem reports); generic structure Purpose/Objectives and Scope/Approach/SW Platform Work Products present (:29-307).
     - 
   * - PMP_00_01
     - problem_resolution.rst
     - partly
     - Last change 03cfda1 2026-10-16 (audit findings). No open issue, but status draft, i.e. 'not completed' per the documentation plan definition (documentation_management.rst:66-67).
     - 
   * - PMP_00_02
     - problem_resolution.rst
     - n.a.
     - No change since v0.10.0.
     - 
   * - PMP_00_03
     - problem_resolution.rst
     - yes
     - `#3043 <https://github.com/eclipse-score/score/issues/3043>`__ lists Problem Resolution Plan as draft - consistent.
     - 
   * - PMP_00_04
     - problem_resolution.rst
     - yes
     - No open v0.10 issue on the plan.
     - 
   * - PMP_00_05
     - problem_resolution.rst
     - no
     - ``:status: draft`` (problem_resolution.rst:17).
     - The Problem Resolution Plan is still draft for release v1.0.
   * - PMP_00_00
     - software_development.rst
     - yes
     - gd_temp__software_development_plan (process_description software_development_template.rst:25-65): Purpose, Objectives and Scope, Approach with language, design guideline, coding guideline, SW configuration guideline, SW development tools present (software_development.rst:28-194), plus API guidelines and compiler settings.
     - 
   * - PMP_00_01
     - software_development.rst
     - partly
     - Last change 2ecfbb4 2026-12-01; PRs #3516, #3521 (2026-11-23/30). Epic `#2467 <https://github.com/eclipse-score/score/issues/2467>`__ (milestone v0.10, open) lists follow-ups for the next increment (Clippy strict profile etc.); `#2966 <https://github.com/eclipse-score/score/issues/2966>`__ (milestone v0.6, open) same topic.
     - 
   * - PMP_00_02
     - software_development.rst
     - yes
     - PR #3521 closes `#2240 <https://github.com/eclipse-score/score/issues/2240>`__; PR #3516 references Epic `#2467 <https://github.com/eclipse-score/score/issues/2467>`__.
     - 
   * - PMP_00_03
     - software_development.rst
     - no
     - `#2467 <https://github.com/eclipse-score/score/issues/2467>`__: all three checkboxes unticked although the issue text states they are covered by PR #3516 (merged 2026-11-23); issue remains open in closed milestone v0.10.
     - Epic #2467 does not reflect the merged SW development plan changes and stays open in the closed milestone v0.10.
   * - PMP_00_04
     - software_development.rst
     - no
     - `#2467 <https://github.com/eclipse-score/score/issues/2467>`__ is open in milestone v0.10 (closed, last release).
     - An issue of the last release (#2467, v0.10) on the Software Development Plan is still open.
   * - PMP_00_05
     - software_development.rst
     - yes
     - ``:status: valid`` (software_development.rst:21).
     - 
   * - PMP_00_00
     - software_verification.rst
     - yes
     - gd_temp__verification_plan (process_description verification_plan_template.rst:55-290): all headings present (software_verification.rst:27-782), plus consistent set of verifications, non-functional requirements, reference HW interaction.
     - 
   * - PMP_00_01
     - software_verification.rst
     - yes
     - Last change 457acc6 2026-11-05 (PR #3137). Open `#3541 <https://github.com/eclipse-score/score/issues/3541>`__ concerns re-use of the verification report, not the plan.
     - 
   * - PMP_00_02
     - software_verification.rst
     - partly
     - Since v0.10: PR #3404 closes eclipse-score/`process_description#813 <https://github.com/eclipse-score/process_description/issues/813>`__; PRs #3419 and #3137 (merged 2026-11-03/05) close and reference no issue.
     - PRs #3419 and #3137 changing the Software Verification Plan are not linked to issues.
   * - PMP_00_03
     - software_verification.rst
     - n.a.
     - No open issue on the plan content.
     - 
   * - PMP_00_04
     - software_verification.rst
     - yes
     - No open v0.10 issue on the plan.
     - 
   * - PMP_00_05
     - software_verification.rst
     - yes
     - ``:status: valid`` (software_verification.rst:17).
     - 
   * - PMP_00_00
     - tool_management.rst
     - yes
     - No gd_temp for wp__tlm_plan in process_description; generic Purpose/Objectives and Scope/Approach present (:30-158); work products given as Tool List with reference to :ref:``tools`` (:171-174).
     - 
   * - PMP_00_01
     - tool_management.rst
     - yes
     - Last change e84647a 2026-10-28 (PR #3385). `#3418 <https://github.com/eclipse-score/score/issues/3418>`__ 'Tool Verification for S-CORE v1.0' (open, unassigned) concerns execution, not the plan.
     - 
   * - PMP_00_02
     - tool_management.rst
     - n.a.
     - No change since v0.10.0.
     - 
   * - PMP_00_03
     - tool_management.rst
     - n.a.
     - No open issue on the plan content.
     - 
   * - PMP_00_04
     - tool_management.rst
     - yes
     - No open v0.10 issue on the plan.
     - 
   * - PMP_00_05
     - tool_management.rst
     - yes
     - ``:status: valid`` (tool_management.rst:17).
     - 
   * - PMP_00_00
     - release_management.rst
     - partly
     - No gd_temp for wp__platform_sw_release_plan in process_description; generic Purpose/Objectives and scope/Approach present (:29-121); no work products table. Line 27 says it implements wp__platform_mgmt while :realizes: is wp__platform_sw_release_plan (:22).
     - 
   * - PMP_00_01
     - release_management.rst
     - no
     - Last change 5b83e39 2026-12-02 (PR #3443). Open `#3534 <https://github.com/eclipse-score/score/issues/3534>`__ (2026-11-26): lines 87-89 and 124-139 (SemVer, same major version across modules) contradict the Technical Lead Circle decision of 2026-11-23 (platform release train, no compatibility guarantee). `#3507 <https://github.com/eclipse-score/score/issues/3507>`__ (v1.0) versioning documentation open. Line 50 'one release contains all the files of one repository' vs. platform release built in reference_integration (:92) and score repo tags v0.7.x.
     - The Release Management Plan contradicts the TLC decision of 2026-11-23 on platform versioning (#3534).
   * - PMP_00_02
     - release_management.rst
     - partly
     - PR #3443 (2026-11-06..12-03) not linked to an issue (only `process_description PR #867 <https://github.com/eclipse-score/process_description/pull/867>`__); aad3777 via PR #3533 not linked either.
     - 
   * - PMP_00_03
     - release_management.rst
     - yes
     - `#3534 <https://github.com/eclipse-score/score/issues/3534>`__ open and the plan text unchanged - consistent; `#3043 <https://github.com/eclipse-score/score/issues/3043>`__ lists Release Management Plan as draft - consistent.
     - 
   * - PMP_00_04
     - release_management.rst
     - yes
     - No open v0.10 issue on the plan.
     - 
   * - PMP_00_05
     - release_management.rst
     - no
     - ``:status: draft`` (release_management.rst:17).
     - The Release Management Plan is still draft for release v1.0.
   * - PMP_00_00
     - glossary.rst
     - n.a.
     - No glossary template in process_description. Note: :realizes: wp__project_mgt (:22) for a glossary.
     - 
   * - PMP_00_01
     - glossary.rst
     - partly
     - Only two commits, both 2026-07-21 (e164b44, c867212); no open issue; status draft.
     - 
   * - PMP_00_02
     - glossary.rst
     - n.a.
     - No change since v0.10.0.
     - 
   * - PMP_00_03
     - glossary.rst
     - n.a.
     - No open issue on the glossary.
     - 
   * - PMP_00_04
     - glossary.rst
     - yes
     - No open v0.10 issue.
     - 
   * - PMP_00_05
     - glossary.rst
     - no
     - ``:status: draft`` (glossary.rst:17).
     - The Platform Management Glossary is still draft for release v1.0.
   * - PMP_00_00
     - role_assignment/platform_quality_manager.rst
     - n.a.
     - No template for role assignment (election) records in process_description; the four records share one structure (Elected Committer(s), Election Reasoning, Evidences, Election).
     - 
   * - PMP_00_01
     - role_assignment/platform_quality_manager.rst
     - yes
     - Last change f36ceeb 2026-12-01 (PR #3559, GitHub handle fix). No open issue on the assignment.
     - 
   * - PMP_00_02
     - role_assignment/platform_quality_manager.rst
     - partly
     - PR #3559 (handle fix) not linked to an issue; trivial correction.
     - 
   * - PMP_00_03
     - role_assignment/platform_quality_manager.rst
     - n.a.
     - No open issue on the record.
     - 
   * - PMP_00_04
     - role_assignment/platform_quality_manager.rst
     - yes
     - No open v0.10 issue.
     - 
   * - PMP_00_05
     - role_assignment/platform_quality_manager.rst
     - yes
     - ``:status: valid`` (platform_quality_manager.rst:20).
     - 
   * - PMP_00_00
     - role_assignment/platform_safety_engineer.rst
     - n.a.
     - No template for role assignment (election) records in process_description; the four records share one structure (Elected Committer(s), Election Reasoning, Evidences, Election).
     - 
   * - PMP_00_01
     - role_assignment/platform_safety_engineer.rst
     - yes
     - Last change 91bdea9 2026-06-19 (versioning); content 85e4132 2025-12-09. No open issue on the assignment.
     - 
   * - PMP_00_02
     - role_assignment/platform_safety_engineer.rst
     - n.a.
     - No change since v0.10.0.
     - 
   * - PMP_00_03
     - role_assignment/platform_safety_engineer.rst
     - n.a.
     - No open issue on the record.
     - 
   * - PMP_00_04
     - role_assignment/platform_safety_engineer.rst
     - yes
     - No open v0.10 issue.
     - 
   * - PMP_00_05
     - role_assignment/platform_safety_engineer.rst
     - yes
     - ``:status: valid`` (platform_safety_engineer.rst:20).
     - 
   * - PMP_00_00
     - role_assignment/platform_safety_manager.rst
     - n.a.
     - No template for role assignment (election) records in process_description; the four records share one structure (Elected Committer(s), Election Reasoning, Evidences, Election).
     - 
   * - PMP_00_01
     - role_assignment/platform_safety_manager.rst
     - yes
     - Last change 7fba3f5 2026-11-04 (PR #3431, spelling). No open issue on the assignment.
     - 
   * - PMP_00_02
     - role_assignment/platform_safety_manager.rst
     - partly
     - PR #3431 (spelling of 'exida') not linked to an issue; trivial correction.
     - 
   * - PMP_00_03
     - role_assignment/platform_safety_manager.rst
     - n.a.
     - No open issue on the record.
     - 
   * - PMP_00_04
     - role_assignment/platform_safety_manager.rst
     - yes
     - No open v0.10 issue.
     - 
   * - PMP_00_05
     - role_assignment/platform_safety_manager.rst
     - yes
     - ``:status: valid`` (platform_safety_manager.rst:20).
     - 
   * - PMP_00_00
     - role_assignment/platform_security_manager.rst
     - n.a.
     - No template for role assignment (election) records in process_description; the four records share one structure (Elected Committer(s), Election Reasoning, Evidences, Election).
     - 
   * - PMP_00_01
     - role_assignment/platform_security_manager.rst
     - yes
     - Last change f36ceeb 2026-12-01 (PR #3559). No open issue on the assignment.
     - 
   * - PMP_00_02
     - role_assignment/platform_security_manager.rst
     - partly
     - PR #3559 (handle fix) not linked to an issue; trivial correction.
     - 
   * - PMP_00_03
     - role_assignment/platform_security_manager.rst
     - n.a.
     - No open issue on the record.
     - 
   * - PMP_00_04
     - role_assignment/platform_security_manager.rst
     - yes
     - No open v0.10 issue.
     - 
   * - PMP_00_05
     - role_assignment/platform_security_manager.rst
     - yes
     - ``:status: valid`` (platform_security_manager.rst:20).
     - 

Project Management plan rows (project_management.rst + role_assignment)
-----------------------------------------------------------------------

.. list-table::
   :header-rows: 1

   * - Review Id

     - Document
     - passed
     - Remarks with evidence
     - Proposed finding
   * - PJP_00_01
     - project_management.rst
     - yes
     - Plan purpose (project_management.rst:29-37) and goals/DoD (:42-57); project purpose and goals in the referenced handbook doc__platform_handbook (docs/index.rst, Introduction); related repositories and projects named per team (:121-534).
     - 
   * - PJP_00_02
     - project_management.rst
     - partly
     - The PMP defines scope only by reference ('S-CORE Handbook ... available', 'Features are described', :50-52). Out of scope is stated in the handbook ('not a ready-to-integrate series product'), v1.x scope in reference_integration roadmap (docs/score_releases/index.rst); neither is referenced from the PMP.
     - 
   * - PJP_00_04
     - project_management.rst
     - partly
     - Cadence: 2-week iterations, release after every 3rd iteration (:714-720); experimental/official releases (release_management.rst:63-70). No project life-cycle phases (e.g. v0.x development to v1.0 to v1.x maintenance). Practice deviates: RI releases v0.7..v0.10 on 2026-05-11, 07-15, 09-07, 11-05 (8-9 weeks); milestones v1.01-v1.05 every 2 weeks (2027-01-25..03-22).
     - The project life cycle is not defined and the documented release cadence (every 6 weeks) does not match the executed one.
   * - PJP_00_05
     - project_management.rst
     - no
     - No metrics are defined; only one dashboard link 'Product Increments Open last 3 months' (:967-972). The Quantitative Quality Goals (quality_management.rst:109) are not referenced from the PMP.
     - The PMP defines no project metrics to track progress.
   * - PJP_01_01
     - project_management.rst + role_assignment
     - partly
     - Records exist for Quality Manager, Safety Manager, Safety Engineer, Security Manager (all valid). No record for rl__project_lead, who approves releases (release_management.rst:83,111; config_management.rst:140), nor for rl__security_engineer; PLC/TLC members link to the generic score CODEOWNERS (:81-82) which names no PLC. v1.0 issues without assignee: `#3418 <https://github.com/eclipse-score/score/issues/3418>`__ (Epic Tool Verification), `#3226 <https://github.com/eclipse-score/score/issues/3226>`__, `#2607 <https://github.com/eclipse-score/score/issues/2607>`__, `#2268 <https://github.com/eclipse-score/score/issues/2268>`__ (Product Increment).
     - The Project Lead role holders are not documented, and four v1.0 milestone issues have no assignee.
   * - PJP_01_02
     - project_management.rst
     - partly
     - The PMP has no skills/training section. Skills are defined in safety_management.rst:207-219, security_management.rst:140-157, quality_management.rst:226-237; training material in wp__training_path (quality_management.rst:153,172); Epic #710 'Process training' closed 2026-10-05 (v1.0). Not referenced from the PMP.
     - 
   * - PJP_02_01
     - project_management.rst
     - partly
     - Milestones defined (:876-888); 16 milestones in eclipse-score/score with due dates. Feasibility: v1.0 (due 2026-12-14) has 32 open / 16 closed on 2026-12-10, incl. Product Increments `#2511 <https://github.com/eclipse-score/score/issues/2511>`__ (0 sub-issues, last update 2026-05-13), `#2513 <https://github.com/eclipse-score/score/issues/2513>`__ (3/13), `#2788 <https://github.com/eclipse-score/score/issues/2788>`__ (1/11), `#2276 <https://github.com/eclipse-score/score/issues/2276>`__ (0/3). Closed milestones keep open issues: v0.6 `#2966 <https://github.com/eclipse-score/score/issues/2966>`__, v0.8 `#3026 <https://github.com/eclipse-score/score/issues/3026>`__, v0.9 `#2977 <https://github.com/eclipse-score/score/issues/2977>`__, v0.10 `#2467 <https://github.com/eclipse-score/score/issues/2467>`__, `#3025 <https://github.com/eclipse-score/score/issues/3025>`__, `#3033 <https://github.com/eclipse-score/score/issues/3033>`__.
     - Milestone v1.0 is not feasible four days before its due date (32 of 48 issues open), and closed milestones still hold open issues.
   * - PJP_02_02
     - project_management.rst
     - partly
     - WBS hierarchy Product Increment - Epic - Task defined (:780-824). v1.0: 15 PI, 5 Epic, 18 Task, 10 Feature Request, 1 untyped (#754). Several PIs have no sub-issues (#2511 0/0). Size/Iteration fields (:858-860) cannot be verified because GitHub Projects are not readable with the audit token.
     - 
   * - PJP_02_03
     - project_management.rst
     - partly
     - Monitoring evidence: PLC minutes discussion #516 (176 comments, last 2026-12-09), Epic `#3482 <https://github.com/eclipse-score/score/issues/3482>`__ updated 2026-12-04. Not adjusted: v1.0 issues not updated for months - `#2334 <https://github.com/eclipse-score/score/issues/2334>`__ 2026-01-09, `#2445 <https://github.com/eclipse-score/score/issues/2445>`__/`#2607 <https://github.com/eclipse-score/score/issues/2607>`__ 2026-04-16, `#2511 <https://github.com/eclipse-score/score/issues/2511>`__/`#2513 <https://github.com/eclipse-score/score/issues/2513>`__/`#2442 <https://github.com/eclipse-score/score/issues/2442>`__ 2026-05-13, `#3222 <https://github.com/eclipse-score/score/issues/3222>`__/`#3252 <https://github.com/eclipse-score/score/issues/3252>`__ 2026-09; open issues left in closed milestones (PJP_02_01).
     - Open issues are left in closed milestones and v1.0 issues are not updated for up to 11 months.
   * - PJP_02_04
     - project_management.rst
     - partly
     - Epics shall be completable within a release cycle (:796-798); `#2465 <https://github.com/eclipse-score/score/issues/2465>`__ (Epic, estimate 3-4 man-months, open since 2026-01-20) and `#2334 <https://github.com/eclipse-score/score/issues/2334>`__ (Feature Request, open, last update 2026-01-09) exceed it; `#2513 <https://github.com/eclipse-score/score/issues/2513>`__ has 13 sub-issues.
     - 
   * - PJP_02_05
     - project_management.rst
     - partly
     - Infrastructure described: GitHub issues/projects (:723-937), Slack, calendar (:583), repository structure (:663-690), toolchain/tooling repositories (:230-251), tools in software_development.rst:194. Human resources/capacity not described.
     - 
   * - PJP_03_01
     - project_management.rst
     - partly
     - Internal communication and meetings with purpose and minutes defined (:571-658); external communication one sentence, no customer communication (:566-568); intervals only via calendar. Followed: minutes current for PLC #516, Leads #434, Infra #236, Release #1595, Safety #2234; Security Team minutes #2226 last 2026-05-04. Organisation tables link minutes to non-existing wiki pages (302 to wiki root) and INT Slack/backlog placeholders (:159-160).
     - The Security Management meeting has no minutes since 2026-05-04, and the organisation tables link to non-existing minutes pages.
   * - PJP_04_01
     - project_management.rst
     - no
     - The PMP defines no project reports (no content, schedule or owner); only a dashboard link (:972). quality_management.rst:277 defers QMS reporting to 'the platform management plan'; docs/quality/qms_report.rst is draft; reference_integration progress_overview.rst exists but is not referenced.
     - The PMP defines no project reports, although the Quality Management Plan refers to it for reporting.

Release Management plan rows
----------------------------

.. list-table::
   :header-rows: 1

   * - Review Id

     - Document
     - passed
     - Remarks with evidence
     - Proposed finding
   * - RMP_00_01
     - release_management.rst
     - partly
     - Platform releases (reference_integration): v0.5.0-alpha, v0.5.0-beta, v0.6.0 (retracted, announced v0.6.1 never released), v0.7.0, v0.8.0, v0.9.0, v0.10.0 each have a note in docs/s_core_v_1/releases/release_note_score\_\*.rst; v1.0.0-pre (pre-release 2026-12-09) has none. Template doc__platform_release_note (gd_temp__rel_plat_rel_note): v0.7-v0.9 follow it; v0.5-alpha/beta and v0.6 use an older structure without Disclaimer/Compatibility, v0.6 has no Performed Verification; v0.10 has no Compatibility and no Performed Verification section; v0.7-v0.9 Performed Verification only links ``doc__platform_verification_report_latest`` (not release-specific); v0.8 'Release Date: TBD' (line 29); v0.5-beta and v0.6 notes are :status: draft. score repository GitHub releases v0.7.0-v0.7.9 have only auto-generated notes, v0.7.9 empty. Modules (gd_temp__rel_mod_rel_note): persistency v1.0.0, kyron v1.0.1, lifecycle (per-version files) use the template; baselibs, logging, config_management release_note.rst only link to GitHub releases; baselibs_rust note is the unfilled template (draft, vX.Y.Z); communication, orchestrator, time, feo have no release note document in the repository.
     - Release notes are incomplete against the template (v0.10 without Compatibility/Performed Verification, v0.8 without date, v0.5-beta/v0.6 draft), and several modules publish no template-based release note.

Verdict counts
--------------

.. list-table::
   :header-rows: 1

   * - Section

     - yes
     - partly
     - no
     - n.a.
     - total
   * - PMP_00 general rows
     - 56
     - 21
     - 15
     - 22
     - 114
   * - Project Management plan rows (project_management.rst + role_assignment)
     - 1
     - 10
     - 2
     - 0
     - 13
   * - Release Management plan rows
     - 0
     - 1
     - 0
     - 0
     - 1
   * - **All**
     - 57
     - 32
     - 17
     - 22
     - 128

Audit note
----------

A ``git fetch`` in the local reference_integration clone was started by mistake and stopped after a few seconds; it can at most have updated remote-tracking refs. All reference_integration and module data above come from the GitHub API.
