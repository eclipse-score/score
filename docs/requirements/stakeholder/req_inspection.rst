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


.. document:: Stakeholder Requirements Inspection - ASIL
   :id: doc__stakeholder_req_inspection_asil
   :status: valid
   :version: 1
   :safety: ASIL_B
   :security: YES
   :realizes: wp__requirements_inspect[version==1]


Stakeholder Requirement Inspection for ASIL B
=============================================

Purpose
-------

The purpose of this requirement inspection checklist is to collect the topics to be checked during requirements inspection.

Conduct
-------

As described in the concept :need:`doc_concept__wp_inspections` the following "inspection roles" are expected to be filled:

- content responsible (author): `<https://github.com/aschemmel-tech>`_, `<https://github.com/ramceb>`_
- reviewer: `<https://github.com/PandaeDo>`_, `<https://github.com/qor-lb>`_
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
      - NO
      - - :need:`stkh_req__safety__flow_monitoring` - subject is "Safety-relevant SW-platform components", not the SW-platform; it obliges the components (or their safety concept) instead of stating a platform capability.
        - All other requirements follow the template. The "Support means ..." notes explain, they add no obligation.
        - :need:`stkh_req__time__vehicle_time_api`, :need:`stkh_req__time__high_res_clock_api`, :need:`stkh_req__time__monotonic_clock_api` - the note "... requires :need:`aou_req__platform__veh_time_e2e_integrity`" resp. ":need:`aou_req__platform__os_safety_functions`" adds an obligation, but notes are not verified according to :need:`gd_temp__req_formulation`. Proposal: link the AoU outside the note or move the dependency into the requirement text.
      - `#3617 <https://github.com/eclipse-score/score/issues/3617>`_
    * - REQ_02_01
      - Is the requirement description *comprehensible* ?
      - If you think the requirement is hard to understand, comment here.
      - NO
      - - Unclear what :need:`stkh_req__execution__safe` requires compared to :need:`stkh_req__safety__asil_b_support`
        - Agreed: :need:`stkh_req__execution__safe` adds no checkable content to :need:`stkh_req__safety__asil_b_support` and has no derived feature requirement. Proposal: set it to invalid, or name the execution capability it requires.
      - `#3617 <https://github.com/eclipse-score/score/issues/3617>`_
    * - REQ_02_02
      - Is the requirement description *unambiguous* ?
      - Especially search for "weak words" like "about", "etc.", "relevant" and others (see the internet documentation on this). This check shall be supported by tooling.
      - NO
      - - Automated weak word check is enabled.
        - The automated check (:need:`gd_req__req_desc_weak`) covers only "just, about, really, some, thing, absolutely"; the following were checked manually.
        - "suitable for safety-related computation" in :need:`stkh_req__execution__safe` has no criterion (see REQ_02_01).
        - "handling" in :need:`stkh_req__safety__safe_startup_reset` does not state the expected reaction (e.g. notification according to :need:`stkh_req__safety__safe_state`, retry, defined state).
        - "including" in :need:`stkh_req__safety__health_management` makes the list of supervision types open; state whether the list is complete.
        - :need:`stkh_req__safety__e2e_protection` - "detecting faults" names no fault model; the rationale lists corruption, loss, repetition and incorrect sequencing, the requirement text does not.
        - "may affect" in :need:`stkh_req__safety__hw_self_test`, :need:`stkh_req__safety__mem_error_correction` and :need:`stkh_req__safety__safe_startup_reset`, and "safety-relevant" in :need:`stkh_req__safety__flow_monitoring` and :need:`stkh_req__safety__error_report_timing` are accepted, as the bound is the safety concept of the integrating system.
        - Accepted, because the bound is set outside the SW-platform: "applicable safety concept or Assumption of Use" in :need:`stkh_req__safety__error_report_timing`, "where correction is supported by the underlying hardware" in :need:`stkh_req__safety__mem_error_correction`.
        - :need:`stkh_req__time__high_res_clock_api` asks for a “high-resolution clock”, but does not say what resolution is needed or where it is defined. How can we tell whether the clock meets this requirement?
      - `#3617 <https://github.com/eclipse-score/score/issues/3617>`_
    * - REQ_02_03
      - Is the requirement description *atomic* ?
      - A good way to think about this is to consider if the requirement may be tested by one (positive) test case or needs more of these. The requirement formulation template should also avoid being non-atomic already. Note that there are cases where also non-atomic requirements are the better ones, for example if those are better understandable.
      - NO
      - - Non-atomic, but acceptable for understandability: :need:`stkh_req__safety__mem_error_correction` (detection and correction), :need:`stkh_req__storage__safe` (integrity and consistency), :need:`stkh_req__safety__health_management` (alive, deadline and logical supervision), :need:`stkh_req__safety__safe_startup_reset` (detecting and handling).
        - :need:`stkh_req__safety__flow_monitoring` combines "use" and "or justify"; to be resolved with the rework from REQ_01_01.
      - `#3617 <https://github.com/eclipse-score/score/issues/3617>`_
    * - REQ_02_04
      - Is the requirement description *feasible* ?
      - If at the time of the inspection the requirement has already some implementation, the answer is yes. This can be checked via traces, but also :need:`gd_req__req_attr_impl` shows this. In case the requirement has no implementation at the time of inspection (i.e. not implemented at least as "proof-of-concept"), a development expert should be invited to the Pull-Request review to explicitly check this item.
      - NO
      - - In the scope of this inspection 9 of 19 requirements have no derived feature requirement; those are not implemented and could be postponed or transformed into AoU.
        - For the 10 requirements with derived feature requirements only the derivation was checked, not the implementation status.
        - :need:`stkh_req__safety__hw_self_test`, :need:`stkh_req__safety__mem_error_correction`, :need:`stkh_req__safety__memory_protection`, :need:`stkh_req__safety__dma_protection`, :need:`stkh_req__safety__external_supervision` - :need:`aou_req__platform__hardware_safety` makes the system provide the hardware mechanism; that the SW-platform can configure and use it ("support") is not shown, as no feature requirement derives from them. Development expert to confirm feasibility.
        - :need:`stkh_req__safety__e2e_protection` - :need:`feat_req__some_ip_gateway__e2e_plugin_ifc` addresses E2E protection but derives only from :need:`stkh_req__communication__safe`. The same applies to :need:`feat_req__com__data_corruption`, :need:`feat_req__com__data_loss`, :need:`feat_req__com__data_reordering` and :need:`feat_req__com__data_repetition`, which cover the fault model named in the rationale of :need:`stkh_req__safety__e2e_protection`.
        - :need:`stkh_req__safety__flow_monitoring` - realised by logical supervision (:need:`feat_req__lifecycle__hm_logical`), which derives only from :need:`stkh_req__safety__health_management`.
        - :need:`stkh_req__safety__safe_state` - no feature requirement notifies an external supervision mechanism; development expert to confirm feasibility.
        - :need:`stkh_req__execution__safe` - see REQ_02_01.
        - The platform DFA uses requirements without derived feature requirement as mitigation: :need:`stkh_req__safety__flow_monitoring` and :need:`stkh_req__safety__safe_state` (:need:`plat_saf_dfa__safety__execution_timing`), :need:`stkh_req__safety__e2e_protection` (:need:`plat_saf_dfa__safety__communication_errors`, :need:`plat_saf_dfa__safety__stack_failure`), :need:`stkh_req__safety__memory_protection` (:need:`plat_saf_dfa__safety__over_underflow`). The mitigation argument therefore relies on requirements without implementation evidence.
        - :need:`stkh_req__safety__hw_self_test`, :need:`stkh_req__safety__mem_error_correction`, :need:`stkh_req__safety__memory_protection`, :need:`stkh_req__safety__dma_protection`, :need:`stkh_req__safety__external_supervision` - the mechanisms are provided by hardware or external software. As long as no S-CORE implementation share is identified, these are assumptions on the environment and belong into the AoUs (they are already referenced by :need:`aou_req__platform__hardware_safety`). Overlaps: :need:`stkh_req__safety__external_supervision` with :need:`aou_req__platform__external_health_management`, :need:`stkh_req__safety__memory_protection` with :need:`aou_req__platform__process_isolation`.
      - `#3617 <https://github.com/eclipse-score/score/issues/3617>`_
    * - REQ_02_05
      - Is the requirement description *independent from implementation* ?
      - This checkpoint should improve requirements definition in the sense that the "what" is described and not the "how" - the latter should be described in architecture/design derived from the requirement. But there can also be a good reason for this, for example we would require using a file format like JSON and even specify the formatting standard already on stakeholder requirement level because we want to be compatible. A finding in this checkpoint does not mean there is a safety problem in the requirement.
      - YES
      - - :need:`stkh_req__safety__health_management` names alive, deadline and logical supervision; these are established safety mechanisms, not a design.
        - Watchdog and PMIC in :need:`stkh_req__safety__external_supervision` are examples in a note.
      -
    * - REQ_03_01
      - Is the *rationale* correct?
      - Rationales explain why the stakeholder level requirements were created. Do those cover the requirement?
      - NO
      - - :need:`stkh_req__safety__flow_monitoring` - the rationale concerns application activities, the requirement obliges SW-platform components.
        - :need:`stkh_req__execution__safe` and :need:`stkh_req__safety__asil_b_support` - the rationale restates the requirement; acceptable for the umbrella requirement :need:`stkh_req__safety__asil_b_support`.
      - `#3617 <https://github.com/eclipse-score/score/issues/3617>`_
    * - REQ_04_01
      - Is the requirement *internally and externally consistent*?
      - Does the requirement contradict other requirements within the same or higher levels? Is the description of the requirement consistent with all its attributes (if not already part of another check, e.g. does the title fit?).
      - NO
      - - :need:`stkh_req__safety__safe_state` - the title "Safe SW-platform state" suggests that the SW-platform enters a safe state; the text only requires notifying an external supervision mechanism.
        - :need:`stkh_req__safety__error_report_timing` is valid from v1.0.0, :need:`stkh_req__safety__error_reporting` only from v2.0.0. Either both apply to v1.0.0, or the timing requirement states that it covers the reporting itself.
        - :need:`aou_req__platform__hardware_safety` lists the invalid :need:`stkh_req__safety__shared_resource_protection` (to be corrected in the AoU inspection).
        - :need:`stkh_req__safety__flow_monitoring` overlaps with the logical supervision in :need:`stkh_req__safety__health_management`; both require the same mechanism.
        - :need:`stkh_req__safety__error_report_timing` reports to the "responsible application or supervision mechanism", :need:`stkh_req__safety__error_reporting` to the "affected application"; use one term.
        - The tag ``safety_mechanism`` is used inconsistently: it is set for :need:`stkh_req__storage__safe`, but not for :need:`stkh_req__configuration__safe` and :need:`stkh_req__communication__safe`; it is also set for mechanisms provided by the environment (:need:`stkh_req__safety__hw_self_test`, :need:`stkh_req__safety__mem_error_correction`, :need:`stkh_req__safety__memory_protection`, :need:`stkh_req__safety__dma_protection`, :need:`stkh_req__safety__external_supervision`). The rule in :need:`doc__score_platform_safety_manual` (section "Safety Mechanisms") leaves open whether safety-related capabilities and environment mechanisms carry the tag. Rule to be clarified before the tags are corrected.
        - The only feature requirement derived from :need:`stkh_req__safety__error_report_timing` is :need:`feat_req__persistency__bounded_execution`, which bounds the execution time of persistency operations and does not implement error reporting timing. Parent link to be checked.
      - `#3617 <https://github.com/eclipse-score/score/issues/3617>`_
    * - REQ_05_01
      - Do the software requirements consider *timing constraints*?
      - This checkpoint encourages to think about timing constraints even if those are not explicitly mentioned in the parent requirement. If the reviewer of a requirement already knows or suspects that the code execution will be consuming a lot of time, one should think of the expectation of a "user".
      - NO
      - - :need:`stkh_req__safety__error_report_timing` bounds the reporting to the application or supervision mechanism, which includes the notification of :need:`stkh_req__safety__safe_state`; deadline supervision is part of :need:`stkh_req__safety__health_management`.
          The bound itself is defined neither by the SW-platform nor by an AoU: :need:`stkh_req__safety__error_report_timing` refers to "the applicable safety concept or Assumption of Use", and no platform AoU defines this reaction time. Either the SW-platform states its reporting time (e.g. in the platform safety manual), or an AoU obliges the system integrator to define and confirm it.
        - :need:`stkh_req__time__high_res_clock_api` - see REQ_02_02
      - `#3617 <https://github.com/eclipse-score/score/issues/3617>`_
    * - REQ_06_01
      - Does the requirement consider *external interfaces*?
      - This check is not needed, as on the level of stakeholder requirements interfaces do not need to be used to describe the function.
      - n/a
      - see guidance
      - n/a
    * - REQ_07_01
      - Is the *safety* attribute set correctly?
      - For the top level requirements (and also all AoU) this needs to be checked manually for correctness.
      - NO
      - - All requirements in scope are ASIL_B and describe safety-related capabilities or safety mechanisms.
        - **Finding**: The ASIL_B :need:`stkh_req__time__vehicle_time_api` relies on the QM :need:`stkh_req__time__vehicle_time_sync`; covered by :need:`aou_req__platform__veh_time_e2e_integrity`.
          That AoU asks external components to support integrity protection, but how are faults in the platform’s own synchronization handled?
          It is not clear if :need:`stkh_req__time__vehicle_time_api` just defines "FFI" for the API as ASIL_B but provides QM data as this relies on a QM sync (:need:`stkh_req__time__vehicle_time_sync`).
      - `#3617 <https://github.com/eclipse-score/score/issues/3617>`_
    * - REQ_07_02
      - Is the *security* attribute set correctly?
      - For the top level requirements (and also all AoU) this needs to be checked manually for correctness.
      - YES
      - All requirements in scope are security NO. Their "integrity" means protection against faults; protection against unauthorised access is required separately by :need:`stkh_req__configuration__secure`, :need:`stkh_req__storage__secure` and :need:`stkh_req__communication__secure`.
      -
    * - REQ_08_01
      - Is the requirement *verifiable*?
      - As the stakeholder requirements are only "assumed safety requirements" and also the tests do not need to be complete, this check is not applicable.
      - n/a
      - see guidance
      - n/a
    * - REQ_09_01
      - Do those requirements cover assumed safety mechanisms needed by the hardware and system?
      - Note that stakeholder requirements covering safety mechanisms come from rationales.
      - NO
      - - Hardware: :need:`stkh_req__safety__hw_self_test`, :need:`stkh_req__safety__safe_startup_reset`, :need:`stkh_req__safety__mem_error_correction`, :need:`stkh_req__safety__memory_protection`, :need:`stkh_req__safety__dma_protection`, :need:`stkh_req__safety__external_supervision`, as listed in :need:`aou_req__platform__hardware_safety`.
        - System: :need:`stkh_req__safety__safe_state`, :need:`stkh_req__safety__error_report_timing`, :need:`stkh_req__safety__e2e_protection`.
        - **Finding**: Interference on shared hardware resources is covered in platform DFA, need to check if the invalid :need:`stkh_req__safety__shared_resource_protection` should be set to valid to completely cover the platform DFA. :need:`aou_req__platform__process_isolation` states that timing isolation "may be covered" - need to clarify better the possible concept.
        - The AoUs this assessment relies on (:need:`aou_req__platform__hardware_safety`, :need:`aou_req__platform__veh_time_e2e_integrity`, :need:`aou_req__platform__os_safety_functions`) are not in the scope of this inspection; they have to be covered by the AoU inspection.
      - `#3617 <https://github.com/eclipse-score/score/issues/3617>`_

Note: If a Review ID is not applicable for your requirement, then state "n/a" in the "Passed" column and comment accordingly in remarks.

The following requirements in "valid_inspected" state are in the scope of this inspection:

.. needtable::
   :filter: "stakeholder" in docname and "requirements" in docname and docname is not None and status == "valid_inspected" and safety == "ASIL_B"
   :style: table
   :types: stkh_req
   :columns: id;status;tags;valid_from;safety;security
   :colwidths: 25,15,15,10,10,10
   :sort: title
