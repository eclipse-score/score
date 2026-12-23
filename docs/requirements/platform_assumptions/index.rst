..
   # *******************************************************************************
   # Copyright (c) 2025 Contributors to the Eclipse Foundation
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

.. _platform_assumptions:

SW-platform Assumptions
=======================

.. document:: SW-platform Assumptions
   :id: doc__platform_assumptions
   :status: draft
   :version: 2
   :security: YES
   :safety: ASIL_B
   :realizes: wp__requirements_sw_platform_aou[version==1]

Assumptions on Environment
--------------------------

In this section assumptions are described which need to be fulfilled by the architecture level below the SW-platform,
i.e. by the elements or organizations outside of S-CORE, but used by S-CORE platform components. These include elements like
the operating system, programming language libraries, hypervisor or processing hardware.
For "organizations" two roles are used in the AoU text:

- Supplier: is the provider of an element the S-CORE SW-platform is using but which is developed and maintained externally.
- System Integrator: uses the S-CORE SW-platform as a part of a system they provide to a customer. The system integrator can be for example a Tier1 providing an electronic control unit to a OEM or an OEM providing a car to their end-customer. S-CORE does not know which.

To fulfill these assumptions is the responsibility of the mentioned roles.

Note that the "supplier" AoUs were created with an OS supplier in mind but are really general AoUs for any external SW element S-CORE uses.

.. aou_req:: POSIX Operating System
   :id: aou_req__platform__posix_operating_system
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid_inspected
   :version: 1
   :tags: environment

   The system integrator shall use an operating system compliant with IEEE Std 1003.1 (2004 Edition or newer)

.. _integration_assumptions:

Assumptions on the external SW element integration
--------------------------------------------------

Community Level
+++++++++++++++

This is the lowest level of integration, the higher levels will build on this.
It also contains expectations towards a supplier which can be used as criteria for supplier selection
by the system integrator. Building and running of external SW element is enabled, but no pro-active support from S-CORE
is provided for e.g. build or test problems. No guarantees that S-CORE builds or runs with the external SW element.

.. aou_req:: Integration assistance
   :id: aou_req__platform__integration_assistance
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid_inspected
   :version: 1

   The supplier shall provide a contact point for integration assistance.

.. aou_req:: Integration manual
   :id: aou_req__platform__os_integration_manual
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid_inspected
   :version: 1

   The supplier shall provide an integration manual.

.. aou_req:: Bug interface
   :id: aou_req__platform__bug_interface
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid_inspected
   :version: 1

   The supplier shall provide a bug reporting interface.

   Note: There is no guarantee provided to fix these bugs.

There are no AoUs on the system integrator on this level,
as this level is not expected sufficient for a product release, only for incubation/prototype.

Functional Level
++++++++++++++++

This is the middle level of integration, the higher level will build on this.
It is the level where the S-CORE SW-platform will functionally "work" with the external SW element.

.. aou_req:: Bazel tooling
   :id: aou_req__platform__bazel_tooling
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid_inspected
   :version: 1

   The supplier shall provide tools for Bazel to be able to build the S-CORE SW-platform with the external SW element
   and support the run and test of the S-CORE SW-platform.

.. aou_req:: Bug fixing
   :id: aou_req__platform__bug_fixing
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid_inspected
   :version: 1

   The supplier shall fix bugs reported in a predictable manner.

   Note: For OSS community providing an external SW element this requirement could be covered by analyzing how bugs were treated in the past. For companies by the definition of a service level process.

.. aou_req:: SW-platform testing
   :id: aou_req__platform__testing
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid_inspected
   :version: 1
   :tags: user

   The system integrator shall run the tests provided by S-CORE (platform, feature, component and Unit level for their selected S-CORE modules) on their selected OS/Hypervisor/HW combination,
   or provide equivalent argumentation.

   Note1: S-CORE will run these tests for one or more reference OS/Hypervisor/HW combination, if not all passing, remaining issues are documented in release notes.

   Note2: Equivalent argumentation could be for example that the test environments for unit tests would be sufficiently equal in S-CORE project and at the integrator.

.. aou_req:: SW-platform integration bug reporting
   :id: aou_req__platform__bug_report
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid_inspected
   :version: 1
   :tags: user

   The system integrator shall report the bugs found during integration of the S-CORE SW-platform on their selected OS/Hypervisor/HW combination to the external SW element supplier and S-CORE for analysis.

Certifiable Level
+++++++++++++++++

This is the highest level of integration. This is the level where the S-CORE SW-platform will be certifiable with an external SW element.

.. aou_req:: Integration levels
   :id: aou_req__platform__levels
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: user

   The supplier and system integrator shall fulfill all the levels AoUs in a safe way (i.e. the "safety" attribute will be raised to the level in this AoU).

   Note: This includes for example :need:`aou_req__platform__bazel_tooling`, :need:`aou_req__platform__bug_fixing`

.. aou_req:: Safety AoU
   :id: aou_req__platform__safety_aou
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1

   The supplier shall provide Assumptions of (safe) Use for the external SW element.

   Note: This may be part of an external SW element's safety manual.

.. aou_req:: Safety functions
   :id: aou_req__platform__safety_functions
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1

   The supplier shall provide a list of safe external SW element functions.

.. aou_req:: Safety anomaly reporting
   :id: aou_req__platform__safety_anomaly
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1

   The supplier shall perform safety anomaly reporting on critical bugs in the external SW element.

   Note: This could be fulfilled by listing per release version all known and user reported bugs which affect the safe external SW element functions.

.. aou_req:: Safety matching
   :id: aou_req__platform__safety_matching
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: user

   If the system using the SW-platform has safety goals, the system integrator shall integrate the SW-platform with external SW elements providing safety functions.
   This includes to make sure that the safety functions S-CORE SW-platform requires match with the ones provided by these external SW elements (as in :need:`aou_req__platform__safety_functions`).

   Note1: A list of safety functions needed from external SW elements is compiled by the S-CORE project here (:need:`aou_req__platform__os_safety_functions`).

   Note2: The integrator can expect that for the safe S-CORE reference integration (incl. OS and other external SW elements) this AoU is fulfilled by S-CORE SW-platform already, but without guarantee.

   Note3: This applies also if the system integrator would replace a S-CORE SW-platform element with another SW element which is external to S-CORE.

.. aou_req:: Safety integration
   :id: aou_req__platform__safety_integration
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: user

   If the system using the SW-platform has safety goals, the system integrator shall make sure that the AoUs relevant for external SW element safety functions (as in :need:`aou_req__platform__safety_aou`) are fulfilled by the S-CORE SW-platform.

   Note1: This could be done by contributing the required updates to the S-CORE project if S-CORE elements are affected.

   Note2: The system integrator can expect that for the safe S-CORE reference integration (incl. OS and other external SW elements) this AoU is fulfilled by S-CORE SW-platform already, but without guarantee.

   Note3: This applies also if the system integrator would replace a S-CORE SW-platform element with another SW element which is external to S-CORE.

Assumptions on the SW platform integration
------------------------------------------

.. aou_req:: SW-platform use case
   :id: aou_req__platform__use_case
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1
   :tags: user

   If the system using the SW-platform has safety goals, the system integrator shall ensure the use cases and expectations (requirements) of the system towards the S-CORE SW platform (modules)
   are matching with the (assumed) requirements of the S-CORE platform SEooC (on platform, feature and/or component level, as appropriate for the system requirements).

   Note: This also applies to components of S-CORE which are qualified as pre-existing SW elements.

.. aou_req:: SW-platform test completion
   :id: aou_req__platform__test_completion
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: user

   If the system using the SW-platform has safety goals, the system integrator shall check for correctness and completeness of SW-platform level testing and add verification where needed.

   Note: The SW-platform integration tests provided by S-CORE for :need:`aou_req__platform__testing` are for demonstration purpose only,
   as described in the tailoring section of :need:`doc__score_platform_safety_plan` and thus do not claim correctness and completeness.

.. aou_req:: Unit test execution across build configurations and target systems
   :id: aou_req__platform__ut_execution_consistency
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: user

   If the system using the SW-platform has safety goals, the system integrator shall build and execute the relevant unit tests for every relevant build configuration and target system. At a minimum, the unit tests shall be executed on Linux both with and without code-coverage instrumentation, and on each relevant target system, such as QNX, without code-coverage instrumentation. The non-coverage builds shall use the compiler options permitted for the safety and security product.

   Note: Code-coverage instrumentation requires compiler options that differ from the options recommended or permitted for the safety product. Consequently, the results of a coverage-instrumented build do not provide the same assurance as results from a build using the safety-permitted compiler options. The system integrator shall therefore treat the non-coverage execution on each relevant target system as a separate safety-relevant verification activity and shall ensure that the test results are equivalent across the coverage and non-coverage executions. Any difference shall be analyzed and resolved or documented in the system's verification and safety documentation.

.. aou_req:: Integrator safety anomaly reporting
   :id: aou_req__platform__integration_safety_anomaly
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: user

   If the system using the SW-platform has safety goals, the system integrator shall perform safety anomaly reporting taking into account also the reporting of all the components they integrate.

   Note: This includes all the modules of the S-CORE SW platform used by the system integrator.
   The relevant safety critical bugs or safety anomalies are published by S-CORE as defined in the :need:`doc__platform_problem_resolution_plan`.

.. aou_req:: Integrator safety confirmation
   :id: aou_req__platform__safety_confirmation
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: user

   If the system using the SW-platform has safety goals, the system integrator shall
   perform the following safety related confirmation measures on the S-CORE platform,
   because those are tailored out in :need:`doc__score_platform_safety_plan`:

   * safety assessment
   * confirmation review (using as input :need:`wp__fdr_reports` on platform and module levels)


Assumptions on Applications
---------------------------

In this section assumptions are described which need to be fulfilled by the applications running on top of the SW-platform.

.. aou_req:: Avoidance of Exceptions
   :id: aou_req__platform__no_exceptions
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: user

   All applications using the SW-platform shall not handle exceptions.

   Note: Exceptions create additional overhead which may be a safety risk. Therefore, all exceptions are expected to lead directly to a termination of the application causing the exception.
   This is supported by the library safecpp/aborts_upon_exception supplied by S-CORE "base libraries" feature.

.. aou_req:: Avoidance of heap allocations after initialization
   :id: aou_req__platform__no_heap_alloc_after_init
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: user

   All applications using the SW-platform should not perform heap allocations after initialization.

   Note: Heap allocations have non-deterministic timing behavior and may cause memory fragmentation, which may be a safety risk.
   Therefore, all heap allocations are expected to be performed during initialization of the application.
   Any deviation from this expectation should be justified in the safety concept of the application.

.. aou_req:: Error Reaction
   :id: aou_req__platform__error_reaction
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: user

   Safety applications using the SW-platform shall read error information from the requested S-CORE functions and perform an appropriate reaction.

   Note: For many errors detected by SW-platform elements there could be mitigation actions to be applied by the user application.
   So the SW-platform reports the errors to the user application and does not stop execution as a standard reaction. See :need:`stkh_req__safety__safe_state`.

.. aou_req:: Success Expected
   :id: aou_req__platform__success_expected
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: user

   Safety applications using the SW-platform shall read the return from the S-CORE functions (if those provide such return)
   and perform an appropriate error reaction if the return does not indicate a "success".

   Note: See also similar requirement :need:`aou_req__platform__error_reaction`

.. aou_req:: No mixed ASIL
   :id: aou_req__platform__no_mixed_asil
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: user

   Safety application components running in one POSIX process shall implement the highest ASIL of their assigned requirements.

.. aou_req:: Program Flow Monitoring
   :id: aou_req__platform__flow_monitoring
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: user

   Safety applications using the SW-platform shall use program flow monitoring to detect run time errors or explain in their safety concept why they do not need this.

   Note1: Reasons for not needing program flow monitoring could be an OS scheduler with timing and execution guarantees.
   Or that in case of non/late execution of the application the safety integrity of the system is not affected.

   Note2: The SW-Platform supports this - see :need:`stkh_req__safety__health_management`

Assumptions on Safety System
----------------------------

In this section assumptions are described which need to be fulfilled by the system or system integrator.

.. aou_req:: Safe HW platform
   :id: aou_req__platform__hardware_safety
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: environment

   If the system using the SW-platform has safety goals, the system shall provide state-of-the art hardware safety mechanisms, namely

   - :need:`stkh_req__safety__hw_self_test`
   - :need:`stkh_req__safety__safe_startup_reset`
   - :need:`stkh_req__safety__dma_protection`
   - :need:`stkh_req__safety__memory_protection`
   - :need:`stkh_req__safety__shared_resource_protection`
   - :need:`stkh_req__safety__mem_error_correction`
   - :need:`stkh_req__safety__external_supervision`

   Note: These safety mechanisms are mostly OS/Hypervisor/HW specific, so the system integrator can only expect S-CORE support for the reference OS/Hypervisor/HW combination.

.. aou_req:: External Health Management
   :id: aou_req__platform__external_health_management
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: environment

   If the system using the SW-platform has safety goals, the system shall provide an external health management element which is able to initiate a safe system state.

   Note: This can be an "External Hardware Watchdog" and/or "Voltage Monitoring" (see :need:`stkh_req__safety__external_supervision`)

.. aou_req:: Process Isolation
   :id: aou_req__platform__process_isolation
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: environment

   If the system using the SW-platform has safety goals, the used operating system shall offer POSIX processes isolation.
   This shall cover memory isolation. Timing isolation may be covered.

.. aou_req:: OS safety functions
   :id: aou_req__platform__os_safety_functions
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: environment

   If the system using the SW-platform has safety goals, the used os module shall offer the following safety related functions:

   - configuration of HW safety mechanisms as in :need:`aou_req__platform__hardware_safety`
   - startup of OS
   - loading and starting of processes
   - management and restriction of process privileges
   - process execution (including starting and stopping threads/processes according to priorities, management of interrupts and exceptions)
   - volatile memory management (including static, dynamic memory allocation and access)
   - filesystem access (data integrity of read-only-memory)
   - DMA
   - IPC communication primitives (shared memory and message passing)
   - C++ standard library (according to ISO 14882)
   - C library
   - math library
   - high precision time source (HW synchronized)

.. aou_req:: Vehicle time end-to-end integrity
   :id: aou_req__platform__veh_time_e2e_integrity
   :reqtype: Non-Functional
   :security: NO
   :safety: ASIL_B
   :status: valid_inspected
   :version: 1
   :tags: environment

   If the system using the SW-platform has the safety goal to achieve end-to-end integrity of the vehicle time
   information, the involved external components (like the grand master clock, any intermediate master clock,
   and time-aware bridges/switches) must support respective measures for the integrity protection.

   Note: If this assumption is violated, the data integrity level of the vehicle time information will fall
         back to QM and must be marked accordingly in the respective project documentation.
