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

Annex A7 – Modules at v1.0.0: work products and quality criteria
================================================================

Evidence for section 3.3 and 3.4 of the process improvement report. Source: the published documentation of
reference_integration ``v1.0.0`` (gh-pages ``v1.0.0/``: ``needs.json``, ``coverage_summary.json``,
``static_analysis_summary.json``, ``metrics.json``), built with docs-as-code 10.0.0; the module safety plans at the
versions pinned in ``known_good.json`` of ``v1.0.0``. Counted on 2026-12-15.

1. Integrated versions

----------------------

.. list-table::
   :header-rows: 1

   * - Module

     - Version
     - Maturity (``mod`` need)
     - Maturity set by
     - Module safety plan
   * - Platform (score)
     - 0.8.0 (f6eda5f, 2026-12-11)
     - –
     - –
     - platform safety plan, draft
   * - Baselibs
     - 0.3.0
     - preview
     - reference_integration patch ``006-maturity-preview.patch``
     - yes
   * - Persistency
     - 1.0.0
     - preview
     - reference_integration patch ``007-maturity-preview.patch``
     - yes
   * - Lifecycle
     - 0.12.1
     - preview
     - module
     - yes
   * - Logging
     - 0.2.11
     - preview
     - module
     - yes
   * - Kyron
     - 1.0.1
     - experimental
     - module
     - yes
   * - Crypto
     - 0.1.0
     - experimental
     - module
     - yes, component set unfilled template
   * - Time
     - 0.5.1
     - experimental
     - module
     - no
   * - Diagnostics
     - 0.6.1
     - experimental
     - module
     - no
   * - Communication
     - 0.7.0
     - – (no ``mod`` need in the build)
     - –
     - no (in the build)
   * - Configuration Management
     - 0.3.8
     - – (no ``mod`` need in the build)
     - –
     - no

The platform release note ``release_note_score_v1_0.rst`` states the maturity of no module; its module table has no
maturity column. score 0.8.0 does not contain `score PR #3580 <https://github.com/eclipse-score/score/pull/3580>`__ (release types) or #3545 (platform DFA content): in
the release, :need:`doc__score_platform_dfa` is the template (0 ``plat_saf_dfa`` needs).

2. Component work products

--------------------------

Expected: the work products of the component sets in the module safety plan (inspection of requirements,
architecture and implementation, component DFA, component FMEA), with the tailoring stated there. Without a module
safety plan: the process default, three inspections per component, DFA and FMEA in addition for an ASIL B
component. Present: a ``document`` need that realizes the work product. Valid: its ``:status:`` is ``valid``.

.. list-table::
   :header-rows: 1

   * - Module (maturity)

     - Basis
     - Expected
     - Present
     - Valid
     - Verification overview showed
   * - Baselibs (preview)
     - plan: 11 component sets
     - 55
     - 50
     - 14
     - 45/95
   * - Persistency (preview)
     - plan: 1 set
     - 5
     - 5
     - 2
     - 0/5
   * - Lifecycle (preview)
     - plan: 2 sets
     - 10
     - 10
     - 0
     - 10/10
   * - Logging (preview)
     - plan: 1 set, architecture inspection tailored out
     - 4
     - 4
     - 0
     - 6/20 (feature row incl. Baselibs)
   * - Kyron (experimental)
     - plan: 2 sets, DFA and FMEA tailored out (QM)
     - 6
     - 6
     - 0
     - 3/5
   * - Crypto (experimental)
     - plan: 1 set for 4 components
     - 5
     - 5
     - 0
     - 0/15
   * - Time (experimental)
     - no plan: 3 ASIL B + 1 QM component
     - 18
     - 8
     - 0
     - 9/20
   * - Diagnostics (experimental)
     - no plan: 3 QM components
     - 9
     - 0
     - 0
     - 0/20
   * - **Total**
     - 
     - **112**
     - **88**
     - **16**
     - 73/190

Details:

- Persistency ``comp__persistency_kvs``: requirements inspection ``invalid``; architecture and implementation
  inspection ``draft``; DFA and FMEA ``valid``.
- Baselibs: valid are 4 of bitmanipulation and of result, 2 of utils, the architecture inspection of concurrency,
  containers, filesystem and safecpp; all 11 implementation inspections are ``draft``. vajson has a set in the plan
  and no document. The plan links the implementation inspection of SafeCpp to ``doc__safecpp_arc_inspection``
  (``doc__safecpp_impl_inspection`` exists). OSAL has five documents and no set in the plan.
- Baselibs tailoring, three sources that disagree:

  - module safety plan: sets for bitmanipulation, concurrency, containers, filesystem, log_frontend, result,
    safecpp, static_reflection, utils, json, vajson;
  - safety manual: ASIL B libraries bitmanipulation, concurrency, containers, filesystem, flatbuffers, json,
    memory, os (osal), result, safecpp/utils, static_reflection; ``comp__log`` belongs to the logging feature;
    :need:`feat_req__baselibs__flatbuffers_library` and :need:`feat_req__baselibs__osal` are QM;
  - component needs: 18 of 19 Baselibs components ``safety: ASIL_B`` (only ``osal_qm`` is QM).
  - No rationale for hash, scope_exit, json_wrapper, containers_rust and memory.

- Crypto: the plan has one component set without documents for 4 components; five documents ``doc__crypto_*``
  exist, all ``draft``.

Counting of the verification overview (docs-as-code 10.0.0)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

``verification_overview.py`` and ``verification_metrics.py`` expect the five work products of ``COMPONENT_WORKPRODUCTS``
for every component, regardless of safety class and tailoring. A document counts when it realizes the work product
and either ``belongs_to`` the component or, without ``belongs_to``, contains the component title with spaces and
underscores removed in its ID; the status is not checked. Of the component work product documents, only those of Logging and Time use
``belongs_to``. Titles that
differ from the document IDs are therefore missed (``persistency::kvs`` vs ``doc__kvs_*``; "Log Frontend" vs
``doc__log_*``; "Static Reflection with Serialization" vs ``doc__static_reflection_*``), and ``draft`` and ``invalid``
documents count as found. The line and branch coverage colours start green at 85 % for every component.

3. Quality criteria of the verification plan

--------------------------------------------

Criteria (``software_verification.rst:399–449``, score 0.8.0): statement and branch coverage 85 % for QM, 100 % for
safety-related components; requirement test coverage 100 %; tests executed and passed 100 %; no critical or high
static analysis findings; no compiler warnings; a deviation needs a rationale (``:575–579``).

.. list-table::
   :header-rows: 1

   * - Criterion

     - v1.0.0
   * - Line and branch coverage, ASIL B components
     - 17 components and the logging module measured; none reaches 100 % in both (line 72–100 %, branch 71–100 %); 2 of 21 measured entries report all files (memory 5/5, osal 0/0)
   * - Line and branch coverage, QM components
     - Kyron foundation 96 / 91 % (met), Kyron runtime 87 / 77 % (branch below 85 %)
   * - No coverage data
     - Time, Crypto, Diagnostics, Communication, Configuration Management; Baselibs OSAL measures 0 files
   * - Requirement test coverage
     - feature requirements 1 % fully, 11 % partly; component requirements 14 % fully, 49 % partly (verification overview, all features)
   * - Requirements linked to tests (metrics)
     - ``feat_req`` 30 of 362; ``comp_req`` 317 of 588; ``stkh_req`` 13 of 122; ``aou_req`` 0 of 155
   * - Static analysis
     - 0 critical; high findings in 12 of 21 entries (e.g. Lifecycle launch manager 64, Baselibs log 42, logging 31, filesystem 28); 8 058 results not assigned to a component
   * - Compiler warnings
     - no figure published
   * - Deviation rationale
     - none in the verification reports or the release note
