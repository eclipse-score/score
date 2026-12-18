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

Annex A3 – Safety plan and security plan
========================================

Workflow: :need:`wf__exe_pltprocess_audit`. Criteria: :need:`gd_chklst__review_checklist` rows SafMP_00_01 -> :need:`gd_chklst__safety_plan`, SecMP_00_01 -> :need:`gd_chklst__security_plan`.

Baseline

.. list-table::
   :header-rows: 1

   * - Item

     - Commit
   * - score (audited object)
     - upstream/main 65c1ba3 (2026-12-10), extract ``score/docs``
   * - process description (criteria)
     - upstream/main 2d56850 (2026-12-10) = tag v2.3.2
   * - score's own process dependency
     - ``score_process_description`` 2.3.1 (``MODULE.bazel:56``). v2.3.1 does **not** contain ``gd_guidl__security_tailored``; it arrived with 2d56850 / v2.3.2
   * - module_template (security plan checklist rows)
     - origin/main 5f75bbc0 (2026-12-10), ``docs/module/security_mgt/module_security_plan_fdr.rst``
   * - GitHub states
     - read 2026-12-10

Paths below: ``SM`` = ``score/docs/platform_management_plan/safety_management.rst``, ``SEC`` = ``.../security_management.rst``, ``VUL`` = ``.../vulnerability_management.rst``, ``RA/`` = ``.../role_assignment/``, ``SAF/`` = ``score/docs/safety/``.

0. Criteria observations (process description)

----------------------------------------------

.. list-table::
   :header-rows: 1

   * - #

     - Observation
     - Evidence
   * - C1
     - :need:`gd_chklst__safety_plan` points to :need:`doc__platform_safety_plan_fdr`, which is the **template** in ``process_description/process/folder_templates/platform/docs/safety_mgt/platform_safety_plan_fdr.rst:21``, not score's instance :need:`doc__score_platform_safety_plan_fdr`. The 11 rows were taken from the score instance (identical wording).
     - ``checklist_safety_plan.rst:38``
   * - C2
     - score's FDR instance dropped the template's "Reference" column (ISO 26262-2 clause per row); row-to-clause traceability (``:complies:`` 6451…64111 of the checklist) is lost in the instance.
     - ``diff`` template vs ``SAF/fdr_reports_safety_platform_safety_plan.rst``
   * - C3
     - :need:`gd_chklst__security_plan` is titled "Module Security Plan Formal Review Checklist" and links only the module template; there is no platform security plan checklist/template. Rows used: module_template 5f75bbc0, rows 1–14.
     - ``checklist_security_plan.rst:18,45``
   * - C4
     - Formal security reviews (:need:`wf__p_formal_security_rv`, :need:`wp__fdr_reports_security`) and the separate security audit (:need:`wf__p_fs_audit_security`, :need:`wp__audit_report_security`) are tailored out in ``gd_guidl__security_tailored``; the guideline requires the tailoring to be confirmed in the project plan ("Reasoning given below must be confirmed there").
     - ``process_description/.../security_management_guideline.rst:138-144, 220-231``; ``checklist_security_plan.rst:47``

**Applicability decision for the security checklist:** the security plan checklist is applied here as **audit criteria for plan content** (via SecMP_00_01 of the QM review checklist), not as a formal security review. Consequently all 14 rows still apply. Only the parts that ask for the formal security review and the security audit as *planned activities* (row 3) are judged against the tailoring: they are satisfied if the plan states the tailoring with rationale, and n.a. as execution evidence. The organisational cybersecurity audit (ISO/SAE 21434 clause 5, WP-05-05) is **not** tailored out; PD assigns it to :need:`wp__process_strategy`/:need:`wp__process_description` with :need:`rl__security_external_auditor`.

1. Safety plan – :need:`gd_chklst__safety_plan` applied to :need:`doc__score_platform_safety_plan`

--------------------------------------------------------------------------------------------------

Document under audit: ``SM`` (:need:`doc__score_platform_safety_plan`, ``:status: draft``, ``:version: 2``, ``SM:15-22``); it also serves as platform safety package (``SM:433-436`` "this document").

.. list-table::
   :header-rows: 1

   * - Checklist row id

     - Passed
     - Remarks with evidence
     - Proposed finding
   * - SafMP-1 Rationale for safety work product tailoring included?
     - partly
     - Project-wide tailoring with per-group rationale exists (``SM:79-145``): integrator WPs, target testing, calibration, distributed development, HW, proven in use, ASIL decomposition, HSI, item-level impact analysis, ASIL-dependent requirements, no assessment. Weak points: (a) confirmation reviews 6.4.10 tailored out with a circular rationale ("only performs verification reviews … and no confirmation reviews", ``SM:144-145``) – no argument why an SEooC need not perform them or that the integrator does; (b) "no safety assessment" (``SM:140-142``) has no reference to who performs it (integrator); (c) :need:`std_req__iso26262__management_64610` (distributed development) is listed among WPs (``SM:115``) – acceptable but mixed.
     - **F-S1 (minor)**: Give a substantive rationale for tailoring out confirmation reviews and the functional safety assessment (who takes over, e.g. the integrator via the safety manual).
   * - SafMP-2 Impact analysis planned for re-use of SW (every release after the first)?
     - partly
     - Only "In case of a change request on an existing feature … safety planning … based on an impact analysis" (``SM:86``). No statement that each subsequent platform release (re-use of the v1.0 baseline) gets an impact analysis; ``change_management.rst:99-102`` provides the impact analysis template for change requests only.
     - **F-S2 (minor)**: State that every release after the first formal release is planned on the basis of an impact analysis against the previous baseline, and where it is recorded.
   * - SafMP-3 All safety management activities defined (incl. formal document review and safety audit)?
     - partly
     - Planned: FDRs for safety plan, safety package, safety analyses & DFA (``SM:438-451``); safety audit "performed by external experts" (``SM:453-456``); reporting/escalation (``SM:257-278``). Gaps: (a) audit report link points to `process_description#518 <https://github.com/eclipse-score/process_description/issues/518>`__ (audit #6, **closed** 2026-11-02, https://github.com/eclipse-score/process_description/issues/518); the current audit is #8, `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__ **open** with Action_19 (safety anomaly management) still open (https://github.com/eclipse-score/process_description/issues/869); no audit report document is referenced, WP status "intermediate"; (b) no FDR planned for the platform safety manual, no :need:`wp__requirements_inspect` row (added only by open PR https://github.com/eclipse-score/score/pull/3502); (c) the release-gating safety audit (``SM:286-287``) and the v1.0 audit issue https://github.com/eclipse-score/score/issues/2276 (open) are not linked from the plan. **Execution:** all three FDRs are unfilled templates – ``SAF/fdr_reports_safety_platform_safety_plan.rst:36`` reviewer placeholder, all 11 rows ``[YES | NO ]`` (``:52-103``), ``:status: draft``; ``SAF/fdr_reports_safety_package.rst`` 4 of 5 rows ``[YES | NO ]``, row 2 "NO – argument intentionally not provided"; ``SAF/fdr_reports_safety_analyses_DFA.rst`` all rows ``<yes|no>``.
     - **F-S3 (major)**: The formal document reviews of the platform safety plan, safety package and platform DFA have not been performed for v1.0 (FDR reports are templates, reviewer not named). **F-S4 (minor)**: Update the audit report row to the current audit (`process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__) and link the v1.0 safety audit (`score#2276 <https://github.com/eclipse-score/score/issues/2276>`__); add the requirements/AoU inspection row.
   * - SafMP-4 All activities for system and SW development, integration and verification defined?
     - yes
     - System level out of scope with rationale (``SM:88-105``); SW development -> ``software_development`` (``SM:304-306``); verification -> ``software_verification`` (``SM:308-310``); WPs :need:`wp__sw_development_plan`, :need:`wp__verification_plan`, :need:`wp__verification_platform_ver_report` (``SM:386-409``). Stakeholder requirements in scope with platform integration tests for demonstration (``SM:96-103``).
     - –
   * - SafMP-5 All activities for safety analysis and DFA defined?
     - partly
     - Defined: :need:`wp__platform_dfa` -> :need:`doc__score_platform_dfa` (``SM:458-461``), feature/module analyses via module safety plans (``SM:316-318``), FDR of analyses (``SM:448-451``). No approach section on safety analysis (only the WP table). **Execution:** ``SAF/platform_dfa.rst`` contains only the template code block (``:34-48``), ``:status: draft``; content in open PR https://github.com/eclipse-score/score/pull/3545 (review decision CHANGES_REQUESTED, 2026-12-08: references ``feat_arc_sta__all__platform``, which is invalid); issue https://github.com/eclipse-score/score/issues/2655 open (DoD: findings closed, DFA valid).
     - **F-S5 (major)**: Platform DFA not performed at baseline (template only); v1.0 cannot claim :need:`wp__platform_dfa`. Track via `score#2655 <https://github.com/eclipse-score/score/issues/2655>`__ / PR#3545.
   * - SafMP-6 Activities for supporting processes (incl. tool management) defined?
     - yes
     - Tool management -> ``tool_management`` (``SM:312-314``), :need:`wp__tool_verification_report` (``SM:411-414``); quality -> ``quality_management`` (``SM:321-323``); config/change/documentation via :need:`wp__platform_mgmt` (``SM:356-359``). Observation: ``SM:199`` "The project has not implemented a quality management system yet" contradicts ``SEC:133`` "The project has implemented a quality management system".
     - **F-S6 (observation)**: Align the QMS statement between safety and security plan.
   * - SafMP-7 Responsible documented for all activities?
     - partly
     - Generic: "Resources and milestones are planned in Github Issues for all activities" (``SM:236``); single epic https://github.com/eclipse-score/score/issues/2465 (assignee aschemmel-tech, milestone v1.0, open; 3 of 4 tasks open: inspections, FDRs, tool qualification). Sub-issues: #2655 (open, aschemmel-tech), #2715 (closed, no assignee). The WP table (``SM:420-471``) has no responsible column and no issue per WP; FDR reviewers not named.
     - **F-S7 (minor)**: Name the responsible (issue with assignee) for each platform safety WP, including the FDR reviewers.
   * - SafMP-8 OSS components planned to be qualified?
     - partly
     - Only "When used, OSS components are qualified …" inside a tailoring bullet (``SM:113-115``); no list of OSS used at platform level, no planned qualification activity/WP (ISO 26262-8 clause 12) and no pointer to where modules record it.
     - **F-S8 (minor)**: Plan OSS component qualification explicitly (which components, by which WP, or state that modules carry it with the link to their plan section).
   * - SafMP-9 Safety manager and project manager appointed?
     - yes
     - Safety manager pool (Schemmel, Schu, Häussler) in ``RA/platform_safety_manager.rst`` (``:status: valid``); project manager = Eclipse project lead (``SM:190``), PLC members in CODEOWNERS (``project_management.rst:78-82``). Observation: ``SM:230`` says "a dedicated safety manager" while the record names a pool of three without a lead.
     - **F-S9 (observation)**: State which pool member is accountable for the platform safety plan.
   * - SafMP-10 Safety plan sufficiently linked to the project plan?
     - yes
     - Reporting in the Project Lead Circle per :need:`doc__project_mgt_plan` (``SM:257-265``); resource/milestone planning per ``project_management`` (``SM:236-238``); planning epic `score#2465 <https://github.com/eclipse-score/score/issues/2465>`__ with milestone v1.0 (``SM:475``). Schedule "defined in section Platform Safety Plan below" (``SM:300-302``) is only the issue link – acceptable via milestone.
     - –
   * - SafMP-11 Safety plan updated iteratively to show progress?
     - partly
     - WP status columns are generated by ``:ndf:`` (``SM:420-471``), so status is current. But: plan ``:status: draft`` at release time; "Deviations from Platform Safety Plan" is still the template placeholder (``SM:502-510``) although deviations exist (DFA, FDRs, audit findings open); last substantive change 2026-11-11 (5d0abeb).
     - **F-S10 (major)**: The plan/package is still draft and the deviations section is empty while known deviations exist (F-S3, F-S5, F-S12, `process_description#869 <https://github.com/eclipse-score/process_description/issues/869>`__). Record the deviations and release the plan.

Additional findings on referenced work products (safety package content)

.. list-table::
   :header-rows: 1

   * - Id

     - Finding
     - Evidence
   * - F-S11 (minor)
     - Safety manual realizes the wrong WP: :need:`wp__module_safety_manual` instead of :need:`wp__platform_safety_manual` (the plan lists it under :need:`wp__platform_safety_manual`).
     - ``SAF/platform_safety_manual.rst:25``; ``SM:463-466``
   * - F-S12 (major)
     - Safety manual is ``:status: draft`` although https://github.com/eclipse-score/score/issues/2715 "Get Platform Safety Manual to valid state" was closed 2026-11-12. Content defects: broken link (missing opening backtick) ``:150``; placeholders "tbd link to reference platform specification" ``:103``, "<link to add>" ``:104``; garbled sentence "This will require All the component's …" ``:134-135``; only 4 module safety manuals referenced (``:157-163``) vs 5 feature planning links in ``SM:480-488`` (logging missing).
     - ``SAF/platform_safety_manual.rst``
   * - F-S13 (observation)
     - All platform safety WPs (:need:`doc__score_platform_dfa`, ``…_safety_manual``, three FDRs, the plan) are ``draft``; only the role assignments are ``valid``.
     - ``:status:`` lines in ``SAF/*.rst``, ``SM:17``
   * - F-S14 (observation)
     - Open inspection PRs https://github.com/eclipse-score/score/pull/3502 (ASIL B stakeholder req), https://github.com/eclipse-score/score/pull/3503 (QM stakeholder req), https://github.com/eclipse-score/score/pull/3504 (platform AoU) are all REVIEW_REQUIRED; `score#2465 <https://github.com/eclipse-score/score/issues/2465>`__ task "Initiate/perform Stakeholder Requirements and AoU Inspection" open.
     - gh, 2026-12-10

Result for SafMP_00_01: **not passed** (FDR not performed; plan and package draft; DFA empty).

Re-check of F-S5 on 2026-12-15 (score ``upstream/main`` 50a224ac5b4, after `score PR #3545 <https://github.com/eclipse-score/score/pull/3545>`__ merged 2026-12-15 by
aschemmel-tech, approved by PandaeDo, masc2023, anmittag; process_description ``upstream/main`` 2d56850):
``docs/safety/platform_dfa.rst`` holds the initiator tables (20 applicable, 15 not) and 12 ``plat_saf_dfa`` entries;
:need:`doc__score_platform_dfa` is ``:status: draft``, version 1. 6 entries are ``sufficient: yes``, ``valid``, with
``mitigated_by``; 6 are ``sufficient: no``, ``draft``. Draft with an open mitigation is what :need:`gd_req__saf_attr_status` and
:need:`gd_req__saf_attr_mitigation_issue` require: the DFA is performed and not finished. Mitigation issues:
``exception_memory``, ``dyn_memory`` -> `score#3568 <https://github.com/eclipse-score/score/issues/3568>`__ (open, no assignee, no milestone); ``over_underflow``,
``communication_errors`` -> `score#2655 <https://github.com/eclipse-score/score/issues/2655>`__ (closed by the merge, reopened 2026-12-15); ``wrong_data``, ``shared_lib`` -> none
needed: the mitigation is defined and linked via ``mitigated_by``, insufficient only because the stakeholder requirement
is ``valid_from: v2.0.0`` (:need:`stkh_req__safety__error_reporting`, :need:`stkh_req__safety__asil_consistency_process`), so no new
mitigation is needed (:need:`gd_req__saf_attr_mitigation_issue`), and ``valid_from`` schedules it. Observation for upstream:
step 10 of :need:`gd_guidl__safety_analysis` (``safety_analysis_guideline.rst:107``) asks for an issue for every insufficient
mitigation, stricter than the process requirement; :need:`gd_req__saf_attr_mitigated_by` ("If mitigation has not yet been
implemented, do not use this option") does not say whether a requirement not yet valid counts as implemented. The analysis basis links the v0.8.0 architecture (``:32``)
although it is titled v1.0. ``fdr_reports_safety_analyses_DFA.rst`` is unchanged (template, reviewer placeholder).
F-S5 is reduced to: DFA performed, not finished, conform to the process; not reviewed (FDR).

2. Security plan – :need:`gd_chklst__security_plan` (module_template rows) applied to :need:`doc__score_platform_security_plan`

-------------------------------------------------------------------------------------------------------------------------------

Document under audit: ``SEC`` (``:status: draft``, ``:version: 1``, last change a2d0b8b 2026-10-16), with ``VUL`` (:need:`doc__platform_vulnerability_mgt_plan`, draft v1). Column "PR #3512" says whether open PR https://github.com/eclipse-score/score/pull/3512 (author janis-qorix, CHANGES_REQUESTED by masc2023 2026-12-10 and CryptoNutcase) would resolve the finding.

.. list-table::
   :header-rows: 1

   * - Checklist row id

     - Passed
     - Remarks with evidence
     - Proposed finding
     - PR #3512
   * - SecMP-1 Rationale for security WP tailoring included?
     - no
     - ``SEC:86-96``: :need:`std_wp__isosae21434__org_management_551` listed twice with two different rationales (``:88``, ``:90``); WP-05-05 (cybersecurity audit report, ``org_management_555``) declared integrator responsibility although PD provides it via :need:`wp__process_strategy`/:need:`wp__process_description` (``security_management_guideline.rst:228-231``); assets (``assessment_15332``) and threat scenarios (``15431``) declared integrator work although PD plans platform/feature/component security analysis (``guideline:152-158``); clause 6.4.8 (``prj_management_6481``–``6489``) not tailored although ``gd_guidl__security_tailored`` requires the plan to confirm it; placeholder ``REPLACE_external_standards`` (``:96``).
     - **F-C1 (major)**: Tailoring list incomplete and contradictory to the process description.
     - mostly: removes duplicate 551, drops 555/15332/15431 from integrator list, adds clause-15 split, 6.4.8, FDR and audit tailoring. Remaining: 6481–6489 and ``gd_guidl__security_tailored`` only as literals until dependency ≥ v2.3.2; WP-05-01 still declared irrelevant although process WPs claim it (masc2023 review); ``REPLACE_external_standards`` stays.
   * - SecMP-2 Impact analysis planned for re-use (each release after the first)?
     - partly
     - Same wording as safety: change request only (``SEC:84``).
     - **F-C2 (minor)**: as F-S2.
     - no
   * - SecMP-3 All security management activities defined (incl. formal review and security audit/assessment)?
     - no
     - Formal reviews/audit tailored out in PD (C4) – execution n.a., but the plan must state it. Plan: FDR rows still listed with ``<Link to WP>``/``<automated>`` (``SEC:289-302``); audit row "currently tailored out" (``:304-307``) **contradicts** ``:226-227`` "completeness … determined by Security Audit"; assessment not mentioned. Organisational audit (WP-05-05) not linked.
     - **F-C3 (major)**: Plan does not record the tailoring of formal security reviews, security audit and assessment; release basis contradicts the WP table (``:227`` vs ``:307``).
     - yes for tailoring statement and ``:227`` rewording; open per masc2023: distinguish "no separate security audit" from the retained organisational audit.
   * - SecMP-4 Activities for SW development, integration and verification defined?
     - yes
     - ``SEC:239-245`` -> ``software_development``, ``software_verification``; shared WP list ``SM:330-414`` via ``SEC:266``.
     - –
     - n.a.
   * - SecMP-5 Activities for security analysis (TARA) defined?
     - no
     - No security analysis section; :need:`wp__platform_security_analysis` (PD guideline ``:154``) is not in the WP table (``SEC:271-322``); only an FDR row for "feature's Security Analyses" (``:299-302``); tailoring declares assets/threat scenarios integrator work (``:90-93``). No platform security analysis exists in score.
     - **F-C4 (major)**: Platform security analysis not planned and not present.
     - partly: states that platform/feature/component analysis covers assets, threats, attack paths, feasibility (ref. :need:`gd_guidl__security_analysis`) but adds no WP row/link for :need:`wp__platform_security_analysis`.
   * - SecMP-6 Supporting processes (tool, configuration, change management) defined?
     - yes
     - Tool ``SEC:247-249``, quality ``:256-258``; config/change/documentation via :need:`wp__platform_mgmt` in shared list (``SEC:266`` -> ``SM:356-359``).
     - – (see F-S6)
     - n.a.
   * - SecMP-7 Responsible for all activities documented?
     - no
     - No planning issue/assignee for any security WP (safety has `score#2465 <https://github.com/eclipse-score/score/issues/2465>`__; no security equivalent found); ``SEC:129`` "Project role assignment is done in every feature development Security Plan" contradicts ``RA/platform_security_manager.rst``; ``:167`` "Security managers are elected by rl__project_lead" contradicts the election by PR approval of existing security managers (``RA/platform_security_manager.rst`` "Election").
     - **F-C5 (major)**: No responsible per security activity; role assignment statements contradict the role record.
     - no
   * - SecMP-8 OTS/OSS components planned to be qualified?
     - no
     - Security plan has no OTS/OSS statement. ``VUL:182,195`` (Dependabot, CVE monitoring) covers vulnerability history only; no maintenance status/documentation sufficiency evaluation planned.
     - **F-C6 (minor)**: Plan OTS/OSS component evaluation.
     - no
   * - SecMP-9 Security manager and project lead appointed?
     - partly
     - ``RA/platform_security_manager.rst`` (``:status: valid``): Schu, Häussler. Election section lists only Schu as elector ("elected if the above committers approve") – Schu's own election basis not recorded (nominees may not vote for themselves). Project lead as for safety.
     - **F-C7 (minor)**: Record on what basis the first security manager was elected; align ``SEC:167``.
     - no
   * - SecMP-10 Security plan sufficiently linked to project plan?
     - partly
     - Reporting to TLC per :need:`doc__project_mgt_plan` (``SEC:201-209``), planning per ``project_management`` (``:173-175``); schedule "see linked issues below" (``:235-237``) but no issue is linked; ``need:`` without leading colon at ``:237`` renders as text. Security Management target for v1.0 is ML1 (`score#2276 <https://github.com/eclipse-score/score/issues/2276>`__ table).
     - **F-C8 (minor)**: Link a planning issue/milestone; fix ``:237``.
     - no
   * - SecMP-11 Security plan updated iteratively?
     - no
     - v1 draft, last change 2026-10-16; WP table placeholders ``<Link to WP>``/``<automated>`` (``SEC:286-322``); feature list placeholder ``<link to document for every feature>`` (``:331``); ``REPLACE_processes_introduction`` (``:233``); "See See" (``:231``); tailoring row links the PD **template** :need:`doc__platform_security_plan` instead of :need:`doc__score_platform_security_plan` (``:316``, id defined only in ``process_description/process/folder_templates/platform/docs/security_mgt/platform_security_plan.rst:21``).
     - **F-C9 (major)**: Plan not maintained to show status; wrong self-link.
     - partly: replaces WP-table placeholders by real status ("not produced"/"tailored out"); feature placeholder ``:331``, ``:233``, ``:316`` remain.
   * - SecMP-12 OoC component assumptions documented?
     - partly
     - 28 platform AoUs carry ``:security: YES`` (``score/docs/requirements/platform_assumptions/index.rst``), but :need:`wp__platform_security_manual` is not produced (``SEC:309-312`` placeholder) and nothing compiles them for the integrator.
     - **F-C10 (minor)**: Provide the platform security manual (or state where the security AoUs are delivered).
     - records "not produced" only.
   * - SecMP-13 Activities for SBOM generation defined?
     - yes
     - ``VUL:199-243``: SBOM per platform and module release, sbom-tool, formats, CISA minimum elements; :need:`wp__sw_platform_sbom` in ``SEC:319-322``. Execution: no platform SBOM in score (WP link placeholder).
     - **F-C11 (observation)**: Execution evidence for the v1.0 SBOM missing.
     - records "not produced".
   * - SecMP-14 Regular vulnerability scans of the generated SBOM defined?
     - partly
     - Dependabot/CodeQL continuous scanning of dependencies (``VUL:180-183``) and CVE monitoring (``:195``); but ``:243`` states CVE data is not in the SBOM and is "handled by Dependabot" – no scan of the generated SBOM and no frequency defined.
     - **F-C12 (minor)**: Define scanning of the released SBOM (tool, frequency, owner).
     - partly: adds triggers incl. "vulnerability concerns a component … listed in the SBOM of a supported release" (``VUL`` new "Triggers"), with :need:`std_req__isosae21434__continual_8321`–``8323`` links; frequency/tool still not defined.

Result for SecMP_00_01: **not passed**. PR #3512 would resolve F-C3 (except the organisational-audit distinction) and most of F-C1, and partly F-C4, F-C9, F-C12; it does not address F-C2, F-C5, F-C6, F-C7, F-C8, F-C10. It is blocked by its own dependency: the plan cannot link ``gd_guidl__security_tailored`` until score moves from process description 2.3.1 to ≥ 2.3.2. Its PR description names 2.2.4 as the current dependency; ``MODULE.bazel:56`` says 2.3.1.

3. Independence

---------------

Authorship on score upstream/main 65c1ba3 (``git log --follow --format=%an``; identities merged by person; most commits by others are bulk renames/version bumps).

.. list-table::
   :header-rows: 1

   * - File

     - Main authors (commits)
     - Substantive content by
   * - ``SM`` safety plan
     - Schemmel 31 (aschemmel-git/-tech), Häussler 10 (pandaedo/PandaeDo/Volker Häussler), Schu 9, Ahmann 4, ~20 others 1–2
     - Schemmel (majority, last change 2026-11-11); Häussler d7c7629 "Include review findings" +180, 315ddf7 restructure; Schu tailoring 4b6372f. Ahmann: typo/link fixes only (97eb6b0, e40ca7b, a20cf44, 8528fef).
   * - ``SEC`` security plan
     - Schu 5, Ahmann 2, Häussler 2, Schemmel 2, 3 others
     - Schu: initial plan adef4eb (+454), a2d0b8b. Häussler, Ahmann: link/wording fixes.
   * - ``VUL``
     - Schu 7, Häussler 1, Juranek 1
     - Schu
   * - FDRs (``SAF/fdr_*``)
     - Häussler 4–6 each, Schemmel 2, Schu 0–2, Bachmann 2
     - template copies by Häussler; no review content exists
   * - ``SAF/platform_dfa.rst``
     - 1 each (Schu, Schemmel, Häussler, …)
     - template only; content PR #3545 by Schemmel; changes requested by PandaeDo (Häussler) 2026-12-08 and masc2023
   * - ``SAF/platform_safety_manual.rst``
     - Häussler 6, Schemmel 8, Mittag (last, 2026-12-01), others
     - mixed

Role holders (``RA/``, all ``:status: valid``):

.. list-table::
   :header-rows: 1

   * - Role

     - Holders
   * - Quality manager (:need:`doc__platform_quality_manager`)
     - Markus Schu, Volker Häussler, Philipp Ahmann
   * - Safety manager (:need:`doc__platform_safety_manager`)
     - Alexander Schemmel, Markus Schu, Volker Häussler
   * - Safety engineer (:need:`doc__platform_safety_engineer`)
     - Volker Häussler, Markus Schu
   * - Security manager (:need:`doc__platform_security_manager`)
     - Markus Schu, Volker Häussler
   * - v1.0 safety audit issue `score#2276 <https://github.com/eclipse-score/score/issues/2276>`__
     - assignees masc2023 (Schu), PandaeDo (Häussler)

Observations

1. **Two of three quality managers (Schu, Häussler) are also safety manager, safety engineer and security manager, and both authored substantive content of the plans under audit** (Häussler: safety plan, FDR templates, safety manual; Schu: security plan, vulnerability plan, safety plan tailoring). If either performs this process audit for the safety or security plan, the auditor audits own work and own role.
2. **Philipp Ahmann** is the only QM without a safety/security role and with editorial-only commits on both plans; he is the candidate who is independent of the plans' content.
3. **FDR reviewer independence**: :need:`wf__p_formal_rv` requires an "external" safety manager. All three safety managers have authored the safety plan (Schemmel majority, Häussler +180 lines, Schu tailoring), so no pool member is independent of the plan for its FDR. This is not yet visible only because the FDR has not been performed (F-S3). **F-I1 (major)**: Name an FDR reviewer who has not authored the plan (outside the current pool, or record the independence argument).
4. The v1.0 safety audit issue (`score#2276 <https://github.com/eclipse-score/score/issues/2276>`__) is assigned to the two QM/SM double-role holders.

4. Counts

---------

.. list-table::
   :header-rows: 1

   * - Checklist

     - yes
     - partly
     - no
     - n.a.
     - rows
   * - Safety plan (SafMP-1…11)
     - 4
     - 7
     - 0
     - 0
     - 11
   * - Security plan (SecMP-1…14)
     - 3
     - 5
     - 6
     - 0
     - 14

Formal security review / security audit: tailored out at process level; checked as "tailoring stated in plan" under SecMP-3, execution n.a.

Findings: major F-S3, F-S5, F-S10, F-S12, F-C1, F-C3, F-C4, F-C5, F-C9, F-I1; minor F-S1, F-S2, F-S4, F-S7, F-S8, F-S11, F-C2, F-C6, F-C7, F-C8, F-C10, F-C12; observations F-S6, F-S9, F-S13, F-S14, F-C11, C1–C3.
