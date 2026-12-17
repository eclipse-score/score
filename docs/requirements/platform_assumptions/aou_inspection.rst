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


.. document:: Stakeholder Requirements Inspection Checklist - AoU
   :id: doc__stakeholder_req_inspection_aou
   :status: valid
   :version: 1
   :safety: ASIL_B
   :security: YES
   :realizes: wp__requirements_inspect[version==1]


Platform AoU Inspection
=======================

Purpose
-------

The purpose of this requirement inspection checklist is to collect the topics to be checked during requirements inspection.

Conduct
-------

As described in the concept :need:`doc_concept__wp_inspections` the following "inspection roles" are expected to be filled:

- content responsible (author): `<https://github.com/aschemmel-tech>`_
- reviewer: `<https://github.com/masc2023>`_, `<https://github.com/qor-lb>`_
- moderator: `<https://github.com/aschemmel-tech>`_

Checklist
---------

It is mandatory to fill in the "passed" column with "yes" or "no" for each checklist item and additionally to add in the remarks why it is passed or not passed.
In case of "no" an issue link to the issue tracking system has to be added in the last column (if not solved in the same issue).
See also :need:`doc_concept__wp_inspections` for further information about reviews in general and inspection in particular.

.. list-table:: Stakeholder Requirement Inspection Checklist
    :header-rows: 1
    :widths: 10,30,50,6,6,8

    * - Review ID
      - Acceptance Criteria
      - Guidance
      - Passed
      - Remarks
      - Issue link
    * - REQ_01_01
      - Is the requirement formulation template used?
      - see :need:`gd_temp__req_formulation`, this includes the use of "shall".
      - No
      - Several findings:

        - For :need:`aou_req__platform__no_heap_alloc_after_init`, the assumption uses “**should**” rather than the requirement template’s “**shall**”. Is avoiding allocations after initialization mandatory, or intentionally a recommendation with justified exceptions? Please clarify the intended obligation before marking this AoU inspected.
        - For :need:`aou_req__platform__veh_time_e2e_integrity`, this assumption uses “**must**” rather than “**shall**” as specified by the requirement formulation template. Could we align the wording with the template and confirm the intended mandatory obligation before marking it inspected?
        - In :need:`aou_req__platform__ut_execution_consistency`, the note says the integrator shall check that test results are equivalent and analyze any differences. The requirement formulation template says notes are not verified. Could these obligations be moved into the AoU text if they are intended to be required?
        - :need:`aou_req__platform__process_isolation` and :need:`aou_req__platform__os_safety_functions` address "the used operating system". According to the section introduction, the roles supplier and system integrator are responsible for fulfilling the AoUs. Which role is meant here: the supplier (provides the function and its safety evidence), the system integrator (selects and configures an OS providing it), or both?
      - `#3618 <https://github.com/eclipse-score/score/issues/3618>`_
    * - REQ_02_01
      - Is the requirement description *comprehensible* ?
      - If you think the requirement is hard to understand, comment here.
      - No
      - For :need:`aou_req__platform__levels`, could you clarify what fulfilling all levels’ AoUs “**in a safe way**” means in practice? In particular, how should the stated raising of their safety attribute be applied to the individual AoUs? This is not clear enough to assess consistently. (also relates to REQ_07_01 but only documented once)
      - `#3618 <https://github.com/eclipse-score/score/issues/3618>`_
    * - REQ_02_02
      - Is the requirement description *unambiguous* ?
      - Especially search for "weak words" like "about", "etc.", "relevant" and others (see the internet documentation on this). This check shall be supported by tooling.
      - No
      - Automated weak word check (see :need:`gd_req__req_desc_weak`) is enabled but not complete. Findings:

        - Could you point to the configured automated weak-word check and its results for these AoUs? My targeted text scan identified wording that needs clarification, but I have not verified the configured check or its output.
        - For :need:`aou_req__platform__bug_fixing`, what criteria determine whether bugs are fixed in a “**predictable manner**”? The note suggests looking at past treatment or a service-level process, but does not define an acceptance boundary. Could this be clarified?
        - :need:`aou_req__platform__testing` says to run the tests or provide equivalent argumentation, but it does not say what to do if a test fails. The bug-reporting AoU requires bugs to be reported, but does not say whether they must be fixed or otherwise considered before use. Could this be clarified?
        - :need:`aou_req__platform__no_mixed_asil` applies to safety application components, but does not say what is required of a QM application component in the same process. Process isolation would not separate those components. Could we clarify how interference from a QM component is prevented?
        - Further weak words: "state-of-the art" in :need:`aou_req__platform__hardware_safety`, "where needed" in :need:`aou_req__platform__test_completion`, "may be covered" (timing isolation) in :need:`aou_req__platform__process_isolation`, "critical bugs" in :need:`aou_req__platform__safety_anomaly`, "appropriate error reaction" in :need:`aou_req__platform__success_expected` (same as :need:`aou_req__platform__error_reaction`, see REQ_05_01).
      - `#3618 <https://github.com/eclipse-score/score/issues/3618>`_
    * - REQ_02_03
      - Is the requirement description *atomic* ?
      - A good way to think about this is to consider if the requirement may be tested by one (positive) test case or needs more of these. The requirement formulation template should also avoid being non-atomic already. Note that there are cases where also non-atomic requirements are the better ones, for example if those are better understandable.
      - No
      - Several findings:

        - For :need:`aou_req__platform__ut_execution_consistency`, how are the “**relevant**” build configurations, targets and unit tests determined? This AoU also combines several execution and compiler-option obligations; please confirm that grouping is intentional and how each is assessed. Could a development expert confirm feasibility across the selected targets and provide supporting evidence? (also relevant for REQ_02_02, REQ_02_04)
        - :need:`aou_req__platform__os_safety_functions` groups many distinct OS functions in one assumption. Is this grouping intentional for readability, and how will each function be assessed independently? Please consider whether separate assumptions or an explicit assessment rationale would make the obligations clearer.
      - `#3618 <https://github.com/eclipse-score/score/issues/3618>`_
    * - REQ_02_04
      - Is the requirement description *feasible* ?
      - If at the time of the inspection the requirement has already some implementation, the answer is yes. This can be checked via traces, but also :need:`gd_req__req_attr_impl` shows this. In case the requirement has no implementation at the time of inspection (i.e. not implemented at least as "proof-of-concept"), a development expert should be invited to the Pull-Request review to explicitly check this item.
      - Yes
      - Found nothing more than already documented in other checklist items
      -
    * - REQ_02_05
      - Is the requirement description *independent from implementation* ?
      - This checkpoint should improve requirements definition in the sense that the "what" is described and not the "how" - the latter should be described in architecture/design derived from the requirement. But there can also be a good reason for this, for example we would require using a file format like JSON and even specify the formatting standard already on stakeholder requirement level because we want to be compatible. A finding in this checkpoint does not mean there is a safety problem in the requirement.
      - Yes
      - Some of the AoU prescribe a solution due to S-CORE platform architecture restrictions. This is acceptable as the user can always decide to reject the AoU and find his own solution for the safety failure resolution.
      -
    * - REQ_03_01
      - Is the *rationale* correct?
      - Rationales explain why the stakeholder level requirements were created. Do those cover the requirement?
      - n/a for AoU
      - n/a for AoU
      - n/a for AoU
    * - REQ_04_01
      - Is the requirement *internally and externally consistent*?
      - Does the requirement contradict other requirements within the same or higher levels? Is the description of the requirement consistent with all its attributes (if not already part of another check, e.g. does the title fit?).
      - No
      - - :need:`aou_req__platform__hardware_safety` includes :need:`stkh_req__safety__shared_resource_protection`, but that stakeholder requirement is currently marked **invalid**. Is the corresponding mechanism still required here? Please reconcile the reference and confirm that the listed mechanisms cover the applicable system and hardware safety analysis. (also relevant for REQ_09_01)
        - :need:`aou_req__platform__hardware_safety` uses stakeholder requirements as its content, which describe the same hardware mechanisms. Overlaps: :need:`aou_req__platform__external_health_management` with :need:`stkh_req__safety__external_supervision`, :need:`aou_req__platform__process_isolation` with :need:`stkh_req__safety__memory_protection`, DMA in :need:`aou_req__platform__os_safety_functions` with :need:`stkh_req__safety__dma_protection`.
      - `#3618 <https://github.com/eclipse-score/score/issues/3618>`_
    * - REQ_05_01
      - Do the software requirements consider *timing constraints*?
      - This checkpoint encourages to think about timing constraints even if those are not explicitly mentioned in the parent requirement. If the reviewer of a requirement already knows or suspects that the code execution will be consuming a lot of time, one should think of the expectation of a "user".
      - No
      - - For :need:`aou_req__platform__error_reaction`, where is an “**appropriate reaction**” defined for the errors reported by the platform? Please also clarify where the system-specific timing limits for the application’s reaction are specified; stkh_req__safety__error_report_timing addresses reporting time, not necessarily the subsequent application reaction. (also relevant for REQ_02_02)
        - No AoU defines the reporting time that :need:`stkh_req__safety__error_report_timing` refers to ("defined by the applicable safety concept or Assumption of Use"). See REQ_05_01 of :need:`doc__stakeholder_req_inspection_asil`.
      - `#3618 <https://github.com/eclipse-score/score/issues/3618>`_
    * - REQ_06_01
      - Does the requirement consider *external interfaces*?
      - This check is not needed, as on the level of stakeholder requirements interfaces do not need to be used to describe the function.
      - n/a
      - n/a
      - n/a
    * - REQ_07_01
      - Is the *safety* attribute set correctly?
      - For the top level requirements (and also all AoU) this needs to be checked manually for correctness.
      - No
      - :need:`aou_req__platform__posix_operating_system` is classified as QM, while :need:`aou_req__platform__os_safety_functions` establishes ASIL B OS obligations when the system has safety goals. Could you clarify which OS requirements apply at each integration level, and how this QM assumption relates to the certifiable-level escalation in aou_req__platform__levels? In particular, is POSIX compliance itself relied on for an ASIL B safety claim, or is it a general compatibility prerequisite distinct from the safety-related OS obligations?
        Maybe we should consider to have three separate use cases, Incubation, Functional, Certifiable level and formulate for them a comprehensive set of AoU, or we have an additional overview table, which summarizes, which AoU belong to which level
      - `#3618 <https://github.com/eclipse-score/score/issues/3618>`_
    * - REQ_07_02
      - Is the *security* attribute set correctly?
      - For the top level requirements (and also all AoU) this needs to be checked manually for correctness.
      - No
      - - Same consideration as REQ_07_01 regarding the integration levels.
        - :need:`aou_req__platform__veh_time_e2e_integrity` is security NO, although integrity protection of time information is also relevant against manipulation (e.g. spoofing of the grand master). To be confirmed by the security analysis.
      - `#3618 <https://github.com/eclipse-score/score/issues/3618>`_
    * - REQ_08_01
      - Is the requirement *verifiable*?
      - As the stakeholder requirements are only "assumed safety requirements" and also the tests do not need to be complete, this check is not applicable.
      - n/a
      - n/a
      - n/a
    * - REQ_09_01
      - Do those requirements cover assumed safety mechanisms needed by the hardware and system?
      - Note that stakeholder requirements covering safety mechanisms come from rationales.
      - No
      - - Safety Mechanisms are required (e.g. from HW used by the system integrator) or expected to be used if provided by S-CORE. AoUs come from safety analysis, this is currently still ongoing.
        - Timing interference on shared hardware resources: :need:`stkh_req__safety__shared_resource_protection` is invalid, :need:`aou_req__platform__process_isolation` states that timing isolation "may be covered", and the platform DFA is still draft. Open until the DFA covers it (see REQ_09_01 of :need:`doc__stakeholder_req_inspection_asil`)
      - `#3618 <https://github.com/eclipse-score/score/issues/3618>`_

Note: If a Review ID is not applicable for your requirement, then state ""n/a" in status and comment accordingly in remarks.

The following AoUs in "valid_inspected" state are in the scope of this inspection:

.. needtable::
   :filter: "platform_assumptions" in docname and "requirements" in docname and docname is not None and status == "valid_inspected"
   :style: table
   :types: aou_req
   :columns: id;status;tags;safety;security
   :colwidths: 25,15,15,10,10
   :sort: title
