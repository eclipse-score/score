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


.. document:: Stakeholder Requirements Inspection Checklist - ASIL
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
        - All other requirements follow the template. The "Support means ..." notes and the AoU notes of the time APIs explain, they add no obligation.
      - new issue to be created after inspection
    * - REQ_02_01
      - Is the requirement description *comprehensible* ?
      - If you think the requirement is hard to understand, comment here.
      - NO
      - - Unclear what :need:`stkh_req__execution__safe` requires compared to :need:`stkh_req__safety__asil_b_support`
        - Agreed: :need:`stkh_req__execution__safe` adds no checkable content to :need:`stkh_req__safety__asil_b_support` and has no derived feature requirement. Proposal: set it to invalid, or name the execution capability it requires.
      - new issue to be created after inspection
    * - REQ_02_02
      - Is the requirement description *unambiguous* ?
      - Especially search for "weak words" like "about", "etc.", "relevant" and others (see the internet documentation on this). This check shall be supported by tooling.
      - NO
      - - Automated weak word check is enabled.
        - "suitable for safety-related computation" in :need:`stkh_req__execution__safe` has no criterion (see REQ_02_01).
        - Accepted, because the bound is set outside the SW-platform: "applicable safety concept or Assumption of Use" in :need:`stkh_req__safety__error_report_timing`, "where correction is supported by the underlying hardware" in :need:`stkh_req__safety__mem_error_correction`.
      - same issue as REQ_02_01
    * - REQ_02_03
      - Is the requirement description *atomic* ?
      - A good way to think about this is to consider if the requirement may be tested by one (positive) test case or needs more of these. The requirement formulation template should also avoid being non-atomic already. Note that there are cases where also non-atomic requirements are the better ones, for example if those are better understandable.
      - YES
      - - Non-atomic, but acceptable for understandability: :need:`stkh_req__safety__mem_error_correction` (detection and correction), :need:`stkh_req__storage__safe` (integrity and consistency), :need:`stkh_req__safety__health_management` (alive, deadline and logical supervision).
        - :need:`stkh_req__safety__flow_monitoring` combines "use" and "or justify"; resolved with the rework from REQ_01_01.
      -
    * - REQ_02_04
      - Is the requirement description *feasible* ?
      - If at the time of the inspection the requirement has already some implementation, the answer is yes. This can be checked via traces, but also :need:`gd_req__req_attr_impl` shows this. In case the requirement has no implementation at the time of inspection (i.e. not implemented at least as "proof-of-concept"), a development expert should be invited to the Pull-Request review to explicitly check this item.
      - NO
      - - several (11/23) requirements are not linked to feature requirements, those are mostly not implemented (i.e. feasible for the platform architecture), could be post-poned or transformed into AoU.
        - In the scope of this inspection 9 of 19 requirements have no derived feature requirement.
        - Feasible, as the system provides the mechanism by :need:`aou_req__platform__hardware_safety`: :need:`stkh_req__safety__hw_self_test`, :need:`stkh_req__safety__mem_error_correction`, :need:`stkh_req__safety__memory_protection`, :need:`stkh_req__safety__dma_protection`, :need:`stkh_req__safety__external_supervision`.
        - :need:`stkh_req__safety__e2e_protection` - :need:`feat_req__some_ip_gateway__e2e_plugin_ifc` addresses E2E protection but derives only from :need:`stkh_req__communication__safe`.
        - :need:`stkh_req__safety__flow_monitoring` - realised by logical supervision (:need:`feat_req__lifecycle__hm_logical`), which derives only from :need:`stkh_req__safety__health_management`.
        - :need:`stkh_req__safety__safe_state` - no feature requirement notifies an external supervision mechanism; development expert to confirm feasibility.
        - :need:`stkh_req__execution__safe` - see REQ_02_01.
      - new issue to be created after inspection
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
      - same issue as REQ_01_01
    * - REQ_04_01
      - Is the requirement *internally and externally consistent*?
      - Does the requirement contradict other requirements within the same or higher levels? Is the description of the requirement consistent with all its attributes (if not already part of another check, e.g. does the title fit?).
      - NO
      - - :need:`stkh_req__safety__safe_state` - the title "Safe SW-platform state" suggests that the SW-platform enters a safe state; the text only requires notifying an external supervision mechanism.
        - :need:`stkh_req__safety__error_report_timing` is valid from v1.0.0, :need:`stkh_req__safety__error_reporting` only from v2.0.0. Either both apply to v1.0.0, or the timing requirement states that it covers the reporting itself.
        - :need:`aou_req__platform__hardware_safety` lists the invalid :need:`stkh_req__safety__shared_resource_protection` (to be corrected in the AoU inspection).
      - new issue to be created after inspection
    * - REQ_05_01
      - Do the software requirements consider *timing constraints*?
      - This checkpoint encourages to think about timing constraints even if those are not explicitly mentioned in the parent requirement. If the reviewer of a requirement already knows or suspects that the code execution will be consuming a lot of time, one should think of the expectation of a "user".
      - YES
      - - :need:`stkh_req__safety__error_report_timing` bounds the reporting to the application or supervision mechanism, which includes the notification of :need:`stkh_req__safety__safe_state`; deadline supervision is part of :need:`stkh_req__safety__health_management`.
      -
    * - REQ_06_01
      - Does the requirement consider *external interfaces*?
      - This check is not needed, as on the level of stakeholder requirements interfaces do not need to be used to describe the function.
      - n/a
      - see guidance
      - n/a
    * - REQ_07_01
      - Is the *safety* attribute set correctly?
      - For the top level requirements (and also all AoU) this needs to be checked manually for correctness.
      - YES
      - - All requirements in scope are ASIL_B and describe safety-related capabilities or safety mechanisms.
        - The ASIL_B :need:`stkh_req__time__vehicle_time_api` relies on the QM :need:`stkh_req__time__vehicle_time_sync`; covered by :need:`aou_req__platform__veh_time_e2e_integrity`.
      -
    * - REQ_07_02
      - Is the *security* attribute set correctly?
      - For the top level requirements (and also all AoU) this needs to be checked manually for correctness.
      - YES
      - - All requirements in scope are security NO. Their "integrity" means protection against faults; protection against unauthorised access is required separately by :need:`stkh_req__configuration__secure`, :need:`stkh_req__storage__secure` and :need:`stkh_req__communication__secure`.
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
      - YES
      - - Hardware: :need:`stkh_req__safety__hw_self_test`, :need:`stkh_req__safety__mem_error_correction`, :need:`stkh_req__safety__memory_protection`, :need:`stkh_req__safety__dma_protection`, :need:`stkh_req__safety__external_supervision`, as listed in :need:`aou_req__platform__hardware_safety`.
        - System: :need:`stkh_req__safety__safe_state`, :need:`stkh_req__safety__error_report_timing`, :need:`stkh_req__safety__e2e_protection`.
        - Interference on shared hardware resources is left to the platform DFA (reason for the invalid :need:`stkh_req__safety__shared_resource_protection`).
      -

Note: If a Review ID is not applicable for your requirement, then state ""n/a" in status and comment accordingly in remarks.

The following requirements in "valid_inspected" state are in the scope of this inspection:

.. needtable::
   :filter: "stakeholder" in docname and "requirements" in docname and docname is not None and status == "valid_inspected" and safety == "ASIL_B"
   :style: table
   :types: stkh_req
   :columns: id;status;tags;valid_from;safety;security
   :colwidths: 25,15,15,10,10,10
   :sort: title
