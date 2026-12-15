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


.. document:: Stakeholder Requirements Inspection - QM
   :id: doc__stakeholder_req_inspection_qm
   :status: valid
   :version: 1
   :safety: QM
   :security: YES
   :realizes: wp__requirements_inspect[version==1]


QM Stakeholder Requirement Inspection
=====================================

Purpose
-------

The purpose of this requirement inspection checklist is to collect the topics to be checked during requirements inspection.

Conduct
-------

As described in the concept :need:`doc_concept__wp_inspections` the following "inspection roles" are expected to be filled:

- content responsible (author): `<https://github.com/ramceb>`_
- reviewer: `<https://github.com/aschemmel-tech>`_, `<https://github.com/anmittag>`_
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
      - YES
      - The inspected stakeholder requirements consistently follow the prescribed formulation pattern, using "The SW-platform shall" to express mandatory platform capabilities. No deviations were identified in the inspected examples.
      -
    * - REQ_02_01
      - Is the requirement description *comprehensible* ?
      - If you think the requirement is hard to understand, comment here.
      - NO
      - Findings:

        - :need:`stkh_req__communication__extensible_external` talks about "**extensible**" communication. The term "extensible" is insufficiently defined. It is unclear which aspects of external communication must be extensible and what capabilities the SW-platform is expected to provide.
        - :need:`stkh_req__communication__intra_process` - The required platform functionality is unclear. Intra-process communication can already be achieved through programming language mechanisms. The requirement should clarify which additional communication capabilities or abstractions the SW-platform is expected to provide. QM seems to be not sufficient if it is a valid requirement. Feature requirement link seems wrong, using persistency for intra-process communication???
      - `#3606 <https://github.com/eclipse-score/score/issues/3606>`_
    * - REQ_02_02
      - Is the requirement description *unambiguous* ?
      - Especially search for "weak words" like "about", "etc.", "relevant" and others (see the internet documentation on this). This check shall be supported by tooling.
      - NO
      - Automated weak word check (see :need:`gd_req__req_desc_weak`) is enabled but not complete. Findings

        - :need:`stkh_req__performance__short_cycles` The terms "**supported** target configurations" and "**defined** reference conditions" are ambiguous. The applicable reference target and measurement conditions should be explicitly identified.
        - :need:`stkh_req__execution__process_lifecycle` is a functional requirement linked to at least three features, so it seems to be very interpretable. The scope of lifecycle management is not sufficiently defined. In particular, the expected recovery behavior and whether additional lifecycle operations are required remain unclear.
        - :need:`stkh_req__communication__technologies` is very generic asking for "**established**" technologies, while :need:`stkh_req__communication__someip` and :need:`stkh_req__communication__dds` are specific, suggest to remove the generic one.
        - :need:`stkh_req__execution__time_based` "according to **defined** timing conditions"
        - :need:`stkh_req__security__mandatory_access_control` "according to **defined** security policies"
        - :need:`stkh_req__compatibility__standard_interface` "**established** standards" and "**where applicable**"
        - :need:`stkh_req__security__cal_2_support` "**include, but are not limited to**"
      - `#3606 <https://github.com/eclipse-score/score/issues/3606>`_
    * - REQ_02_03
      - Is the requirement description *atomic* ?
      - A good way to think about this is to consider if the requirement may be tested by one (positive) test case or needs more of these. The requirement formulation template should also avoid being non-atomic already. Note that there are cases where also non-atomic requirements are the better ones, for example if those are better understandable.
      - YES
      - The nature of stakeholder level requirements is to collect functionalities belonging together, so the "atomicity" is not always completely given. But in an acceptable degree.
      -
    * - REQ_02_04
      - Is the requirement description *feasible* ?
      - If at the time of the inspection the requirement has already some implementation, the answer is yes. This can be checked via traces, but also :need:`gd_req__req_attr_impl` shows this. In case the requirement has no implementation at the time of inspection (i.e. not implemented at least as "proof-of-concept"), a development expert should be invited to the Pull-Request review to explicitly check this item.
      - NO
      - Several of the requirements do not have feature requirements linked, it must be checked if this is by accident or because of non-feasibility. Missing implementation or traceability does not necessarily imply technical infeasibility. However, feasibility must be explicitly confirmed by development experts for requirements without implementation or proof-of-concept evidence:

        - :need:`stkh_req__logging__persistent` - feasible but is potentially not implemented in v1.0.0
        - :need:`stkh_req__storage__secure` - feasible but is potentially not implemented in v1.0.0
        - :need:`stkh_req__execution__scheduling` - likely implemented but overseen as input for the features
        - :need:`stkh_req__execution__cross_process_sync` - likely implemented but overseen as input for the features
        - :need:`stkh_req__diagnostics__fault_reporting`, :need:`stkh_req__diagnostics__custom_services`, :need:`stkh_req__diagnostics__uds_tester_compat` - diagnostics feature is in "experimental" maturity in v1.0.0 so may not have all linkage etablished?
        - :need:`stkh_req__security__hardware_backed_storage` - reference HW not available in v1.0.0
        - :need:`stkh_req__security__platform_hardening` - feasible but is potentially not implemented in v1.0.0
        - :need:`stkh_req__security__secure_software_update` - feasible but not implemented in v1.0.0
        - :need:`stkh_req__security__secure_feature_activation` - feasible but is potentially not implemented in v1.0.0
        - :need:`stkh_req__security__secure_boot` - it is not clear if this can be a platform feature, very low level.
        - :need:`stkh_req__communication__zero_copy` - already implemented, link to feat req needed
        - :need:`stkh_req__compatibility__qnx`, :need:`stkh_req__compatibility__linux` - are realized by doing Linux and QNX builds and runs, can we link to something in the reference_integration?
        - :need:`stkh_req__compatibility__managed_app_apis` - is asking for a process, which (as far as I know) is not existing, but is feasible
      - `#3606 <https://github.com/eclipse-score/score/issues/3606>`_
    * - REQ_02_05
      - Is the requirement description *independent from implementation* ?
      - This checkpoint should improve requirements definition in the sense that the "what" is described and not the "how" - the latter should be described in architecture/design derived from the requirement. But there can also be a good reason for this, for example we would require using a file format like JSON and even specify the formatting standard already on stakeholder requirement level because we want to be compatible. A finding in this checkpoint does not mean there is a safety problem in the requirement.
      - YES
      - The stakeholder requirements are generally high-level enough to allow different implementations, but some restrictions as towards the used protocols (SOME/IP, UDS, SOVD) or external components (QNX 8) are not avoidable in safety related automotive context.
      -
    * - REQ_03_01
      - Is the *rationale* correct?
      - Rationales explain why the stakeholder level requirements were created. Do those cover the requirement?
      - YES
      - Rationales are matching the stakeholder requirements and explain these.
      -
    * - REQ_04_01
      - Is the requirement *internally and externally consistent*?
      - Does the requirement contradict other requirements within the same or higher levels? Is the description of the requirement consistent with all its attributes (if not already part of another check, e.g. does the title fit?).
      - NO
      - Findings:

        - :need:`stkh_req__security__cal_2_support` is "**non-functional**" but refers to (other) functional capabilities.
        - Sections "Security Service Capabilities" and "Cybersecurity" exist. Not clear why this is divided.
        - Several requirements are like "higher-level stakeholder requirements" with other detailing the functions, example: :need:`stkh_req__security__cryptographic_services`. Could better only be an "informative" item, not a requirement.
        - All the requirements in "Engineering Lifecycle" could be set to valid_from: v1.0.0 and linked to already implemented process.
        - As this will not be observable on the target, requirement :need:`stkh_req__test__mockable_interfaces` should be set to "Non-Functional"
      - `#3606 <https://github.com/eclipse-score/score/issues/3606>`_
    * - REQ_05_01
      - Do the software requirements consider *timing constraints*?
      - This checkpoint encourages to think about timing constraints even if those are not explicitly mentioned in the parent requirement. If the reviewer of a requirement already knows or suspects that the code execution will be consuming a lot of time, one should think of the expectation of a "user".
      - NO
      - :need:`stkh_req__performance__short_cycles` establishes a timing requirement on execution. May need to add an assumed timing for start-up (and shut-down)?
      - `#3606 <https://github.com/eclipse-score/score/issues/3606>`_
    * - REQ_06_01
      - Does the requirement consider *external interfaces*?
      - This check is not needed, as on the level of stakeholder requirements interfaces do not need to be used to describe the function.
      - n/a
      - n/a
      - n/a
    * - REQ_07_01
      - Is the *safety* attribute set correctly?
      - For the top level requirements (and also all AoU) this needs to be checked manually for correctness.
      - NO
      - Finding: It is not quite clear how the ASIL/QM settings are intended in section "Time Capabilities", for example why have :need:`stkh_req__time__vehicle_time_api` and :need:`stkh_req__time__vehicle_time_sync` different ASIL? Needs expert interview.

        For some requirements it may seem that the "safety=asil_b" is missing, for example :need:`stkh_req__common__base_libraries`, this is done because not all the functionality is safety relevant and this will then be defined specifically in feature level.

        Another example are the communication requirements, for these the safety is required in separate :need:`stkh_req__communication__safe` so the feature/component level can be decomposed.

        The value of the attribute may still be updated as required by safety analysis.
      - `#3606 <https://github.com/eclipse-score/score/issues/3606>`_
    * - REQ_07_02
      - Is the *security* attribute set correctly?
      - For the top level requirements (and also all AoU) this needs to be checked manually for correctness.
      - YES
      - The security attributes are consistently assigned according to the security relevance of the stakeholder requirements.
        General platform capabilities are classified as security=NO where security relevance depends on the specific functionality and is addressed at feature or component level.
        Security-specific capabilities are classified as security=YES. The classifications may be refined based on the results of the security analysis.
      -
    * - REQ_08_01
      - Is the requirement *verifiable*?
      - As the stakeholder requirements are only "assumed safety requirements" and also the tests do not need to be complete, this check is not applicable.
      - n/a
      - n/a
      - n/a
    * - REQ_09_01
      - Do those requirements cover assumed safety mechanisms needed by the hardware and system?
      - Note that stakeholder requirements covering safety mechanisms come from rationales.
      - n/a
      - Not relevant for this selection of QM requirements
      - n/a

Note: If a Review ID is not applicable for your requirement, then state "n/a" in status and comment accordingly in remarks.

The following requirements in "valid_inspected" state are in the scope of this inspection:

.. needtable::
   :filter: "stakeholder" in docname and "requirements" in docname and docname is not None and status == "valid_inspected" and safety == "QM"
   :style: table
   :types: stkh_req
   :columns: id;status;valid_from;safety;security
   :colwidths: 25,15,10,10,10
   :sort: title
