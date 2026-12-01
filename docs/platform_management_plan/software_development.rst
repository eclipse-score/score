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
.. _sw_development:

Software Development Plan
-------------------------

.. document:: Software Development Plan
   :id: doc__software_development_plan
   :status: valid
   :version: 1
   :safety: ASIL_B
   :security: YES
   :realizes: wp__sw_development_plan[version==1]
   :tags: platform_management

Purpose
+++++++

The main purpose of the software development plan is to define several software development related conditions:

* selection of design and programming language
* design guideline
* coding guideline (e.g. MISRA, can also include style guide or naming convention)
* SW configuration guideline
* development tools

Objectives and Scope
++++++++++++++++++++

Objective is to define the main SW development policies as defined in the "Purpose" in an ISO 26262 and ASPICE compliant manner.
Scope is the complete SW platform and the development parts of the process.

Approach
++++++++

Selection of design and programming language
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

For the selection of design and programming language a stakeholder requirement is defined in :need:`stkh_req__dev_experience__prog_languages`,
which is based on experience. The criteria for selection are based on the following aspects:

* Unambiguous definition of syntax and semantics
* Suitability for specifying and managing for safety related requirements and design
* Support of modularity, abstraction and encapsulation
* Support of the use of structured constructs

The selected languages form the stakeholder requirements were analysed in the following table:

.. list-table:: Selection of design and programming language
   :header-rows: 1
   :widths: 33,33,33

   * - Criteria
     - C++
     - Rust
   * - Unambiguous definition of syntax and semantics
     - Standardized, strict syntax, strong tooling
     - Strict syntax, single compiler, strong tooling
   * - Suitability for safety related programming
     - Certified tools, MISRA, static analysis, traceability
     - Compiler-enforced safety, strong type system, documentation, emerging safety support, certified tools
   * - Support of modularity, abstraction and encapsulation
     - Classes, templates, modules, access control
     - Modules, crates, traits, strong visibility control
   * - Support of the use of structured constructs
     - Full support for structured programming
     - Full support, enforced by language design

S-CORE allows the use of two programming languages:

**C++ with the language set of C++17** - in case additional elements from C++20 are needed this will be considered by
:need:`rl__safety_manager`, :need:`rl__security_manager` and :need:`rl__quality_manager`
and based on their analysis decided by the project lead circle (:need:`rl__project_lead`).

**Rust - in Edition 2021** - the edition used for compilation is set centrally by the ``default_edition`` of the
Rust toolchain provided by `score_toolchains_rust <https://github.com/eclipse-score/toolchains_rust>`__;
Bazel targets shall not set a different edition via their own ``edition`` attribute. The formatter edition in the central
``rustfmt.toml`` of `score_rust_policies <https://github.com/eclipse-score/score_rust_policies>`__ is kept
consistent with it, but does not determine the compiled language edition.
A change of the edition is decided in the same way as described for C++ above and applied to both settings.
For the Rust code of ASIL rated units the "safe subset" shall be used where possible, which is checked by the compiler
by configuration of ``#![forbid(unsafe_code)]`` in ``lib.rs``. Where ``unsafe`` code cannot be avoided
(e.g. FFI, shared memory or low-level synchronization), it shall be kept to a minimum, encapsulated behind a safe API,
and every ``unsafe`` block shall be justified by a ``// SAFETY:`` comment, which is checked in the code review
and by the Clippy lint ``undocumented_unsafe_blocks`` once provided by the central Rust policies (see below).

C language is allowed in incubation phase, as long it is compilable be the selected compiler, but not for a S-CORE release.

For specifying **Detailed Design** (like for the Architecture) a mixture of UML diagrams and natural language is used.
Additionally for the Detailed Design linking to code, Doxygen style comments are used.
This is described in :need:`doc_concept__imp_concept` and guided by :need:`gd_temp__detailed_design`

Design guideline
^^^^^^^^^^^^^^^^

The design guideline is defined in :need:`doc_concept__imp_concept` and :need:`gd_guidl__implementation`.

API guidelines
^^^^^^^^^^^^^^

To provide the user with a consistent approach on the use of APIs, there are guidelines documented in :need:`doc__api_guidelines`
and :need:`doc__rust_api_design`, this defines for example the error handling concept or rules to improve user experience.

Coding guidelines
^^^^^^^^^^^^^^^^^

**C++** - see :need:`doc__cpp_coding_guidelines`

**Rust** - see :need:`doc__rust_coding_guidelines`

SW configuration guideline
^^^^^^^^^^^^^^^^^^^^^^^^^^

S-CORE distinguishes three kinds of configuration:

* **Pre-compile time configuration** (e.g. feature selection, compile-time constants)
  is done in code and via the Bazel build configuration. It is covered by the coding
  guidelines and the compiler settings.
* **Post-compile time static configuration** of platform and application components
  (e.g. instance specifiers, multiple instantiation, provided/required capabilities)
  shall follow the common S-CORE configuration guideline and configuration model,
  see :need:`doc__configuration_model`.
* **Post platform startup configuration** (e.g. vehicle coding and calibration
  parameters) is provided to user applications at runtime via the S-CORE
  communication feature, see :need:`doc__config_mgmt`.

The configuration guideline will define binding rules for naming conventions, usage of
unique identifiers, storage location and format of configuration files, and the
structure of configuration parameters (mandatory/optional fields, default values).

Until the guideline is released, the following practice applies: post-compile time
static configuration is provided as JSON files, which are validated against a JSON schema
provided by the module where available. The FlatBuffers binary configuration offered by
baselibs is not used for safety-relevant components until the generation of the binary
from JSON is qualified. Each module documents the location and
format of its configuration files. The integrator provides the configuration
files for the target deployment (see the reference integration).

Compiler settings and static code analysis configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Compiler settings and the configuration of the static code analysis tools are not defined per module,
but maintained centrally as versioned Bazel modules, which every S-CORE module consumes via ``bazel_dep``:

**C++** - `score_cpp_policies <https://github.com/eclipse-score/score_cpp_policies>`__ provides

* the GCC compiler warning levels ``minimal_warnings``, ``strict_warnings``, ``all_wall_warnings`` and the
  ``warnings_as_errors`` toggle for Linux and QNX
  (see `warnings documentation <https://github.com/eclipse-score/score_cpp_policies/blob/main/docs/warnings.md>`__).
  All C++ code shall be built at least with ``minimal_warnings`` together with ``warnings_as_errors``.
  For code of safety- or security-relevant components ``strict_warnings`` is recommended.
  A module may define its own warning features instead, if they are at least equivalent to the central ones.
* the clang-tidy baseline configuration
  (see `.clang-tidy <https://github.com/eclipse-score/score_cpp_policies/blob/main/clang_tidy/.clang-tidy>`__).
  Each module maintains its own ``.clang-tidy``, which shall contain at least the checks of the baseline and may
  extend them (tailoring per module). clang-tidy shall be executed in the CI of each module.
* the sanitizer configurations used for dynamic code analysis.

The toolchains themselves (compiler versions, target platforms) are provided by
`score_bazel_cpp_toolchains <https://github.com/eclipse-score/bazel_cpp_toolchains>`__.

**Rust** - `score_rust_policies <https://github.com/eclipse-score/score_rust_policies>`__ provides the Clippy
integration in a ``strict`` variant (for safety-relevant code) and a ``relaxed`` variant (for tooling and tests)
as well as the ``rustfmt`` configuration.

* Each module shall run Clippy in its CI via the ``clippy_strict`` aspect of ``score_rust_policies``
  with ``fail_on_violation=true``. Currently this applies Clippy's default lint groups
  (correctness, suspicious, style, complexity, perf), because both Clippy variants only define the minimum
  supported Rust version.
* The additional lints and the release profile listed in :need:`doc__rust_coding_guidelines` describe the
  target state and become mandatory once they are provided centrally in ``score_rust_policies``.
  ``[lints]`` and ``[profile]`` sections in a module's ``Cargo.toml`` are not applied to Bazel builds.
* Modules containing ``unsafe`` code should run Miri in CI to detect undefined behavior.

Static code analysis is performed per module. The reference integration does not run Clippy or clang-tidy again,
but runs CodeQL across the integrated modules. The Rust toolchains are provided by
`score_toolchains_rust <https://github.com/eclipse-score/toolchains_rust>`__.

The rationale and the mapping of these settings to the coding guidelines are described in
:need:`doc__cpp_code_analysis` and :need:`doc__rust_coding_guidelines`.

SW development tools
^^^^^^^^^^^^^^^^^^^^

This list will evolve into the complete "Tool List" :ref:`tools` for the S-CORE project used for
tool evaluation and qualification. In the moment the :need:`doc__verification_plan`
contains additional tools used in verification.
Tools for code analysis (static/dynamic) as discussed in :need:`doc__cpp_code_analysis` are documented here.

.. rubric:: GitHub

is used for hosting, versioning and contribution of the software. Within
pull requests it's possible to contribute. For contribution a separate process description is
:need:`doc__contr_guideline` available. In the discussion section the information regarding meeting
minutes and Working Sections were stored. Within issues can bugfixes, improvements, blank issues
set up. It's also possible to report there Security vulnerabilities. GitHub Actions is used
as a support for continuous integration.

The following GitHub features are activated to improve security :need:`doc__platform_vulnerability_mgt_plan` and quality for software development:
* **GitHub Dependabot** - Automated dependency vulnerability detection and update pull requests
* **GitHub Advanced Security** - Code scanning and secret scanning capabilities where available (CodeQL)

.. rubric:: Sphinx

is used for software documentation to generate html-sides from reStructuredText.

.. rubric:: Sphinx-Needs

is used for docs-as-code :need:`doc_tool__doc_as_code` based documentation that is created
and managed by the sphinx documentation generator. With "needs" objects, created in rst-files,
requirements, static architecture views and other Sw development documentation is generated. Sphinx-Needs is 100% compliant to
Sphinx and reStructuredText.

.. rubric:: PlantUML

this UML drawing tool is used for dynamic and static diagrams for unit interaction. Also for dynamic architecture views.

.. rubric:: Draw.io

this drawing tool is used to create flowcharts and diagrams for all uses where PlantUML is not suited
e.g. in process or concept descriptions

.. rubric:: Host Compiler C++

GCC is used as host C++ compiler with its associated linker. It's used as a development (compilation and linking) and verification tool
as it generates compiler warnings, offers sanitizers and builds unit tests and binaries for SW integration testing.

.. rubric:: Target Compiler C++

QCC the qualify-able compiler/linker from Blackberry offered together with its Posix conform Operating System QNX is planned to be used for target compilation.

.. rubric:: Clang-tidy

is used in conjunction with the Clang compiler to perform static analysis. The baseline configuration is
maintained in `score_cpp_policies <https://github.com/eclipse-score/score_cpp_policies>`__.

.. rubric:: GitHub CodeQL

For Static Code Analysis, `CodeQL <https://codeql.github.com/>`__ is used to identify potential vulnerabilities, weaknesses, and code quality issues in the software components of the project.
It is integrated into the CI pipeline to ensure that any new code changes are automatically analyzed for potential issues.

Core features of CodeQL include:

- **Vulnerability Detection**: CodeQL can identify known vulnerabilities in the codebase by comparing it against a database of known issues.
- **Custom Queries**: Developers can write custom queries to identify specific patterns or issues in the codebase that are relevant to the project's security and quality standards.
- **Integration with CI**: CodeQL can be integrated into the CI pipeline to automatically analyze code changes and provide feedback on potential issues before they are merged into the main codebase.
- **Reporting**: CodeQL provides detailed reports on identified issues, including severity levels and recommendations for remediation.
- **Support for Multiple Languages**: CodeQL supports multiple programming languages, including C++, Rust, and others used in the project.

CodeQL has the capability to identify a wide range of issues, including security vulnerabilities, code quality problems, and potential bugs.

Examples of capabilities include:

- unsafe data flows and control flow (e.g., tainted data flows, unreachable code, missing checks before sensitive calls)
- potential runtime errors (e.g., null pointer dereferences, buffer overflows)
- code quality issues (e.g., dead code, unused variables)
- incorrect use of APIs (e.g., misuse of cryptographic functions, incorrect error handling)
- compliance with coding standards (e.g., naming conventions, code complexity)
- violations of project-specific coding guidelines (e.g., use of certain libraries, adherence to architectural patterns)

Custom queries can be developed to identify specific patterns or issues that are relevant to the project's security and quality standards.
This allows for a tailored approach to static code analysis that aligns with the project's specific requirements and goals.

.. rubric:: Host Compiler Rust

The pre-built Ferrocene toolchains provided by
`score_toolchains_rust <https://github.com/eclipse-score/toolchains_rust>`__ are used for host (Linux) builds.

.. rubric:: Target Compiler Rust

The qualified `Ferrocene <https://github.com/ferrocene>`__ compiler is planned to be used.

.. rubric:: Bazel

The main build environment of the project is based on `Bazel <https://bazel.build>`__. It it used to build software
components, documentation, and automated tests.
