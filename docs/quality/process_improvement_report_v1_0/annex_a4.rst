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

Annex A4 – Tool management, problem resolution, change management
=================================================================

Workflow: wf__exe_pltprocess_audit. Auditor role: platform Quality Manager. Date: 2026-12-10.

Baseline:

- score ``65c1ba3b4ea5d830d3571966c155b627f72e6b61`` (2026-12-10). Paths below starting ``score/docs/`` refer to the
  extracted tree; on GitHub: ``https://github.com/eclipse-score/score/blob/65c1ba3b4ea5d830d3571966c155b627f72e6b61/docs/...``
- process_description ``2d56850b67e9fc79ec46301ad8ee677845d2ebfb`` (2026-12-10), paths ``process_description/process/...``
- Issue templates: org-wide ``eclipse-score/.github`` ``.github/ISSUE_TEMPLATE/`` (score has no own templates at 65c1ba3),
  last change ``8001e21`` (2026-10-16). Organisation issue types (API ``orgs/eclipse-score/issue-types``):
  Task, Bug, Feature Request, Epic, Milestone, Product Increment.
- GitHub data (issues, PRs, labels) read on 2026-12-10 via ``gh`` (read-only).

Criteria:

- :need:`gd_chklst__tool_cr_review` v1 (``process_description/process/process_areas/tool_management/guidance/tool_management_checklist.rst:20-114``), rows 1–16
- :need:`gd_chklst__problem_cr_review` v2 (``process_description/process/process_areas/problem_resolution/guidance/problem_resolution_checklist.rst:20-109``), rows 1–17
- :need:`gd_chklst__change_cr_review` v2 (``process_description/process/process_areas/change_management/guidance/change_management_checklist.rst:20-89``), rows 1–11

Method: each row is judged (a) against the plan, where the row concerns the plan/process definition, and (b) against
a sample. For the sample the remarks give one result per item; the verdict is "yes" only if all sampled items
pass, "no" if none passes, otherwise "partly". "n.a." where a row cannot apply to the object.

Limitation: the token used has no ``read:project`` scope, so GitHub Projects dashboard status (part of the status
definition in both the PRP and the CMP) could not be read. Status rows are judged on issue state, state reason,
and linked PR state only.

---

1 Samples
---------

1.1 Tool Verification Reports (TVR) – ``score/docs/score_tools/``
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

"Closed" = status ``evaluated`` (evaluation completed and merged); "open" = status ``draft``. No TVR is in status
``qualified``, ``released`` or ``rejected`` (13 TVRs: 6 evaluated, 7 draft).

.. list-table::
   :header-rows: 1

   * - #

     - Item
     - Status / TCL / tool_version
     - Last change
   * - T1
     - ``doc_tool__doc_as_code`` – `tools_documentation/doc_as_code.rst <https://github.com/eclipse-score/score/blob/65c1ba3b4ea5d830d3571966c155b627f72e6b61/docs/score_tools/tools_documentation/doc_as_code.rst>`__
     - evaluated / LOW / v8.1.2 (v4)
     - `#3451 <https://github.com/eclipse-score/score/pull/3451>`__ 2026-11-10, approved masc2023
   * - T2
     - ``doc_tool__pytest`` – `tools_testing_frameworks/pytest.rst <https://github.com/eclipse-score/score/blob/65c1ba3b4ea5d830d3571966c155b627f72e6b61/docs/score_tools/tools_testing_frameworks/pytest.rst>`__
     - evaluated / LOW / 9.0.3
     - `#2717 <https://github.com/eclipse-score/score/pull/2717>`__ 2026-10-06, approved masc2023
   * - T3
     - ``doc_tool__clippy`` – `tools_static_analysis_code_quality/clippy.rst <https://github.com/eclipse-score/score/blob/65c1ba3b4ea5d830d3571966c155b627f72e6b61/docs/score_tools/tools_static_analysis_code_quality/clippy.rst>`__
     - evaluated / HIGH / 1.90.0
     - `#3122 <https://github.com/eclipse-score/score/pull/3122>`__ 2026-07-27 (attributes only)
   * - T4
     - ``doc_tool__clang_tidy`` – `clang-tidy.rst <https://github.com/eclipse-score/score/blob/65c1ba3b4ea5d830d3571966c155b627f72e6b61/docs/score_tools/tools_static_analysis_code_quality/clang-tidy.rst>`__
     - evaluated / LOW / 19.1.1
     - `#2917 <https://github.com/eclipse-score/score/pull/2917>`__ 2026-05-21, approved masc2023
   * - T5
     - ``doc_tool__clang_format`` – `clang-format.rst <https://github.com/eclipse-score/score/blob/65c1ba3b4ea5d830d3571966c155b627f72e6b61/docs/score_tools/tools_static_analysis_code_quality/clang-format.rst>`__
     - evaluated / HIGH / 19.1.1
     - `#2920 <https://github.com/eclipse-score/score/pull/2920>`__ 2026-05-20, approved masc2023
   * - T6 (open)
     - ``doc_tool__github`` – `tools_vc_cicd/github.rst <https://github.com/eclipse-score/score/blob/65c1ba3b4ea5d830d3571966c155b627f72e6b61/docs/score_tools/tools_vc_cicd/github.rst>`__
     - draft / HIGH / cloud
     - `#3547 <https://github.com/eclipse-score/score/pull/3547>`__ 2026-11-27, approved masc2023
   * - T7 (open)
     - ``doc_tool__bazel`` – `tools_build_development/bazel.rst <https://github.com/eclipse-score/score/blob/65c1ba3b4ea5d830d3571966c155b627f72e6b61/docs/score_tools/tools_build_development/bazel.rst>`__
     - draft / LOW / 8.3.0
     - 91bdea9 2026-06-19
   * - T8 (open)
     - ``doc_tool__qcc`` – `tools_compiler/qcc.rst <https://github.com/eclipse-score/score/blob/65c1ba3b4ea5d830d3571966c155b627f72e6b61/docs/score_tools/tools_compiler/qcc.rst>`__
     - draft / LOW / 8.x
     - 91bdea9 2026-06-19

Plus the tracking epic `eclipse-score/score#3418 <https://github.com/eclipse-score/score/issues/3418>`__ "Tool Verification
for S-CORE v1.0" (type Epic, milestone v1.0, open, created 2026-11-03, no assignee, no labels, no sub-issues, no
linked PRs, all 7 DoD boxes unchecked).

1.2 Problem reports – issue type ``Bug`` in eclipse-score/score
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Only **5** Bug-type issues were closed after 2026-09-01 and only **2** are open in total; all are sampled. The third
open item is #3425, a problem reported outside the Bug type.

.. list-table::
   :header-rows: 1

   * - #

     - Item
     - State
     - Notes
   * - P1
     - `#2943 <https://github.com/eclipse-score/score/issues/2943>`__ Broken links in PMP/Safety Management Plan
     - closed 2026-11-03 by aschemmel-tech
     - label bug, ms v0.8
   * - P2
     - `#3090 <https://github.com/eclipse-score/score/issues/3090>`__ Requirements Inspection finding baselibs – REQ_10_01
     - closed 2026-09-30 by aschemmel-tech (= author = assignee)
     - ms v0.9
   * - P3
     - `#3057 <https://github.com/eclipse-score/score/issues/3057>`__ Improvement of recommended action for check-commit-message
     - closed 2026-09-29 by anmittag
     - no assignee
   * - P4
     - `#3145 <https://github.com/eclipse-score/score/issues/3145>`__ Scrample link is broken in docs
     - closed 2026-09-25 by PandaeDo
     - via PR `#3243 <https://github.com/eclipse-score/score/pull/3243>`__
   * - P5
     - `#3146 <https://github.com/eclipse-score/score/issues/3146>`__ Broken docs reference to Baselibs Safety Manual
     - closed 2026-09-15 by masc2023
     - via PR `#3242 <https://github.com/eclipse-score/score/pull/3242>`__
   * - P6 (open)
     - `#2548 <https://github.com/eclipse-score/score/issues/2548>`__ OS does not follow process description
     - open since 2026-02-05
     - no assignee
   * - P7 (open)
     - `#2582 <https://github.com/eclipse-score/score/issues/2582>`__ Remove empty mitigation_issue from feat_saf_dfa__persistency__execution_blocking
     - open since 2026-02-11
     - linked PR `#2581 <https://github.com/eclipse-score/score/pull/2581>`__ closed unmerged
   * - P8 (open)
     - `#3425 <https://github.com/eclipse-score/score/issues/3425>`__ Orchestrator: fix 3 safety requirement allocation warnings
     - open since 2026-11-03
     - no issue type, not from Bug template

1.3 Change requests – issue type ``Feature Request`` in eclipse-score/score (47 closed, 12 open)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - #

     - Item
     - State
     - Notes
   * - C1
     - `#2787 <https://github.com/eclipse-score/score/issues/2787>`__ [Contribution Request] SOME/IP Communication Stack
     - closed completed 2026-12-09 by LittleHuba
     - label fep
   * - C2
     - `#3261 <https://github.com/eclipse-score/score/issues/3261>`__ Update of AI Platform
     - closed completed 2026-10-26 by author
     - no label, no linked PR
   * - C3
     - `#1418 <https://github.com/eclipse-score/score/issues/1418>`__ Feature Modification Request FEO 1.0
     - closed completed 2026-10-05
     - label ft:feo only
   * - C4
     - `#2310 <https://github.com/eclipse-score/score/issues/2310>`__ Component request: VaJson in S-CORE
     - closed completed 2026-05-19
     - label feature_modification
   * - C5
     - `#3305 <https://github.com/eclipse-score/score/issues/3305>`__ System Monitoring: Driver/Sensor framework
     - closed not planned 2026-10-30
     - rejected, merged into #3340
   * - C6 (open)
     - `#3552 <https://github.com/eclipse-score/score/issues/3552>`__ Kyron executor: ASIL_B → QM
     - open since 2026-11-30
     - implementation PR `#3554 <https://github.com/eclipse-score/score/pull/3554>`__ merged 2026-12-01
   * - C7 (open)
     - `#3417 <https://github.com/eclipse-score/score/issues/3417>`__ Feature Modification – add Fields, remove Signals (Communication)
     - open since 2026-11-03
     - no label, no linked PR
   * - C8 (open)
     - `#2334 <https://github.com/eclipse-score/score/issues/2334>`__ Change: Security & Cryptography
     - open since 2025-12-12, ms v1.0
     - linked only to `process_description#443 <https://github.com/eclipse-score/process_description/issues/443>`__

---

2 Tool Management – gd_chklst__tool_cr_review
---------------------------------------------

Plan: :need:`doc__platform_tool_management_plan` (``score/docs/platform_management_plan/tool_management.rst``), status valid, v1.

.. list-table::
   :header-rows: 1

   * - Row

     - Object
     - Passed
     - Remarks with evidence
     - Proposed finding
   * - 1
     - Plan
     - yes
     - Identification "by its name or UID and its version" ``tool_management.rst:67``; TVR template mandatory ``:74-75``. But section "Tool Management Attributes" (``:59-63``) says "gd_req__tool_attr_uid are implemented as follows:" and is followed by nothing.
     - Minor: empty attribute-implementation section in TMP (``tool_management.rst:59-63``); state how each ``gd_req__tool_attr_*`` is implemented or delete the stub.
   * - 1
     - Sample T1–T8
     - yes
     - All 8 carry a unique ``doc_tool__*`` id (e.g. ``doc_as_code.rst:16``, ``qcc.rst:16``). Tool list ``score_tools_evaluation_list.rst`` maps rows 2a-6, 2b-4, 5a-3 (three different tools: Clang+llvm-cov, Rust llvm-cov, Clang compiler) all to the single report ``doc_tool__clang``.
     - Minor: one TVR covers three tool-list entries; confirm the clang TVR scope covers llvm-cov/profdata for Rust coverage or split it.
   * - 2
     - Plan
     - partly
     - Version is part of identification (``:67``), but the plan does not describe how the documented ``tool_version`` is checked against the version used, although process requires it (:need:`gd_req__tool_version_check`, ``tool_management_reqs.rst:142-153``). Tool list footnote: version "preliminary. Exact version must be derived before every platform release" (``score_tools_evaluation_list.rst:684-685``).
     - Major: TMP does not define the tool-version-match check (:need:`gd_req__tool_version_check`); no evidence it is executed.
   * - 2
     - Sample T1–T8
     - no
     - T1 report ``v8.1.2`` (``doc_as_code.rst:19``), tool list ``7.0.1`` (``score_tools_evaluation_list.rst:67``), score uses ``score_docs_as_code 10.0.0`` (score ``MODULE.bazel:55`` @65c1ba3). T7 report ``8.3.0`` (``bazel.rst:19``), score and reference_integration ``.bazelversion`` = ``8.8.2``. T4/T5 ``19.1.1``, install snippet ``toolchains_llvm 1.4.0`` (``clang-tidy.rst:68``, ``clang-format.rst:63``); logging uses ``toolchains_llvm 1.8.0``, reference_integration ``llvm_version 22.1.7`` (``bazel_common/unified_toolchains.MODULE.bazel:32``, HEAD 2026-12-09). T3 "1.90.0 (see [1])" / ">= 1.90.0", T8 "8.x", T6 "cloud", T2 "9.0.3" with footnote "preliminary" (``pytest.rst`` footnote [1]). No sampled TVR states a version verified against the build.
     - **Major**: tool versions in TVRs do not match the versions used in the v1.0 baseline (docs-as-code 8.1.2/7.0.1 vs 10.0.0; Bazel 8.3.0 vs 8.8.2); TVR evidence does not apply to the tools actually used.
   * - 3
     - Plan
     - partly
     - Plan statuses: ``identified`` (``:81``), ``evaluated`` (``:123``), ``qualified`` (``:147``), ``released`` (``:153``), ``rejected`` (``:156``). Process statuses: draft, evaluated, qualified, released, rejected (:need:`gd_req__tool_attr_status`, ``tool_management_reqs.rst:35-49``; checklist row 3). ``identified`` is not an allowed value; TVRs use ``draft``. Plan itself is valid v1.
     - Minor: TMP status ``identified`` contradicts :need:`gd_req__tool_attr_status` (``draft``); align.
   * - 3
     - Sample T1–T8
     - partly
     - Status defined on all 8. T1, T2, T4 are ``evaluated`` with TCL LOW and qualification pending — consistent. But no TVR in the whole list is ``released``, i.e. none has passed :need:`wf__tool_approve_tool_verification_report` (approved_by :need:`rl__project_lead`, ``tool_management_workflow.rst:85-97``) for v1.0. Epic #3418 DoD box "checked why verification docs are filled but the status is still draft" unchecked.
     - **Major**: 0 of 13 TVRs released for v1.0; tools with TCL LOW (docs-as-code, pytest, clang-tidy, Bazel, QCC, gtest, ITF) are not qualified. Release v1.0 relies on unqualified TCL LOW tools for safety work products.
   * - 4
     - Plan
     - yes
     - Purpose/use cases delegated to the TVR template (``:74-75``; template "Scope and purpose", ``tool_verification_report_template.rst:60-65``, use-case table ``:148-189``).
     - –
   * - 4
     - Sample T1–T8
     - partly
     - Use cases per malfunction given in T1 (``doc_as_code.rst:152ff``, derived from process reqs), T2 (one use case "Run tests and generate test report"), T4/T5 (one generic use case), T6 (13 rows), T7 (15 rows), T8 (7 rows). T3 lists "False-negative/False-positive" as use cases (``clippy.rst:72ff``) – these are malfunctions, not uses. T2, T4, T7 state "requirements must be derived" but none derived (``pytest.rst`` "Requirements and testing aspects", ``clang-tidy.rst:165ff``, ``bazel.rst:296ff``).
     - Minor: T3 use cases are malfunctions; T2/T4/T7 purposes not detailed enough to derive tool requirements (qualification precondition).
   * - 5
     - Plan
     - yes
     - Template section "Inputs and outputs" (``tool_verification_report_template.rst:68-70``).
     - –
   * - 5
     - Sample T1–T8
     - yes
     - Inputs listed in all 8 (e.g. ``clippy.rst:40``, ``clang-tidy.rst:39``, ``github.rst:37ff``, ``qcc.rst:38``).
     - –
   * - 6
     - Plan
     - yes
     - As row 5.
     - –
   * - 6
     - Sample T1–T8
     - yes
     - Outputs listed in all 8 (e.g. ``clang-format.rst`` "Outputs: Formatted source code, Logs"; ``bazel.rst:45-49``).
     - –
   * - 7
     - Plan
     - partly
     - "The configuration of tools is part of the doc__config_mgt_plan" (``:79``); template asks "how the tool is configured in order to be used in safe/secure way" only as a tip (``template:109``).
     - –
   * - 7
     - Sample T1–T8
     - partly
     - Concrete configuration referenced in T3 (``clippy.rst:55`` score_rust_policies), T8 (toolchain snippet ``qcc.rst:63-98``, but ``sha256 = "<SHA256_CHECKSUM>"``, ``version = "0.0.6"`` placeholder), T1 (Bazel/rules_python). T4/T5 name only "Configuration files (e.g. .clang-tidy-\*)" without referencing the baseline ``.clang-tidy`` of score_cpp_policies that the SDP mandates (``software_development.rst:165-168``). T2 "Configuration files"; T6 "configure workflows" generic.
     - Minor: TVR configuration does not reference the configuration actually used (clang-tidy baseline, pytest config).
   * - 8
     - Plan
     - yes
     - Template "Environment" section (``template:120-122``).
     - –
   * - 8
     - Sample T1–T8
     - yes
     - All 8 have an Environment section (e.g. ``doc_as_code.rst:144-150``, ``pytest.rst`` Environment, ``qcc.rst:109``). Content is thin for T3/T4/T5 ("Requires Linux and Bazel build environment").
     - –
   * - 9
     - Plan
     - yes
     - Template "Available information" with links (``template:84-96``).
     - –
   * - 9
     - Sample T1–T8
     - yes
     - Links in all 8 (e.g. ``clang-tidy.rst`` official repo/doc, ``github.rst:52-60``, ``qcc.rst:54-57``). T1 links to docs-as-code v8.1.2 pages while v10.0.0 is used (see row 2).
     - –
   * - 10
     - Plan
     - yes
     - Template tip "tool usage constraints/limitations" (``template:96``).
     - –
   * - 10
     - Sample T1–T8
     - partly
     - Explicit "Usage constraints" in T6 (``github.rst:56-59``), T7 (``bazel.rst:67-69``), T4 scope ("not used ... as a safety measure", ``clang-tidy.rst:33-35``), T5 scope. None in T1, T2, T3, T8 (T8 refers to QCC safety manual only in qualification section).
     - Minor: usage constraints missing in T1, T2, T3, T8.
   * - 11
     - Plan
     - yes
     - Step 1 "Based on the found malfunctions" (``:103``); qualification analyses "(to be added, after Safety/Security Analyses have been merged)" (``:145``).
     - Minor: open marker ``tool_management.rst:145`` without owner/trigger.
   * - 11
     - Sample T1–T8
     - yes
     - Malfunction tables in all 8 (T2 7 rows, T3 2, T4 3, T5 2, T6 13, T7 15, T8 7). T3 malfunctions are classes (false negative/positive) not tool malfunctions per use.
     - –
   * - 12
     - Plan
     - yes
     - Threats considered in Steps 1–2 (``:103``, ``:110-112``).
     - –
   * - 12
     - Sample T1–T8
     - no
     - Only T1 has a threat analysis (one threat "source tampering", ``doc_as_code.rst:286-313``). T2–T8 security tables are entirely ``TBD`` (``pytest.rst:188-192``, ``clippy.rst:124-127``, ``clang-tidy.rst:149-152``, ``clang-format.rst:130-133``, ``github.rst:233-236``, ``bazel.rst:281-284``, ``qcc.rst:202-205``). Across all 13 TVRs, 12 have the security table ``TBD``. All of T2–T8 except clang have ``security_affected: YES``. T3 security section titled "security evaluation of Rustfmt" (``clippy.rst:111``).
     - **Major**: security evaluation (threats) not performed for 12 of 13 TVRs, yet T2–T5 are in status ``evaluated`` (approved by committer/safety/security manager per :need:`wf__tool_evaluate_tool`). ISO/SAE 21434 5.4.5 claim of the template (:need:`gd_temp__tool_management_verif_rpt_template`) not evidenced.
   * - 13
     - Plan
     - yes
     - Tool impact YES/NO defined (``:101-106``).
     - –
   * - 13
     - Sample T1–T8
     - partly
     - Impact per malfunction given in all 8 (safety). Inconsistencies: T4 scope says "safety and security impact of Clang-Tidy is NO" (``clang-tidy.rst:35``) while malfunction 1 impact = yes, TCL LOW, ``safety_affected: YES``. T3 ``safety_affected: YES`` (``clippy.rst:21``) while all malfunctions impact = no. Security impact missing (row 12).
     - Minor: contradictory impact statements in T3 and T4.
   * - 14
     - Plan
     - yes
     - Step 2 measures/controls (``:110-112``).
     - –
   * - 14
     - Sample T1–T8
     - partly
     - Safety measures named in T1, T2 ("(implicit) Check test run status", review), T5 ("Compile source code after formatting"), T6, T7, T8. Security controls only in T1 (PR review).
     - (covered by row 12 finding)
   * - 15
     - Plan
     - yes
     - Step 2 detection YES/NO (``:113-114``).
     - –
   * - 15
     - Sample T1–T8
     - partly
     - Safety detection per malfunction in all 8; security detection only in T1.
     - (covered by row 12 finding)
   * - 16
     - Plan
     - yes
     - TCL rule (``:118-121``).
     - –
   * - 16
     - Sample T1–T8
     - partly
     - TCL attribute set on all 8, consistent with the safety tables for T1, T2, T4, T5, T7, T8 (min of rows). T6 GitHub ``tcl: HIGH`` with all rows high, but security not evaluated. T3 HIGH consistent. Because the security evaluation is missing (row 12), the TCL of T2–T8 is based on safety only, contrary to the plan's step 1 "malfunctions or threats".
     - (covered by row 12 finding)
   * - –
     - Execution, version attribute
     - no
     - T6 GitHub: use case added in `#3547 <https://github.com/eclipse-score/score/pull/3547>`__ (significant change) but ``:version: 1`` (``github.rst:18``) unchanged; :need:`gd_req__tool_attr_need_version` (``tool_management_reqs.rst:51-62``) requires increment.
     - Minor: TVR ``version`` not incremented on change (T6).
   * - –
     - Execution, completeness of identification
     - no
     - Tool list: 21 tools "Relevant YES", 6 without TVR (``<link tbd>``): clang-analyzer (``:170``), CodeQL (``:186``), gcovr (``:194``), Ferrocene (``5b-1``, ``:598``), Rust standard (``5b-2``, ``:606``), GitHub Actions (``6-3``, ``:647``). Epic #3418 lists clang-analyzer, CodeQL, gcovr, GitHub Actions but **not Ferrocene/Rust**, has no assignee and no linked work after 5 weeks. Tool list itself ``:status: draft`` (``score_tools_evaluation_list.rst:17``).
     - **Major**: 6 relevant tools without TVR for v1.0, including the Rust compiler (Ferrocene) used for ASIL code; #3418 does not cover Ferrocene/Rust, is unassigned and shows no progress.

---

3 Problem Resolution – gd_chklst__problem_cr_review
---------------------------------------------------

Plan: :need:`doc__platform_problem_resolution_plan` (``score/docs/platform_management_plan/problem_resolution.rst``),
**status draft**, v1 (``:17``). Issue template: ``eclipse-score/.github/.github/ISSUE_TEMPLATE/5_Bug.yml`` (referred to
below as Bug.yml). Process template: :need:`gd_temp__problem_template` v2 (``problem_resolution_template.rst``).

.. list-table::
   :header-rows: 1

   * - Row

     - Object
     - Passed
     - Remarks with evidence
     - Proposed finding
   * - –
     - Plan status
     - no
     - ``:status: draft`` (``problem_resolution.rst:17``) at the v1.0 baseline; per :need:`doc__documentation_mgt_plan` "Draft: ... not completed" (``documentation_management.rst:69-70``). Same for ``vulnerability_management.rst:16``.
     - **Major**: Problem Resolution Plan (and Vulnerability Management Plan) not released for v1.0.
   * - 1
     - Plan
     - partly
     - Template mandated (``:75``); plan says it "is automatically included in the ISSUE **Problem Report**" (``:77-79``) – the issue template is named ``Bug`` (Bug.yml:14). Plan names fields that do not exist in Bug.yml: "Affected Version part" (``:141-142``), "Expected Closure Version part" (``:186``), "ASIL classification part" (``:183``); Bug.yml has "First/Last Affected Release", "Expected Fixed Release", no ASIL field (Bug.yml:87-135).
     - Minor: PRP describes an outdated issue template (names and fields).
   * - 1
     - Sample P1–P8
     - partly
     - P1–P5 created from Bug.yml (sections present). P6, P7 from an older template ("Affected Version", "Expected Closure Version", "ASIL classification"). P8 #3425 is a problem (safety components without allocated safety requirements) but raised without type and without the Bug template ("What/Acceptance Criteria/How").
     - Minor: safety-related problem #3425 not handled as Problem Report.
   * - 2
     - Plan
     - partly
     - Bug.yml lacks process-template topics: submitter (implicit GitHub author), **stakeholder**, **detection version**, urgency, **Problem closure where safety is affected**, **Problem escalations** (``problem_resolution_template.rst:118-216``). Only Description and Classification are ``required: true`` (Bug.yml:28-29, 85-86).
     - **Major**: Bug issue template does not implement :need:`gd_temp__problem_template` v2 (no stakeholder, detection version, safety-closure rationale, escalation fields).
   * - 2
     - Sample P1–P8
     - no
     - P3 Analysis results and Solution ``_No response_``; P2, P3, P4, P5 "How to reproduce"/"Supporting Information" empty or partly; P7 Solution body is the fix proposal only; P6 Solution "tbd."; P1 "Problem notifications" absent (created before 8001e21). None of P1–P8 has all template topics filled.
     - Major (see row 2 plan).
   * - 3
     - Plan
     - yes
     - UID = issue number (``:90``).
     - –
   * - 3
     - Sample P1–P8
     - yes
     - Issue numbers.
     - –
   * - 4
     - Plan
     - yes
     - Title = issue title (``:124``).
     - –
   * - 4
     - Sample P1–P8
     - yes
     - All titles describe the problem.
     - –
   * - 5
     - Plan
     - yes
     - Status mapping (``:92-122``).
     - –
   * - 5
     - Sample P1–P8
     - partly
     - Closed items: P1–P5 state ``closed/completed``. P1 closed 2026-11-03, 5 months after the fix was needed, with milestone v0.8 still set although v0.8 was released earlier. P7 open although the affected need no longer exists in score docs (``grep execution_blocking score/docs`` = no hit) and its PR #2581 was closed unmerged; expected closure 0.5 long passed. Projects status not readable (limitation).
     - Minor: stale problem status (P7 obsolete but open; P1 milestone not maintained).
   * - 6
     - Plan
     - no
     - Submitter attribute not mapped in the PRP (no occurrence of "submitter" in ``problem_resolution.rst``); template requires it (``problem_resolution_template.rst:39-43``).
     - Minor: map submitter (GitHub author) in the PRP.
   * - 6
     - Sample P1–P8
     - yes
     - GitHub author recorded on all (e.g. P1 masc2023, P4 nicu1989).
     - –
   * - 7
     - Plan
     - yes
     - ``:126-139``.
     - –
   * - 7
     - Sample P1–P8
     - partly
     - Description present on all; root cause/impact recorded in P1, P2, P4, P5, P7, P8; not in P3 (request for improved hint), P6 ("For example required component requirements are missing").
     - –
   * - 8
     - Plan
     - partly
     - Stakeholder = Assignees (``:154-156``), with "(under discussion, compare #870)".
     - –
   * - 8
     - Sample P1–P8
     - partly
     - Assignee set: P1, P2, P8. No assignee: P3 (question "which team ... you are assigning the bug?" 2026-07-06 unanswered), P4, P5, P6 (question "who is in charge?" 2026-03-12, answer names a person, nobody assigned since), P7.
     - Minor: problem reports without responsible stakeholder (P3–P7).
   * - 9
     - Plan
     - yes
     - Category (``:177-183``); Safety/Security Manager confirmation (``:151-152``, ``:244-245``).
     - –
   * - 9
     - Sample P1–P8
     - no
     - All Bug-template items have both category boxes unticked; no Safety/Security Manager confirmation or disconfirmation recorded in any of P1–P8. P5 concerns the **platform safety manual** (``docs/safety/platform_safety_manual.rst``), P1 the **Safety Management Plan**, P2 a stakeholder-requirement inspection finding, P8 safety-relevant components without safety requirements – each a candidate for safety relevance.
     - **Major**: safety/security relevance of problem reports is not confirmed/disconfirmed by the Safety/Security Manager (:need:`gd_req__problem_attr_safety_affected`), including problems in safety work products.
   * - 10
     - Plan
     - partly
     - Classification identifiers (``:158-174``), table column "Label" with ``minor``…``blocker``; none of these labels exists in eclipse-score/score (65 labels, API 2026-12-10). The value comes from the template dropdown.
     - Minor: PRP refers to non-existent labels.
   * - 10
     - Sample P1–P8
     - partly
     - P1–P7 classified (all Minor). P8 unclassified. P5 (safety manual reference broken) classified Minor; template note "In case of doubt, a safety or security relevant problem shall always classified as blocker" (``problem_resolution_template.rst`` classification note) not considered.
     - –
   * - 11
     - Plan
     - partly
     - ``:141-146`` require first/last affected versions; detection version not mentioned; Bug.yml has no detection-version field.
     - (covered by row 2 finding)
   * - 11
     - Sample P1–P8
     - partly
     - First/last affected given in P1–P5 (mostly "not released (main)"); P6/P7 one "Affected Version"; P8 none. Detection version recorded in none.
     - –
   * - 12
     - Plan
     - yes
     - ``:186-187``.
     - –
   * - 12
     - Sample P1–P8
     - partly
     - Set in P1–P7. P1 expected 0.8, closed after v0.8; P7 expected 0.5, still open; P8 none.
     - –
   * - 13
     - Plan
     - yes
     - Solution part (``:148``), effectiveness check at closure (``:292-293``).
     - –
   * - 13
     - Sample P1–P5 (closed)
     - partly
     - P4, P5 solved by merged PRs with approvals (#3243, #3242); P2 by PRs #3093, #3295 (linked); P3 by PR #3244 (linked via cross-reference, issue Solution empty). P1: no PR linked, closure comment "links corrected" only. Effectiveness verification not recorded in any (only PR merge).
     - Minor: P1 closed without evidence of the implemented measure.
   * - 14
     - Plan
     - no
     - No escalation rule in the PRP; process template has "Problem escalations" (``problem_resolution_template.rst:210-216``), checklist row 14 asks for escalation to Safety/Security Manager.
     - Minor: PRP defines no escalation for overdue/pending problems.
   * - 14
     - Sample P6–P8 (open)
     - no
     - P6 open 10 months, P7 open 10 months past expected closure 0.5, no escalation recorded; P8 no escalation needed yet (1 month).
     - (covered above)
   * - 15
     - Plan
     - yes
     - Notification rules ``:130-135``, ``:249-262``.
     - –
   * - 15
     - Sample P1–P8
     - no
     - P1–P7 created before the "Problem notifications" field existed (8001e21, 2026-10-16) and record nothing on notification; P8 (after) not on Bug template. P5 (platform safety manual) and P1 (Safety Management Plan) would need an explicit statement.
     - Minor: notification decision not recorded (no sample after template change available).
   * - 16
     - Plan
     - yes
     - ``:295-299``.
     - –
   * - 16
     - Sample P1–P8
     - n.a.
     - No sampled item is marked safety-affected (see row 9 – classification itself is the gap).
     - –
   * - 17
     - Plan
     - yes
     - ``:298-299`` (:need:`gd_req__problem_check_safety_rationale`); Bug.yml has no field for it (row 2).
     - –
   * - 17
     - Sample P1–P8
     - n.a.
     - As row 16.
     - –
   * - –
     - Execution, closure independence
     - partly
     - :need:`gd_req__problem_check_closing`: closed manually by a committer. P2 opened, assigned, implemented (PR #3093 author) and closed by the same person; P1 implemented and closed by the assignee. P4, P5 closed by a code owner not the implementer.
     - Observation: no independent closure check for P1, P2 (PRP ``:289-293`` requires the Committer to check effectiveness).
   * - –
     - Execution, volume
     - –
     - Only 7 Bug-type issues touched in 2026-09..12 in the platform repo; problems are mostly tracked in module repos (PRP ``:310-313`` permits this). Platform sample therefore covers only the platform repo.
     - Observation: extend the audit sample to module repositories for v1.0.

---

4 Change Management – gd_chklst__change_cr_review
-------------------------------------------------

Plan: :need:`doc__platform_change_management_plan` (``score/docs/platform_management_plan/change_management.rst``), status
valid, v3. Issue templates ``1a_FeatureRequest.yml``, ``1b_ComponentenRequest.yml`` (eclipse-score/.github).

.. list-table::
   :header-rows: 1

   * - Row

     - Object
     - Passed
     - Remarks with evidence
     - Proposed finding
   * - 1
     - Plan
     - partly
     - Feature/Component Request templates mandated (``:97-100``, ``:358-362``); ISSUE templates "Feature Request" / "Component Request" (``:107-111``). Both issue templates link to the **Decision Record** template instead of the feature/component request templates (1a/1b "Use following template within a PR ... Change Management Decision Record Template"). ``1b`` sets ``type: 'Component Request'``, but the organisation has **no issue type "Component Request"** (types: Task, Bug, Feature Request, Epic, Milestone, Product Increment; 0 issues of that type org-wide).
     - **Major**: CR type "Component/Component Modification" cannot be recorded as the CMP defines (``change_management.rst:146-151``, ``:308``): issue type does not exist, labels ``component_request``/``component_modification`` do not exist in score (labels list 2026-12-10).
   * - 1
     - Sample C1–C8
     - partly
     - Template used: C2, C5, C6 (Component template, recorded as type Feature Request), C7. Not used: C1 (contribution-request text), C3 (checklist only), C4 (own table, comment by masc2023 2025-12-17 "does not follow Process"), C8 (older template).
     - Minor: 4 of 8 CRs not on the CR template.
   * - 2
     - Plan
     - yes
     - Attribute mapping ``:246-321``.
     - –
   * - 2
     - Sample C1–C8
     - partly
     - Complete: C6. Gaps: C2 impact "None because there is no implementation there", no safety/security box ticked (not even "none"); C3 none of the fields; C4 "Impact Analysis todo(insert link)"; C5 impact "NA" with Safety and Security Analysis ticked as expected changes while relevance = none; C7 impact present but security not addressed; C1 no fields.
     - Major (with row 6).
   * - 3
     - Plan
     - yes
     - UID = issue number (``:250``).
     - –
   * - 3
     - Sample C1–C8
     - yes
     - Issue numbers.
     - –
   * - 4
     - Plan
     - yes
     - ``:284``.
     - –
   * - 4
     - Sample C1–C8
     - yes
     - Titles state the change.
     - –
   * - 5
     - Plan
     - yes
     - Date = issue creation, starting version = base commit of linked PR (``:291-294``), reason/description (``:286-289``).
     - –
   * - 5
     - Sample C1–C8
     - partly
     - Date and description on all. Starting version only derivable where a PR is linked: C1 (`communication#1498 <https://github.com/eclipse-score/communication/issues/1498>`__ open), C4 (#2358 closed), C6 (#3554). C2, C3, C5, C7, C8 have no linked PR, so the starting version is not identifiable. Reason stated in C2, C6, C7, C8.
     - Minor: starting version not identifiable for CRs without linked PR.
   * - 6
     - Plan
     - partly
     - Impact Analysis Template "should be used, if applicable" (``:99-100``, ``:361-362``), whereas :need:`gd_req__change_attr_impact_description` makes the analysis content (affected elements, interfaces, connected elements, parties, schedule) mandatory (``change_management_reqs.rst`` description req).
     - Minor: CMP makes the impact analysis optional; process requires its content.
   * - 6
     - Sample C1–C8
     - partly
     - Full impact analysis (elements, interfaces, connected elements, WPs requiring modification, parties): C6 only. Partial: C7 (platform/safety/licence, no interfaces), C8 ("only the feature requirements ... affected"). None/placeholder: C1, C2, C3, C4, C5.
     - **Major**: impact analysis missing or placeholder in 5 of 8 CRs, incl. closed C2 (requirements change, ASIL not stated) and C4 (ASIL_B component).
   * - 7
     - Plan
     - yes
     - ``:298-306`` (none/safety/security + ASIL QM/ASIL_B).
     - –
   * - 7
     - Sample C1–C8
     - partly
     - Set: C4 (Safety, ASIL_B), C5 (none, QM), C6 (Safety, QM), C7 (Safety, ASIL_B), C8 (Security, QM). Missing: C1, C3, C2 (ASIL QM but no relevance box). "Safety/Security experts must confirm or deny" (``:405-406``): confirmation recorded in none; C6: safety manager pool member approved PR #3554 (PandaeDo) – implicit only. C7 Communication feature (ASIL_B) "Security ... analysis done on implemented architecture" without security box.
     - Major: safety/security relevance not confirmed by Safety/Security Manager in any sampled CR (``change_management.rst:405-406``).
   * - 8
     - Plan
     - partly
     - Types and labels (``:131-155``); component types not implementable (row 1).
     - (row 1 finding)
   * - 8
     - Sample C1–C8
     - partly
     - Label correct: C5 feature_request, C8 feature_modification. Wrong: C4 is a component request labelled ``feature_modification``. Missing label: C1 (only fep), C2, C3, C6 (component modification), C7 (feature modification).
     - Minor: CR type label missing/wrong in 6 of 8.
   * - 9
     - Plan
     - partly
     - "Expected Changes of work products" part (``:312-314``) – checkboxes of WP categories, not links; distinction affected vs requiring modification not provided by the template.
     - Minor: CMP/template do not provide links to affected WPs (:need:`gd_req__change_attr_affected_wp`).
   * - 9
     - Sample C1–C8
     - partly
     - Links to affected WPs: C6 (needs ids, PR #3554, `kyron#185 <https://github.com/eclipse-score/kyron/issues/185>`__/#186), C8 (feature page links), C2/C3/C7 none (categories only), C4 PR link only, C1 feature page link.
     - –
   * - 10
     - Plan
     - partly
     - Assignee mapped (``:319-321``); **due date** only through Expected Implementation Version (``:316-317``); no rule for who records it at acceptance.
     - Minor.
   * - 10
     - Sample C1–C8
     - partly
     - Assignee set: C1, C2, C4, C7, C8. None: C3, C5 (rejected – n.a.), C6. Due date: C2 "2.0", C4 "1.0", C6/C7/C8 "1.0"; C8 has milestone v1.0 but is still open 2 days before the baseline date, with only an open process_description issue linked. Acceptance decision recorded: C1 (FT decision 2026-12-07 with minutes link), C4 (FT meeting notes link), C5 (rejection with reason). Not recorded: C2, C3, C6, C7, C8.
     - **Major**: accept/reject decision not documented for C2, C3, C6, C7, C8 (``change_management.rst:405``); C6 implementation PR #3554 merged 2026-12-01 while the CR and its dependency #3557 are still open without a recorded decision.
   * - 11
     - Plan
     - partly
     - Verification methods/schedule only via the optional Impact Analysis Template (``:105``); no issue field. Closure requires verification "successful" (``:441-442``).
     - Minor.
   * - 11
     - Sample C1–C8
     - partly
     - Verification method stated: C6 ("docs-as-code checks; review by Safety Manager"), C7 ("requirements inspection template"). Schedule: C6 ("before Kyron reaches Experimental maturity"), C7 ("1-2 days"), C8 ("3d"). None in C1–C5.
     - –
   * - –
     - Execution, closure
     - no
     - ``:421-445``: close only when all linked ISSUEs/PRs closed or merged and verification successful. C1 closed 2026-12-09 with linked PRs still open (`communication#1498 <https://github.com/eclipse-score/communication/issues/1498>`__, `#1671 <https://github.com/eclipse-score/communication/issues/1671>`__, `#1672 <https://github.com/eclipse-score/communication/issues/1672>`__, inc_someip_gateway#435) and DoD box "Consensus ... within 4 weeks" unchecked. C2 closed by its author, no linked PR, no review. C3 closed without comment or linked PR (sub-issue #1464 closed).
     - **Major**: CRs closed without the closure conditions of the CMP (C1, C2, C3).

---

5 Brief observations (no dedicated checklist, no verdict)
---------------------------------------------------------

5.1 Documentation Management Plan (``documentation_management.rst``, valid v4)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Lifecycle draft/valid (``:66-70``): at the v1.0 baseline 98 ``document`` needs in score are ``draft``, 62 ``valid``
  (grep of ``:status:`` after ``.. document::`` in ``score/docs``). In ``platform_management_plan/``, 7 of 15 documents are
  draft: safety_management, problem_resolution, vulnerability_management, security_management, release_management,
  glossary, index. A v1.0 release with draft safety, security and problem-resolution plans contradicts "Valid: The
  document is completed and approved".
- Review rule "at least by one CODEOWNER who is not the author" (``:76-77``): observed in all sampled tool PRs
  (#3547, #3451, #2717, #2917, #2920 approved by masc2023, a CODEOWNER of ``/docs/score_tools/`` per CODEOWNERS; author
  differs). Approval is single-person; the TVR workflow :need:`wf__tool_evaluate_tool` requires committer, safety manager
  and security manager – one person holding all three roles approved; the record does not state in which role.
- "Approver/Reviewer generated automatically during the documentation build" (``:58-61``): not verifiable from source
  without a build; no such attribute appears in the RST sources.

5.2 Software Development Plan (``software_development.rst``, valid v1)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- "clang-tidy shall be executed in the CI of each module" and each module maintains its own ``.clang-tidy``
  (``:165-168``): ``.clang-tidy`` present in baselibs, communication, persistency, lifecycle, logging; a CI step running
  clang-tidy was found in baselibs (``lint.yml``), communication, logging (``clang_tidy.yml``); **not found** in lifecycle
  workflows (``_codeql.yml``, ``_iwyu.yml``, ``on-pr.yml`` …) nor directly in persistency (reusable ``static-analysis.yml``
  runs "Clippy via Bazel build" with config ``lint``; clang-tidy inclusion not evident).
- "Each module shall run Clippy in its CI via the ``clippy_strict`` aspect ... fail_on_violation=true" (``:178-181``):
  lifecycle runs Clippy via ``actions-rs/toolchain`` + cargo in ``on-pr.yml`` (cargo, not the Bazel aspect, and the plan
  states Cargo ``[lints]`` are not applied to Bazel builds); logging has Rust code (``//score/mw/log/rust/...``) but no
  Clippy workflow was found. Module repos read at HEAD 2026-12-10, not pinned to the reference integration.
- Toolchain versions in the SDP-referenced toolchains (GCC 12.2.0 and 15.3.0 in baselibs, QNX SDP 8.0.4) vs TVR gcc
  "12.x", qcc "8.x": the TVRs do not cover GCC 15.3.0.

5.3 Vulnerability Management Plan (``vulnerability_management.rst``, **draft** v1)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Confidential reporting via "GitHub private vulnerability reporting" (``:110-115``): API
  ``repos/eclipse-score/score/private-vulnerability-reporting`` returns ``{"enabled":false}`` for the platform repo.
- Labels ``security``, ``vulnerability`` and severity labels (``:119``, ``:379`` "T.B.D.") do not exist in score.
- "Dependencies are continuously monitored ... automated tools" (``:84``), Dependabot (``:182``): score
  ``.github/dependabot.yml`` covers github-actions, pip and docker only, not the Bazel module dependencies
  (``MODULE.bazel``) that carry the platform's dependency graph; 0 open Dependabot alerts, 0 open code-scanning alerts.
- Tool setup tracked in `#2640 <https://github.com/eclipse-score/score/issues/2640>`__ "Setup Tools/Documentation for
  vulnerability Management" – open since 2026-03-02, milestone v1.0.

---

6 Verdict counts
----------------

.. list-table::
   :header-rows: 1

   * - Checklist

     - yes
     - partly
     - no
     - n.a.
     - Total
   * - Tool (rows 1–16 × plan/sample + 2 execution rows)
     - 19
     - 11
     - 4
     - 0
     - 34
   * - Problem (rows 1–17 × plan/sample + plan status + closure-independence row)
     - 13
     - 14
     - 7
     - 2
     - 36
   * - Change (rows 1–11 × plan/sample + 1 execution row)
     - 7
     - 15
     - 1
     - 0
     - 23
   * - **Total**
     - **39**
     - **40**
     - **12**
     - **2**
     - **93**

(The "volume" observation row in section 3 carries no verdict and is not counted.)

7 Proposed findings (consolidated)
----------------------------------

Major

1. TM-1: TVR tool versions do not match the versions used (docs-as-code 8.1.2/7.0.1 vs 10.0.0; Bazel 8.3.0 vs 8.8.2);
   :need:`gd_req__tool_version_check` not defined in TMP nor executed.
2. TM-2: 0 of 13 TVRs released; TCL LOW tools (docs-as-code, pytest, clang-tidy, Bazel, QCC, gtest, ITF) not qualified
   for v1.0.
3. TM-3: Security evaluation ``TBD`` in 12 of 13 TVRs; four of them nevertheless ``evaluated``.
4. TM-4: 6 relevant tools without TVR (incl. Ferrocene/Rust compiler); epic #3418 omits Ferrocene/Rust, unassigned,
   no progress.
5. PR-1: Problem Resolution Plan (and Vulnerability Management Plan) in status draft at v1.0.
6. PR-2: Bug issue template does not implement :need:`gd_temp__problem_template` v2 (stakeholder, detection version,
   safety-closure rationale, escalation missing); template topics incomplete in all sampled reports.
7. PR-3: Safety/security relevance of problem reports never confirmed/disconfirmed by the Safety/Security Manager,
   including problems in the platform safety manual and Safety Management Plan.
8. CM-1: Component CR type not implementable (no issue type "Component Request", no ``component_*`` labels); issue
   templates link the Decision Record template instead of the request templates.
9. CM-2: Impact analysis missing or placeholder in 5 of 8 sampled CRs.
10. CM-3: Accept/reject decision and Safety/Security confirmation not documented (C2, C3, C6, C7, C8); #3554
    implemented before a recorded decision on #3552.
11. CM-4: CRs closed without the CMP closure conditions (C1 with open linked PRs, C2/C3 without PR or review).

Minor: TMP empty attribute section and ``identified`` status; open marker ``tool_management.rst:145``; T3/T4
contradictory impact; TVR ``version`` not incremented (T6); missing usage constraints; PRP outdated template names,
non-existent labels, no submitter mapping, no escalation rule; stale problem status (P1, P7); problem reports
without stakeholder; CMP impact analysis "if applicable"; CR labels missing/wrong; no links to affected WPs / due
date / verification schedule fields.
