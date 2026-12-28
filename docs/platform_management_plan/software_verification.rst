..
   # *******************************************************************************
   # Copyright (c) 2024 Contributors to the Eclipse Foundation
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

.. document:: Software Verification Plan
   :id: doc__verification_plan
   :status: valid
   :version: 1
   :safety: ASIL_B
   :security: YES
   :tags: platform_management
   :realizes: wp__verification_plan[version==1]


.. _software_verification_plan:

Software Verification Plan
**************************

Purpose
=======

The present document describes the plan for software integration and verification of the project. It intends to give
an overview by linking to other relevant sources and provide further information about the verification and testing
activities.

Main purpose of this document is to show the objectives, approaches, and strategies that are defined to contribute to
the overall quality of the software project. The target groups of this document are mainly :need:`rl__contributor`
and :need:`rl__committer`.

Objectives and scope
====================

Objectives
----------

The overall objectives of the projects software integration and verification activities are the following:

#. **Correctness** - Verify that the software platform and its modules perform their intended functions correctly and
   produce the expected results.
#. **Completeness** - Ensure that all specified requirements have been implemented.
#. **Reliability** - Confirm that the software operates reliably under specified conditions and can handle errors
   properly.
#. **Performance** - Assess the software's performance to ensure it meets the required performance criteria, such as
   response time and throughput.
#. **Maintainability** - Check that the software is maintainable, with clear documentation and code.
#. **Compliance** - Ensure that the software complies with defined processes and guidelines of the project.
#. **Traceability** - Verify that all requirements are traceable through the development process and that changes are
   properly managed and documented according to the processes defined in this project.

Verification scope and constraints
----------------------------------

The software verification aspects described in this document focus on the verification of the software platform
and modules developed within this project. The integration of the platform on a target device and the respective
verification and validation should be considered by the distributor of the platform. On target integration tests that
are running on a reference hardware in context of this project can be taken as a starting point.

Risks and mitigation
--------------------

Potential risks that derived from the verification activities and their respective mitigation measures are handled by
the :doc:`project_management`.

Schedules
---------

The integration of software elements is driven by change requests and their respective
:need:`doc_getstrt__change_process` model. The contribution of a feature itself implies that it gets fully
verified.

Approach
========

General approach
----------------

The above defined objectives are supposed to be achieved by the following approaches.

The projects infrastructure is highly driven by a Continuous Integration (CI) methodology. Thus, not just the
integration but also the verification approaches of the project are following that. Another aspect is the fact that
software build and verification processes are fully automated. Software elements, infrastructure, tests, and
documentation are defined as code. The following sections provide more details about the software integration as well
as the software verification.

Software integration
--------------------

The already mentioned approach of Continuous Integration means that software integration is performed with each fully
automated software build at any time.

The following types of integrations are applicable:

#. **New software elements** get integrated according to the :need:`doc__contr_guideline`
#. **Fixes of defects** get integrated based on their prioritization described by the
   :doc:`problem_resolution`.
#. **Changes** get integrated based on the :need:`wf__change_create_cr` and will follow
   the :need:`doc__pull_request_guideline` as any other artifact.

The test methods and techniques shall be selected based on the characteristics and specified behavior
of the software element under test. This shall ensure proper testing from unit level to platform integration level.
Specific recommendations for each test level are provided in the following sections of this verification plan.

The following examples serve as illustration and inspiration for test selection:
Resource Usage Evaluation is selected when requirements address resource management or when data
corruption may occur. Interface Testing is applied when requirements target external API behavior.
Boundary Value Analysis is used for buffers where overflow is deemed possible or when requirements specify
input ranges and boundaries covering incorrect input values. This list is not complete, and additional tests
may be selected based on the specific requirements of each software element.

Levels of integration and verification
--------------------------------------

There are the following different levels of integration and verification defined:

1. **Software unit verification** (incl. detailed design) and component verification to verify the integration of
   units to a component and also the integration of smaller component(s) to a complex component based on

   #. detailed design and
   #. component architecture and
   #. component requirements

2. **Software integration verification** on feature level to verify the integration of components to a feature based on

   #. feature architecture and
   #. feature requirements

3. **Software platform verification** as Platform Integration Testing of the integrated software element (on reference hardware) based on

   #. Stakeholder requirements


  **Note:** These three levels translate to the levels of ISO 26262 part 6 clauses 9 to 11, where compliant testing with full coverage is tailored out for the embedded software.
  The specific tailoring is described in the :need:`doc__score_platform_safety_plan`.
  The full Platform Integration Testing will be executed by the integrator. S-CORE project only executes tests on reference hardware.
  These tests serve as an optional base for the integrator and will also be part of the
  :need:`wp__verification_platform_ver_report`, but more on an informative character. The full scope
  of clause 11 is tailored out accordingly for S-CORE (see: :need:`gd_guidl__verification_req_tailored`).
  Practically, this means S-CORE will implement Platform Integration Tests for stakeholder requirements for demonstration,
  but these are not intended to completely covering all stakeholder requirements.

Consistent Set of Verifications
-------------------------------

The S-CORE project selected a multi-repository approach but still decided to provide a "consistent stack"
to its users (see :need:`dec_rec__strat__consistent_stack_vs_reference`). Consequently there is the need
to collect a consistent verification evidence for this "Stack", which is the S-CORE SW platform.

- S-CORE SEooCs/dependable elements developed in the module repositories can deliver their
  feature(s) independently, based on verification evidence collected in one repository and documented
  in one module verification report (see also :need:`dec_rec__platform__feature_delivery`).
  So this should be consistent and does not need special consideration in this chapter.
- S-CORE SW platform needs to collect verification evidence from all the modules it integrates and releases.
  This is done in S-CORE within a dedicated repository, which is the "reference_integration".
  Also the reference_integration demonstrates what is required to be done by the user of the S-CORE platform
  (in the AoU :need:`aou_req__platform__testing`) for safety qualification. S-CORE shows this for one combination of S-CORE SW Platform Modules/OS/Hypervisor/HW.
  Important: For every S-CORE module only one version is used in the reference_integration,
  meaning that all users of the S-CORE module need to depend on this one version. This "aligned" dependency
  may be different from the one used in the module repositories, raising the need to re-perform verifications
  which are affected by these dependencies.

Thus a **consistent set of verifications** for S-CORE SW platform is:

- platform integration test (only possible with modules integrated to a platform)
- feature integration test (should be tested with one set of modules versions)
- component integration test (components may depend on components of another module)
- structural coverage (may be affected, as also component tests are used for coverage calculation)
- unit test (results should not be affected due to mocking, but needed for structural coverage completeness)
- static code analysis (some checks depend also on the dependencies)
- documentation build (as the produced documentation, including e.g. inspections, should match the used module version)

How this **consistent set of verifications** is produced (e.g. by re-creating all the verification in the reference_integration
or by collecting verification done in more than one repository) is not prescribed by this document.
The best method should be agreed in S-CORE in a decision record, e.g. :need:`dec_rec__int__scope_reference_integration`

.. _verification-methods:

Verification Methods
--------------------

A verification is based on different methods. The derivation of test cases can also be based on certain methods. An
overview of the different methods that are applicable in the project are given in this section. Usually the defined
methods are not applied on each verification level. Due to that the following tables contain a column that defines the
applicable level. Another column defines if a respective method is supposed to be applied if the linked references are
QM or ASIL B relevant.

Automated test cases should contain further information about which methods have been applied. The corresponding
guidance is given here: :need:`gd_guidl__verification_guide`. The identifier of the respective
method is to be used as meta data (*TestType* and *DerivationTechnique*). The tool-supported metadata values and
requirement links are defined below. The method tables in this section also include verification activities which
are not supported as test metadata values.

.. list-table:: Tool-supported test metadata
   :header-rows: 1
   :align: center

   * - Field
     - Identifier
     - Applicable test level
   * - TestType
     - interface-test
     - Unit, Component, Feature
   * - TestType
     - requirements-based
     - Component, Feature, Platform
   * - DerivationTechnique
     - requirements-analysis
     - All
   * - DerivationTechnique
     - boundary-values
     - Component, Feature, Platform
   * - DerivationTechnique
     - equivalence-classes
     - All
   * - DerivationTechnique
     - fuzz-testing
     - Unit, Component, Feature
   * - DerivationTechnique
     - error-guessing
     - All
   * - DerivationTechnique
     - explorative-testing
     - All

The fields may contain multiple comma-separated identifiers from the applicable values above.

Test level is determined by the test's folder path. The module and reference-integration folder structures are described
in :ref:`module_folder_structure` and :ref:`reference_integration_folder_structure`. Test cases shall link to
requirements allowed for their level:

.. list-table:: Test level and allowed requirement links
   :header-rows: 1
   :align: center

   * - Path contains
     - Test level
     - Allowed requirement links
   * - ``score/.*/tests/``
     - Component
     - ``comp``, ``comp_req``, ``comp_arc_dyn``, ``comp_arc_sta``, ``real_arc_int``, ``real_arc_int_op``
   * - ``score/tests/``
     - Feature
     - ``feat``, ``feat_req``, ``feat_arc_dyn``, ``feat_arc_sta``, ``mod``, ``mod_view_dyn``, ``mod_view_sta``, ``tool_req``
   * - ``platform_integration_tests/``
     - Platform
     - ``stkh_req``
   * - anything else
     - Unit
     - ``comp_req``, ``feat_req``

Tests outside these paths are considered unit-level tests.

.. list-table:: Software verification methods (and TestTypes)
   :header-rows: 1
   :align: center

   * - Methods (and TestTypes)
     - Identifier
     - Applicable* on level
     - Applicable* for QM / ASIL B
   * - Static Code Analysis
     - static-code-analysis
     - 1 Unit/Component
     - QM & ASIL B
   * - Structural Statement Coverage - Code coverage
     - structural-statement-coverage
     - 1 Unit/Component
     - QM & ASIL B
   * - Structural Branch Coverage - Code coverage
     - structural-branch-coverage
     - 1 Unit/Component
     - QM & ASIL B
   * - Walkthrough
     - walkthrough
     - All levels (1, 2, 3)
     - QM
   * - Inspection
     - inspection
     - 1 Unit/Component, 2 Feature Integration, -
     - ASIL B
   * - Manual verification (for non-testable artifacts)
     - manual-requirement-verification
     - All levels (1, 2, 3)
     - QM & ASIL B
   * - Interface Test
     - interface-test (Testtype)
     - 1 Unit/Component, 2 Feature Integration
     - QM & ASIL B
   * - Requirements-based Test
     - requirements-based (Testtype)
     - 1 Component, 2 Feature Integration, 3 Platform
     - QM & ASIL B
   * - Resource Usage Evaluation (only on reference environment)
     - resource-usage (Testtype)
     - 2 Feature Integration
     - QM & ASIL B


.. note::

   \* Applicable means that the verification methods must be used for the respective safety level and testing level indicated.
   In case a verification method is not used for a certain safety level or testing level, it must be justified in the documentation.

For QM software some of the methods may be executed with less rigor compared to safety-critical elements.
These may be interface testing or resource usage evaluation, in case there is an argument for
sufficient freedom from interference with safety critical software parts.

Static code analysis is part of the :need:`wp__sw_implementation`. It is supported by tooling as mentioned in
the :need:`doc__software_development_plan`

As an additional measure the resource usage evaluation ``resource-usage`` should also be considered
for level 3 (software platform level) testing as this is the level executed also on reference hardware with the integrated
platform. This can help to identify resource constraints on "system" level from a security and safety
perspective.

Additionally, while ``requirements-based`` testing is not mandatory to cover 100% of the stakeholder
requirements, where demos or test cases suffice to verify stakeholder requirements the traceability
should be established. The tailoring is also explained in the :need:`doc__platform_safety_plan`.

The following test methods are optional for lower safety integrity levels, but may become required
at higher levels:

   #. Control Flow Analysis (``control-flow-analysis``):

      Most beneficial for testing level "1 Unit/Component" and "2 Feature Integration".
   #. Data Flow Analysis (``data-flow-analysis``):

      Most beneficial for testing level "1 Unit/Component" and "2 Feature Integration".
   #. Fault Injection (``fault-injection``):

      Most beneficial for testing level "2 Feature Integration".
   #. Structural Function/Call Coverage (``structural-function-coverage`` & ``structural-call-coverage``)

      Most beneficial for testing level "2 Feature Integration".


Test Derivation Methods
^^^^^^^^^^^^^^^^^^^^^^^

.. list-table:: Test case derivation methods (DerivationTechnique)
   :header-rows: 1
   :align: center

   * - Derivation methods
     - Identifier
     - Applicable* on level
     - Applicable* for QM / ASIL B
   * - Analysis of Requirements
     - requirements-analysis
     - All levels (1, 2, 3)
     - QM, ASIL B
   * - Analysis of Boundary Values
     - boundary-values
     - 1 Unit/Component, 2 Feature Integration
     - ASIL B
   * - Analysis of Equivalence Classes
     - equivalence-classes
     - All levels (1, 2, 3)
     - ASIL B
   * - Fuzzy Testing (focus security)
     - fuzz-testing
     - 1 Unit/Component, 2 Feature Integration
     - QM, ASIL B
   * - Audit or assessment (for ``manual-requirement-verification``)
     - audit-assessment-inspection
     - All levels (1, 2, 3)
     - QM, ASIL B

The ``fuzz-testing`` should especially be taken into account to increase security of the software.

.. note::
   \* Applicable means that the derivation techniques must be used for the respective safety level and testing level indicated.
   In case a derivation technique is not considered for a certain safety level or testing level, it must be justified in the documentation.

For non-safety-critical(QM) software parts, you can generally reduce the rigor of the
testing approaches, but cannot omit them completely. It may be possible to reduce the
number of boundary-values tested based on a risk assessment and focus on impactful boundaries.
Similar for the equivalence-classes the focus can be put on more likely classes such as
invalid classes, empty/null/zero values, system limits. Equivalence Classes should be
supplemented by Boundary Value Analysis.

The following test derivation methods are optional, but may become required at higher safety levels:

   * Error Guessing derived from knowledge or experience of the contributor valid for all test levels
     indicated by ``error-guessing`` as derivation technique.
   * Explorative Testing (based on platform integration use cases) for feature and platform testing level
     indicated by ``explorative-testing`` as derivation technique.

Quality criteria
----------------

The quality criteria of the software verification activities are defined at the following table. The defined goals are
to be reached with every contribution.

.. list-table:: Quality criteria and respective goals
   :header-rows: 1
   :align: center

   * - #
     - Criterion
     - Goal for QM
     - Goal for Safety
   * - 1
     - Structural Statement Coverage (represented by Line Coverage)
     - 85%
     - 100%
   * - 2
     - Structural Branch Coverage
     - 85%
     - 100%
   * - 3
     - Coverage of software detailed design
     - n/a
     - 100%
   * - 4
     - Coverage of software architecture design
     - 100%
     - 100%
   * - 5
     - Verification coverage of software requirements specifications (test coverage)
     - 100%
     - 100%
   * - 6
     - Relative amount of executed tests
     - 100%
     - 100%
   * - 7
     - Relative amount of passed tests
     - 100%
     - 100%
   * - 8
     - Freedom from static code analysis violations (critical and high severity)
     - 100% (no remaining critical findings)
     - 100% (no remaining critical or high severity findings)
   * - 9
     - Freedom from compiler warnings & errors
     - 100%
     - 100%

Further quality goals are defined in section :doc:`quality_management`.


Structural coverage
^^^^^^^^^^^^^^^^^^^
The percentage values for structural statement and branch coverage as defined in above table are represented by the
reported Line and Branch Coverage values based on the unit test tooling.

The confirmation or any deviation of the coverage percentage value is documented in this section.
This shall also be part of the module documentation with a reasoning when percentage numbers deviate for an official release.

Coverage of detailed design
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Coverage of the detailed design for safety-critical software is defined by the following aspects:

- :need:`wp__sw_implementation_inspection` for safety-critical implementation

Evidence of the inspection is given by the respective work product and its review.
The inspection needs to cover the implementation of the detailed design.

Additionally, the following measures are taken to support the coverage of the detailed design:

- Structural coverage as defined by their specific thresholds
- Static analysis and Linting

These measures do not count towards the coverage percentage of this goal, as they have their own defined goals.

For QM rated software no further coverage calculation is expected on the detailed design level,
but the respective work products are expected to be created and reviewed.

Coverage of architectural design
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To achieve the coverage of the architectural design the completeness against the following work products is verified:

- :need:`wp__sw_arch_verification` - done by walkthrough (QM) or inspection (safety-critical parts)
- :need:`wp__sw_component_fmea` and :need:`wp__sw_component_dfa` for safety-critical parts
- :need:`wp__feature_fmea` and :need:`wp__feature_dfa` for safety-critical parts

Each architectural element has to be reviewed against the availability of the above artifacts.

Coverage of software requirements specifications
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

For a release the ``valid`` requirements need to have a complete test coverage of linked test cases.

Tests which are suitable for the coverage are:

- :need:`wp__verification_comp_int_test`
- :need:`wp__verification_feat_int_test`
- :need:`wp__verification_platform_int_test`
- :need:`wp__verification_sw_unit_test`

A requirement with a safety attribute which misses a ``FullyVerified`` link to a test case or misses the attribute ``complete test coverage`` is judged as not covered.
For QM software parts, it is not necessary to have the requirements attribute ``complete test coverage`` but each requirement needs to have at least one linked test case.

Relative amount of executed and passed tests
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The goal is to have all tests with linked ``valid`` requirements executed and passed for a release.


Static code analysis
^^^^^^^^^^^^^^^^^^^^
Static code analysis is performed to ensure compliance with coding standards and to identify potential issues early in the development process.
The respective tools (e.g. GitHub CodeQL) used for static analysis are mentioned in the :need:`doc__software_development_plan`.

Violations identified by the static code analysis tools are categorized based on their severity.

For QM software, the objective is a 100% closure rate of any Critical severity finding prior to release.
For safety‑critical software, the objective is a 100% closure rate of any Critical and High severity finding prior to release.

In other words, for QM software, the quality target is zero open findings classified as Critical at release.
For safety‑critical software, the quality target is zero open findings classified as Critical or High.

Remaining Medium severity findings are reviewed and justified by documented risk acceptance.

Where no severity rating is provided the violation is part of the coverage calculation and needs to be resolved to reach the defined goals.

Rule sets
"""""""""

The following rule sets are the minimum to be applied by every module. Modules may add further rules or tools
(e.g. ``clang-tidy``), but may not remove rules without a documented deviation.

.. list-table:: Static code analysis rule sets and severity classification
   :header-rows: 1
   :widths: 10,30,30,30

   * - Language
     - Tool and rule set
     - Critical / High
     - Medium and below
   * - C++
     - GitHub CodeQL with the query pack ``codeql/misra-cpp-coding-standards`` (MISRA C++:2023,
       see :need:`doc__cpp_coding_guidelines` and :need:`doc__cpp_code_analysis`)
     - Violations of MISRA rules of category *Mandatory* or *Required*
     - Violations of MISRA rules of category *Advisory*
   * - C++
     - GitHub CodeQL default code scanning suite (``c-cpp``)
     - Alerts with a ``security-severity`` of 9.0 or higher (Critical) and 7.0 to 8.9 (High)
     - All other alerts
   * - Rust
     - Clippy with the S-CORE lint profiles of ``score_rust_policies`` (``strict`` for safety-critical,
       ``relaxed`` for QM software) and ``rustc`` warnings, see :need:`doc__rust_coding_guidelines`
     - Lints configured as ``deny`` in the applicable profile
     - Lints configured as ``warn`` (counted under "Freedom from compiler warnings & errors")
   * - Rust
     - GitHub CodeQL default code scanning suite (``rust``)
     - Alerts with a ``security-severity`` of 9.0 or higher (Critical) and 7.0 to 8.9 (High)
     - All other alerts

Further improvements are foreseen to extend the checks to match demands of safety-critical software development.
Rules which are considered to be added (after evaluation) are:

    - codeql/cpp-queries:codeql-suites/cpp-code-scanning.qls
    - codeql/cert-cpp-coding-standards:codeql-suites/cert-cpp-l1.qls
    - codeql/cert-c-coding-standards:codeql-suites/cert-c-l1.qls

The static code analysis is executed for every module at least on each change of the main branch and before
each release. The results (SARIF) of the release state are kept as release artifacts and summarized in the
module verification report. A finding that is not fixed is justified in the source code at the finding location,
as described in :need:`doc__cpp_code_analysis`, and is listed in the module verification report.

Deviation
"""""""""

Any deviation of the coverage percentage value is documented as part of the module documentation.
A rationale for the deviation needs to be provided for an official release.


Test development
----------------

The verification steps as well as the development of test cases is done along with the implementation
of code. A full automation of tests should be achieved and the derived test cases should contain meta
data that gives further information as defined in :need:`gd_req__verification_link_tests`. The list of
relevant work products is shown above (as part of the development of the product).

The different environments that can be used for the test development are defined below.

Pre-existing test cases
^^^^^^^^^^^^^^^^^^^^^^^

The recommendations in the section `Reuse of existing test cases
<https://eclipse-score.github.io/process_description/main/process_areas/verification/guidance/verification_guideline.html#reuse-of-existing-test-cases>`__
of the :need:`gd_guidl__verification_guide` are followed. Any pre-existing test case (e.g. from OSS components)
is reviewed and adopted to follow the :need:`gd_guidl__verification_specification` and
:need:`gd_req__verification_link_tests`.

Test execution and result analysis
----------------------------------

The execution of the tests is based on a full automation defined by build pipelines. The analysis of
the test results needs to be performed by the :need:`rl__contributor`.

Release test execution
^^^^^^^^^^^^^^^^^^^^^^
Results of the test execution are captured in the verification reports for the modules and platform
as release work products documenting the clear pass/fail result for each executed test case id.
Also, any deviation in the test execution scope for skipped or not executed tests will be documented
in the release documentation and the respective reasoning will be provided.

Manual test execution
^^^^^^^^^^^^^^^^^^^^^

The automation rate for test case execution is expected to be above 99%.

Automated tests can be executed locally by the contributor before pushing code to the repository.
To support local test execution respective `bazel test ...` commands are provided as part of the module and feature documentation.

When a manual test is considered to verify a requirement or architectural element, the respective links need to be established as for any other automated test case.
The script for manual testing uses the same templates as any other automated test including the Record Properties.
Therefore, these test cases require a script to be provided which describes how to execute the test case manually step by step.
The script and its execution will be part of the test reporting and traceability and need to be reviewed in the PR as part of the verification activities.
Within the review an approver confirms that automation is not feasible for the specific test case.

In contrast to automated result comparison of an automated test case, the feedback from the test executor is logged for manual tests.
The script will wait for the user input to proceed to the next step and describe the expected result after each step.
The user input can be judged as confirmation that the expected result is achieved.
The final result will be `PASSED` or `FAILED`, based on the test executors confirmation.

The results of the manual testing should be reconfirmed during subsequent verification cycles
to ensure their continued validity especially for major release versions and to avoid regression issues.

Verification of non-functional requirements
-------------------------------------------

Similar to the rare case of manual test execution also some requirements may not be verifiable by test but by other manual verification methods, e.g. checklist based analysis.

To verify such a non-functional or not feasibly testable requirement, the respective links for traceability need to be
established as for any other automated or manual test case. Therefore, the documentation for non-functional verification uses
the same templates as automated or manual test and especially includes the Record Properties.

The Record Properties for non-functional verification is set to testtype `manual-requirement-verification`.

The non-functional verification requires a script to be provided which describes the analysis steps performed and their result.
The script and its execution will be part of the test reporting and traceability and need to be reviewed in the PR as part of the verification activities.
Within the review an approver confirms that automated or manual testing is not feasible for the specific analyzed requirement.

In contrast to automated result comparison of an automated test case, the verification justification is logged for non-functional requirement.
The documentation in form of a script will log a clear result so that it can be judged as confirmation that the expected result is achieved.
The final result will be `PASSED` or `FAILED`, based on the test executors confirmation.

The results of the non-functional verification activities should be reconfirmed during subsequent reviews or verification cycles
to ensure their continued validity especially for major release versions and to avoid regression issues.

Test selection and regression testing
-------------------------------------

All existing automated test cases should be executed within continuous integration pipelines to verify initially developed
components or software changes. A specific selection of sub sets is not planned. The fact that all existing and
automated tests get executed continuously covers the approach to identify regressions.

Additionally, all manual verification activities verifying requirements or architectural elements shall be carried out at minimum for major version releases to avoid regressions.
Their results shall be documented as part of the verification reports.
Committers are responsible for ensuring that the manual and non-functional verification is still valid when performing a feature release.
Remark: When the release baseline of a feature is intended to be used as a basis for later major version releases
the pre-check of manual verification activities ease the later platform integration and verification process.

Work products and traceability
------------------------------

The traceability between verification relevant work products is one of the defined objectives.
An overall overview of the different work products and their relationship is given in project
context - see :need:`wp__verification_plan`.

The work products are related to verification can be found in :need:`wp__verification_plan`.

The link between a test specification and the respective requirement or design specification is given by the
identifier of the reference annotated to the verification specification.

Environments and resources
==========================

Roles
-----

In general, the different roles of this project are defined within the Process documentation:
:need:`rl__project_lead`. The following roles are crucial to comply with the aspects defined in this
document:

#. The :need:`rl__contributor` needs to make sure that the objectives of the software integration and verification are
   fulfilled when contributing to the project.
#. The :need:`rl__committer` needs to verify that the :need:`rl__contributor` has fulfilled the expected objectives.

In this way roles are followed as defined in :need:`doc_concept__verification_process`.

Independence of verification
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

As there are no separated roles for a software developer and test developer with :need:`rl__contributor` and
:need:`rl__committer` it is important to achieve independence. This is done by having different
people responsible for the test implementation and the actual code which gets tested.

The following test level fall in the responsibility of the :need:`rl__testing_community`:

* :need:`wp__verification_comp_int_test`
* :need:`wp__verification_feat_int_test`
* :need:`wp__verification_platform_int_test`

Still a :need:`rl__contributor` of one function in a component doesn't prevent them from writing tests
for other functions they do not own.
Independence is achieved by the establishment of :need:`rl__testing_community` performing reviews.

The following test level fall in the responsibility of the :need:`rl__contributor`:

* :need:`wp__verification_sw_unit_test`

Unit tests can be the developed by the same :need:`rl__contributor` who also contributed the unit code.
A level of independence is achieved as the review process demands to have a review by a :need:`rl__committer`
different to the author of a Pull Request. This is also described in process requirement :need:`gd_req__verification_independence`.

Note that, each :need:`rl__contributor` of the project acts in a publicly visible space where also
others see the contribution and have the possibility to perform additional reviews independent from
the :need:`rl__committer` and :need:`rl__testing_community`.

Tools
-----

The list of the tools mentioned here does not reflect the full list of tools that are used for the whole project. Only
tools that have an important impact on the test execution and reporting are given here. A full list of tools (and their
versions) is maintained by :doc:`tool_management`. The aim of the given list here is to provide a better picture of
the software test strategy and corresponding processes.

.. rubric:: Bazel

The main build environment of the project is based on `Bazel <https://bazel.build>`__. It it used to build software
components, documentation, and automated tests.

.. rubric:: GoogleTest (gtest)

The software components of the project written in C++ are unit tested with the help of
`GoogleTest <https://google.github.io/googletest/>`__.

.. rubric:: Code Coverage (llvm-cov/llvm-profdata)

For C++ code the structural coverage reached by unit testing in the project is evaluated by the llvm-cov/llvm-profdata tool chain
`llvm-cov <https://llvm.org/docs/CommandGuide/llvm-cov.html>`__ and `llvm-profdata <https://llvm.org/docs/CommandGuide/llvm-profdata.html>`__ are part of the LLVM toolchain.

The C++ unit test tooling supports several coverage metrics:

- "line" - used in S-CORE for the ``structural-statement-coverage`` method
- "branch" - used in S-CORE for the ``structural-branch-coverage`` method
- "function" - used in S-CORE for the ``structural-function-coverage`` as additional supporting coverage value for further analysis.

Note: Rust coverage evidence in S-CORE is primarily generated via Rust/Ferrocene tooling. llvm-cov/llvm-profdata may be used in dedicated host-based LLVM workflows, but this is not the default Rust coverage reporting path.


.. rubric:: Integration Testing Framework (ITF)

The integration of software components can be verified with the help of the ITF. It allows the definition and execution
of test based on `pytest <https://pytest.org>`__.

.. rubric:: Rust

The platform developed in this project supports `Rust <https://www.rust-lang.org>`__ as a programming language. Its
built-in test framework is used to test respective software components.


Verification setups and variants
--------------------------------

Different test frameworks are used to verify software components and their integration into the platform (see Tools
section above). Driven by that the following test setups can be derived:

#. GoogleTest
#. Rust
#. ITF

All defined setups are used to run automated tests within continuous integration pipelines.


Test execution environment and reference hardware
-------------------------------------------------

The platform is consisting solely on features that are considered as "middleware" as the layer
above the hardware abstraction layer. The platform itself does not require to be running on
a specific hardware. It integrates with an POSIX Operating System which is the first level of
abstraction to the physical hardware.

This POSIX OS based simulation environment will operate on aarch64 and x86_64 architecture with QNX and Linux
flavours as Operating System, to be close to later target hardware OS and architectures.

To also ease the reuse and execution of unit tests on various type of hardware the unit tests are executed
matching OS and HW architectures (aarch64 and x86_64) which are e.g. build by the reference integration.

The integration of the platform on a target device and the respective verification and validation
should be considered by the distributor of the platform. On target integration tests that are
running on a reference hardware in context of this project can be taken as a starting point.

See also the respective AoU: :need:`aou_req__platform__testing` and :need:`aou_req__platform__test_completion`.

**The reference hardware is not yet decided.**

Reference hardware interaction with infrastructure
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Once the reference hardware is decided, this section will inform about the location of the
reference hardware, how it interacts with the CI system and how access rights are handled.
This includes physical maintenance as well as virtual access.
