..
   *******************************************************************************
   Copyright (c) 2026 Contributors to the Eclipse Foundation

   See the NOTICE file(s) distributed with this work for additional
   information regarding copyright ownership.

   This program and the accompanying materials are made available under the
   terms of the Apache License Version 2.0 which is available at
   https://www.apache.org/licenses/LICENSE-2.0

   SPDX-License-Identifier: Apache-2.0
   *******************************************************************************

DR-009-Int: Public module interfaces and derived Bazel visibility
=================================================================

- **Date:** 2026-12-07

.. dec_rec:: Public module interfaces and derived Bazel visibility
   :id: dec_rec__int__module_interface_visibility
   :status: accepted
   :version: 1
   :context: Integration
   :decision: Option 3 - Interfaces needed to build, configure and integrate target software, including module documentation, are Public; module quality artefacts and the Feature Integration Test harness (I-9b) are Integration-accessible interfaces created in the module context of DR-008-int; development tools are Private

Context
-------

S-CORE modules are consumed in two ways:

1. **Module → module**: A module depends on another module with a regular ``bazel_dep``.
   The consumer can only use targets with matching Bazel
   `visibility <https://bazel.build/concepts/visibility>`_. Each dependency of those targets
   must also resolve in the consumer's context. The consumer never sees a ``bazel_dep``
   or ``use_extension`` that the provider marks with ``dev_dependency = True``.
2. **reference_integration → module**: ``reference_integration`` consumes modules like any other
   module, as in (1). In addition, :need:`dec_rec__int__scope_reference_integration` lets it run
   module verification in the module's own context. For that verification, reference_integration
   does not need public visibility or non-dev dependencies.

Visibility and ``dev_dependency`` are two separate Bazel settings, but they depend on each other.
Visibility only restricts which targets may depend on a target. It does not prevent a consumer from
invoking a private test target directly, for example with ``bazel test @module//:test``. Such an
invocation still requires every dependency of the target and every ``load()`` in its package to resolve in
the consumer's dependency graph. A test that needs a dev dependency (``dev_dependency = True``), such as
test harness tooling, therefore cannot be run from another module, whatever its visibility:

* If a target is **public**, consumers can build it. All its ``deps``, ``data`` and ``load()``
  statements must therefore come from **non-dev** dependencies.
  Toolchains are an exception: they are registered by the root module. The C++ and Rust toolchain
  modules are therefore dev dependencies, and the consumer provides the toolchains.
* If a target is **private**, it can use dev-only tooling freely, but consumers cannot reach it.

So the set of public interfaces decides which modules must be non-dev dependencies.
There is a trade-off between many and few public interfaces:

* **Many public interfaces** have these properties:

  * Consumers can run more checks against other modules in module → module integration, so issues
    are found early. The cost is a larger surface for issues. Too many early checks can also have a negative
    effect: the same issue is discovered in parallel by multiple modules, and each of them has to analyse
    and resolve it.
  * Tooling, for example documentation, test, image and analysis tooling, may leak into the dependency
    graph of every consumer. It is not meant for the embedded target, but it takes part in version
    resolution together with the target software. If tooling and target software require incompatible
    versions of the same module, the root module must resolve the conflict with a version override (see Bazel
    `single_version_override <https://bazel.build/rules/lib/globals/module#single_version_override>`_ and
    `multiple_version_override <https://bazel.build/rules/lib/globals/module#multiple_version_override>`_).
  * Every public interface will be used as such by consumers, whatever its intended purpose. Renaming,
    moving or changing a public target, its macro arguments or its dependencies can break consumers.
    This applies to tooling and test interfaces as much as to the target software API.

* **Few public interfaces** have these properties:

  * Consumers cannot use interfaces they need, for example mocks of a dependency in their own unit tests
    or examples in showcases.
  * Less version alignment of tool modules is required between modules, so multiple tool versions may be
    in flight. Whether this needs to be prevented, or whether monitoring of minimum versions is sufficient,
    is open for discussion.
  * Fewer checks run in module → module integration, so more issues are found first in
    reference_integration.

A non-dev dependency enforces a minimum version of the required module onto all downstream modules
(Minimal Version Selection). For example, a module that requires version 2.0 of a tool module forces
every downstream module to version 2.0 or higher. Incompatible requirements must be resolved in every
root module (e.g. with ``single_version_override`` or ``multiple_version_override``).
Especially for tool modules, it should be decided if a minimum version needs to be enforced from
module to module.

reference_integration is the tooling to release a defined set of modules
(:need:`dec_rec__int__scope_reference_integration`). It pins the versions of the target software modules of
a release. Pinning of tool modules depends on their dependency setting: it is optional for dev
dependencies and required for non-dev dependencies.

This decision record defines the general categories of module interfaces and the Bazel visibility
for each. A module can derive its ``dev_dependency`` setting from it.

Goals
^^^^^

Goals are weighed against each other when comparing the options. Each goal corresponds to at least one
criterion of the `Comparison`_ table.

- **G-1 Minimal consumer dependency graph:** A module that integrates another target software module
  (module → module) or is integrated by reference_integration only receives the dependencies needed
  for this integration.
- **G-2 Low version conflict risk and controlled tool versions:** The need to align tool versions is reduced
  to the required minimum. Tooling does not influence the resolved versions of target software dependencies,
  so tooling updates do not block target software updates and vice versa.
- **G-3 Small breaking-change surface:** Public interfaces are reduced to the required minimum.
- **G-4 Usable interfaces:** No patches are necessary to access required interfaces.
- **G-5 Balanced early issue detection:** Integration issues between modules, for example version conflicts,
  incompatible interfaces, or different resolved versions that make tests fail, are detected and fixed as
  early as possible, ideally in module → module integration before they reach reference_integration. Early
  checks are balanced against the effort of several modules analysing and resolving the same issue, or
  adapting to the same forced tool update.

Visibility Levels
-----------------

.. list-table:: Visibility levels
   :header-rows: 1
   :widths: 16 36 24 24

   * - Level
     - Definition
     - Reachable by
     - Required dependencies
   * - **Public**
     - ``//visibility:public``
     - All consumers
     - Non-dev
   * - **Integration-accessible**
     - Private visibility. Built and executed in the module context, where the module is built in its own
       repository with its dev dependencies: by the module's own CI, and by reference_integration through
       the tooling of :need:`dec_rec__int__scope_reference_integration` to create the quality artefacts
       of a releasable combination of modules. Consumers cannot run these targets in their own context:
       direct invocation ignores visibility, but the dev dependencies do not resolve.
     - The module itself, reference_integration in the module context
     - Dev
   * - **Private**
     - Private visibility. Only used during development of the module, no release artefacts.
     - The module itself
     - Dev

.. _dr_009_int_interface_categories:

Interface Categories
--------------------

The table lists the visibility level of each interface category for each decision option.
The comment column rates the interface visibility: ``+`` benefit, ``-`` drawback.

.. list-table:: Interface categories and visibility by option
   :header-rows: 1
   :widths: 7 20 20 27 26

   * - ID
     - Interface
     - Visibility by option
     - Typical targets
     - Comment
   * - I-1
     - Library (API)
     - Public
     - ``cc_library``, ``rust_library`` forming the module API
     - | Mandatory.
       | Implementation details stay Private.
   * - I-2
     - Daemon / application binary
     - Public
     - ``cc_binary``, ``rust_binary`` deployed on the target
     - Mandatory.
   * - I-3
     - Build rules, code and configuration generators, configuration schemas
     - Public
     - Starlark rules and macros (``.bzl``), generator tools invoked by users, ``exports_files`` or
       ``filegroup`` of configuration schemas
     - | Mandatory.
       | Generator runtimes are non-dev; keep them separate from dev tool setup.
       | Runtime configuration files are not public on their own. They are provided together with I-6 or I-9a.
   * - I-4
     - Build configuration flags
     - Public / Private
     - ``bool_flag``, ``string_flag``, ``label_flag``
     - | Public for integration variants.
       | Private for development flags.
       | ``+`` Integrators select variants without patches.
       | ``-`` Each public flag is a supported variant.
   * - I-5
     - Test doubles (mocks, fakes, stubs) for provided interfaces
     - Public
     - ``testonly`` ``cc_library``, ``rust_library``
     - | ``+`` Consumers reuse test doubles maintained with the API.
       | ``-`` The unit test framework (e.g. ``googletest``) becomes a non-dev dependency.
   * - I-6
     - Examples and showcase applications, including their runtime configuration files
     - Public
     - ``cc_binary``, ``rust_binary`` demonstrating the module, ``exports_files`` of their configuration
     - | ``+`` Integrators may reuse examples in showcases.
       | ``-`` Examples must only use non-dev dependencies.
   * - I-7
     - (Platform) Stakeholder and feature requirements, architecture, Assumptions of Use
     - Public
     - Needs data of the platform and process documentation modules
     - | Provided by documentation modules, not by target software modules.
       | Public documentation targets (I-8) reference them, so they are non-dev dependencies of target
         software modules if I-8 is Public.
   * - I-8
     - (Module) Component requirements, architecture, Assumptions of Use
     - | Option 1: Public
       | Option 2: Public
       | Option 3: Public
       | Option 4: Int.-accessible
     - ``docs``, ``docs_bundle`` and their needs data
     - | Consequences if Public:
       | ``+`` A module can link to the needs of another target software module in its own documentation build.
       | ``+`` The existing generation of bidirectional traceability in reference_integration is unchanged.
       | ``-`` Documentation tooling becomes non-dev and its version is resolved with target software dependencies.
       | ``-`` The process version, including metamodel checks, is coupled with target software updates.
   * - I-9a
     - Test applications, including their runtime configuration (Feature Integration Tests)
     - | Option 1: Public (mandatory)
       | Option 2: Public (mandatory)
       | Option 3: Public or Int.-accessible
       | Option 4: Public or Int.-accessible
     - | ``testonly`` ``cc_binary``, ``rust_binary`` test applications. ``cc_test``, ``rust_test`` test applications with pass criteria.
       | ``exports_files`` configuration files which are coupled to the implementation of the test applications.
     - | In Options 3 and 4 the module owner decides per test application. Test applications may be reused, for example in
         Platform Integration tests, and are then Public. All others stay Int.-accessible.
       | Consequences if Public:
       | ``+`` Integrators may reuse test applications with their own test harness.
       | ``-`` Test application may pull in further non-dev dependencies. Only Public test applications
         count for the derived dev_dependency rule.
       | ``-`` Every Public test application is part of the breaking-change surface.
   * - I-9b
     - Feature Integration Test harness
     - | Option 1: Public
       | Option 2: Public
       | Option 3: Int.-accessible
       | Option 4: Int.-accessible
     - Test rules, test environments, image creation and image test tooling (e.g. ``score_itf``, ``score_rules_imagefs``)
     - | Consequences if Public:
       | ``+`` Other consumers can invoke the module's Feature Integration Test harness.
       | ``-`` Test harness and image tooling, including additions beyond standard S-CORE tools, become non-dev dependencies in the consumer graph.
       | ``-`` Tool versions need to be resolved in each consumer graph.
       | ``-`` Module-level results reflect the module's resolved dependencies, not necessarily the integrated release graph.
   * - I-10
     - Module quality artefacts
     - | Option 1: Public
       | Option 2: Int.-accessible
       | Option 3: Int.-accessible
       | Option 4: Int.-accessible
     - ``cc_test``, ``rust_test``, ``py_test``, component integration tests, unit tests and their harness,
       coverage reports, static code analysis results (for example CodeQL), traceability checks
     - | Consequences if Public:
       | ``+`` Consumers can run the module's tests and generate its quality artefacts in their own build context.
       | ``-`` Test, coverage and analysis tooling, including module-specific add-ons, become non-dev dependencies in the consumer graph.
       | ``-`` Tool versions need to be resolved in each consumer graph.
       | ``-`` Module-level results reflect the module's resolved dependencies, not necessarily the integrated release graph.
   * - I-11
     - SBOM, license scan, software composition analysis
     - | Option 1: Public
       | Option 2: Int.-accessible
       | Option 3: Int.-accessible
       | Option 4: Int.-accessible
     - SBOM generation, dependency license and vulnerability scans
     - | Consequences if Public:
       | ``+`` Consumers can generate module-level SBOMs and dependency scans.
       | ``-`` SBOM and scan tooling become non-dev dependencies in the consumer graph.
       | ``-`` Tool versions need to be resolved in each consumer graph.
       | ``-`` Module-level results reflect the module's resolved dependencies, not necessarily the integrated release graph.
   * - I-12
     - Development tools
     - Private
     - Linters (e.g. ``clang-tidy``, ``rust-clippy``), formatters (e.g. ``clang-format``), copyright header checks,
       compiler warning policies (toolchain settings), IDE support, language servers, live preview
     - | ``+`` Clean consumer graph.
       | ``+`` Not rerun by reference_integration, results are not release relevant.

Alternatives Considered
-----------------------

All options keep I-1 to I-7 **Public** and I-12 **Private**. They differ in which interfaces
required for generating the release quality artefacts are made **Private** (**Integration-accessible**).

Option 1: All release relevant artefacts public
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Everything that is relevant for the release is Public, including the Feature Integration
Test harness (I-9b), module documentation (I-8), module quality artefacts (I-10) and SBOM (I-11).
There is no Integration-accessible level.

* ``+`` Every consumer can create all release artefacts of a module without additional tooling
* ``+`` Minimal Version Selection aligns tool versions across all modules automatically
* ``-`` Test, coverage, analysis, SBOM, documentation and Feature Integration Test tooling become non-dev
  dependencies of every target software module, including module-specific test add-ons
* ``-`` A tool update in one module is enforced on all downstream modules
* ``-`` Largest breaking-change surface: documentation, test harness, quality artefact and SBOM targets
  become Public and will be used by consumers, so changes to them can break downstream modules
* ``-`` Contradicts :need:`dec_rec__int__scope_reference_integration`

Option 2: Module quality artefacts (I-10, I-11) private
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Module quality artefacts and SBOM (I-10, I-11) are Integration-accessible. The Feature Integration Test harness
(I-9b), the Feature Integration Test applications (I-9a) and module documentation (I-8) stay Public.

* ``+`` Coverage, static analysis and SBOM tooling stay dev
* ``+`` Every consumer can run the Feature Integration Tests of a module
* ``+`` A module's own documentation build can link to the needs of other target software modules
* ``-`` Because tests can be executed from outside the module, every test add-on used by the Feature
  Integration Tests becomes a non-dev dependency. This is not limited to the standard S-CORE test tools.
* ``-`` Test harness, image and documentation tooling updates are enforced on all downstream modules
* ``-`` Public test harness and documentation targets will be used by consumers and add to the
  breaking-change surface
* ``-`` Module quality artefacts and SBOM can only be recreated with the module-context tooling of
  :need:`dec_rec__int__scope_reference_integration`

Option 3: Module quality artefacts and test harness (I-9b, I-10, I-11) private
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

As Option 2, and the Feature Integration Test harness (I-9b) is Integration-accessible as well.
The module owner decides per Feature Integration Test application (I-9a) whether it is Public, for example
because it is reused in Platform Integration tests, or Integration-accessible. Module documentation (I-8)
stays Public.

* ``+`` No test tooling and no module-specific test add-on enters the consumer graph
* ``+`` Test applications only become a supported interface where reuse is intended
* ``+`` A module's own documentation build can link to the needs of other target software modules
* ``+`` The existing generation of bidirectional traceability in reference_integration is unchanged
* ``-`` Documentation tooling updates, including metamodel check rollouts, are enforced on all downstream
  modules and may need temporary overrides
* ``-`` Public documentation targets and linkable need IDs will be used by consumers and add to the
  breaking-change surface
* ``-`` Feature Integration Tests, module quality artefacts and SBOM can only be recreated with the
  module-context tooling of :need:`dec_rec__int__scope_reference_integration`, also by integrators of a
  subset of modules
* ``-`` Test tooling issues are found first in reference_integration, which takes over more of the
  integration burden

Option 4: Documentation, module quality artefacts and test harness (I-8, I-9b, I-10, I-11) private
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

As Option 3, and module documentation (I-8) is Integration-accessible as well. I-9a stays a per-application
decision of the module owner.

* ``+`` The consumer graph contains target dependencies, generator runtimes and test libraries only
* ``+`` Modules can adopt tool updates independently. reference_integration is able to enforce a minimum
  version if needed.
* ``+`` Smallest breaking-change surface: only interfaces needed to build, configure and integrate target
  software are Public and can be used by consumers
* ``-`` The existing generation of bidirectional traceability in reference_integration needs to be changed
* ``-`` A module's own documentation build is limited to resolving links to platform needs (I-7).
* ``-`` As Option 3, release artefacts can only be recreated with the module-context tooling, and most
  issues are found first in reference_integration

Other alternatives were discarded:

* **Consumer-side patches** (``single_version_override`` with patches): Every consumer maintains its
  own visibility changes. This does not scale and hides the interface definition from the module owner.
* **Test companion module** (all test, documentation and quality artefact targets Public in a second
  module, see `Companion modules`_): Build-only consumers keep a clean dependency graph, but every
  integrator of the test companion module resolves its tooling versions in its own graph. For integrators,
  the effect is the same as Option 1, so it is a variant of Option 1 and not a separate option.

Comparison
----------

The criteria are labelled with the goal they relate to.

.. list-table:: Options comparison
   :header-rows: 1
   :widths: 32 17 17 17 17

   * - Criterion
     - Option 1
     - Option 2
     - Option 3
     - Option 4
   * - Tooling in the consumer dependency graph (G-1)
     - Test harness, test, analysis, SBOM and documentation tooling, including module-specific add-ons
     - Test harness and documentation tooling, including module-specific add-ons
     - Documentation tooling
     - None beyond generator runtimes and test libraries (I-5, and I-9a if Public)
   * - Risk of version conflicts between tooling and target software (G-2)
     - High
     - Medium
     - Medium
     - Low
   * - Where tool version updates and deviations are resolved (G-2)
     - Every module
     - Every module (test harness, documentation)
     - Every module (documentation)
     - reference_integration
   * - Surface for breaking changes (Public interfaces used as such by consumers) (G-3)
     - Largest: I-8, I-9b, I-10, I-11 additionally Public
     - Large: I-8, I-9b additionally Public
     - Medium: I-8 additionally Public, I-9a where chosen
     - Smallest, I-9a only where chosen
   * - Cross-module documentation links in a module's own documentation build (G-4)
     - Yes
     - Yes
     - Yes
     - No, only from module to platform needs (I-7)
   * - Tests of other modules can be run in module → module integration, which requires all their dependencies
       to be non-dev (G-5)
     - Yes, including other quality artefacts
     - Yes, Feature Integration Tests only
     - | No, test harness is a dev dependency
     - | No, test harness is a dev dependency
   * - Effort of multiple modules to handle the same issue or forced tool update (G-5)
     - High
     - High
     - Medium (documentation tooling updates)
     - Low

Decision
--------

**Option 3** is selected. Interfaces needed to build, configure and integrate target software, including
module documentation (I-8), are Public. The Feature Integration Test harness (I-9b) and module quality artefacts
(I-10, I-11) are Integration-accessible. Feature Integration Test applications (I-9a) are Public or
Integration-accessible, decided per application by the module owner. Development tools (I-12) are Private.

Derived dev_dependency rule
^^^^^^^^^^^^^^^^^^^^^^^^^^^

For each ``bazel_dep`` and ``use_extension`` in a ``MODULE.bazel`` file:

1. If a **Public** target (:ref:`dr_009_int_interface_categories`) needs the dependency through ``deps``, ``data`` or ``load()``,
   the dependency is **non-dev**.
2. Otherwise, it is ``dev_dependency = True``. This covers all dependencies of **Integration-accessible**
   and **Private** targets.
3. Toolchain modules (for example C++ and Rust toolchains) are always ``dev_dependency = True``.
4. Non-dev dependencies are limited to target dependencies, ``rules_cc``, ``rules_rust``, ``platforms``,
   ``bazel_skylib``, generator runtimes (I-3), test libraries for I-5 and Public I-9a, and the documentation
   tooling and documentation modules (I-7) required by the Public documentation targets (I-8).
   Any other non-dev dependency must be justified in the module documentation.
5. If a companion module is used, rules 1 to 4 apply to each module separately.

As a result, test harness, coverage, analysis, SBOM, development tool and toolchain modules are dev
dependencies, for example ``score_itf``, ``score_coverage`` and ``aspect_rules_lint``. The documentation
tooling and the documentation modules it references (for example ``score_docs_as_code``,
``score_platform``) are non-dev dependencies because I-8 is Public.

Justification for the Decision
------------------------------

* **Test tooling is the main leak path.** The test harness, test, coverage, analysis and
  SBOM tooling (I-9b, I-10, I-11) are likely to include module-specific add-ons beyond the standard S-CORE
  tools. Making these Integration-accessible keeps them out of every consumer graph.
* **Module documentation is part of the process and a desired Public interface.** Requirements, architecture
  and Assumptions of Use (I-8) are work products of the S-CORE process, and their documentation tooling
  also embeds the process checks. Keeping them Public lets modules link to each other's documentation
  and eases the bidirectional traceability generated in reference_integration. This requires the
  documentation tooling as a non-dev dependency in the consumer graph, which is accepted for this
  interface.
* **Early issue detection is balanced.** Because the documentation tooling is a non-dev dependency, its
  version propagates to downstream modules. Issues of a tooling update, such as a metamodel rollout, and
  broken links to needs of other modules are detected early in the documentation build of each downstream
  module. The same tooling update is forced onto every downstream module through dependency updates and
  each of them has to adapt its own documentation.
  Test tooling issues are found once in reference_integration instead of in parallel by every consumer.
  This shifts part of the integration burden to reference_integration, which is accepted in favour of G-1 to G-3.

Consequences
------------

* Modules review their targets against the interface categories, set the default visibility to private
  and set ``dev_dependency`` according to the derived rule.
* Every Public interface will be used by consumers as such. Module owners treat changes to Public
  targets as potentially breaking and keep the list of Public targets stable, for example with a visibility
  guard (see the golden list of ``score_communication``).
* Quality artefacts, in particular tests, cannot be invoked by a downstream consumer through regular
  module → module consumption (``bazel_dep``). Their targets are not Public, and their dev dependencies
  do not resolve in the consumer's context. This also applies to integrators of a subset of modules.
  The only way to run them is the module-context tooling of
  :need:`dec_rec__int__scope_reference_integration` (DR-008-int), which builds the module in its own
  context with its dev dependencies. Consumers that need to gate on module tests must use this tooling.
  reference_integration is the intended pattern to qualify a set of modules: it creates the release
  artefacts of all Integration-accessible interfaces (I-9b, I-10, I-11, and I-9a where kept
  Integration-accessible), partly through this tooling. Development tools (I-12) are not rerun. Issues in
  these interfaces are found first in reference_integration.
* reference_integration defines the tool versions used for release validation and propagates applicable
  version constraints into module-context builds. The tooling can skip the propagation for individual
  tools, so modules keep their own version where it deviates, for example during the rollout of a
  breaking tool version. No ``multiple_version_override`` is needed for these dev dependencies.
  Module-local development versions may differ. The documentation tooling is a non-dev dependency,
  so reference_integration pins it and version deviations must be resolved in every root module.
* Module owners decide for each Feature Integration Test application (I-9a) whether it is Public or
  Integration-accessible. Public test applications follow the derived dev_dependency rule and are kept
  stable like any other Public target.
* Module documentation targets (I-8) stay Public. Module documentation can link to the needs of other
  target software modules, and the main documentation build in reference_integration continues to
  consume module ``docs_bundle`` targets as Bazel dependencies. Module owners treat changes to these
  targets as potentially breaking.
* The documentation tooling (``score_docs_as_code``) also embeds the metamodel checks of the process.
  A metamodel rollout is propagated through the module-to-module dependency to all downstream modules.
  Modules that are not yet adapted can fail their documentation build, which may need a temporary
  mitigation with a version override in the affected root module until the module is adapted.
* Linkable need IDs are a Public interface, like any other Public target. They are not deleted or renamed,
  but phased out: the old ID stays available for a transition period after its replacement is introduced.
  This applies to the need IDs of the platform (I-7) and of the modules (I-8).

Appendix
--------

Companion modules
^^^^^^^^^^^^^^^^^

This decision record does not decide whether modules use companion modules. The visibility level is the
decision. A companion module is an optional implementation hint for Public interfaces that need
non-target dependencies.

.. code-block:: text

   score_foo/
   ├── MODULE.bazel              # module(name = "score_foo")
   ├── BUILD
   └── companion/
       ├── MODULE.bazel          # module(name = "score_foo_companion")
       └── BUILD

A companion module is a second Bazel module in a subdirectory of the same repository. It depends on the
main module with a regular ``bazel_dep``. Consumers can declare it as a dev dependency, so its non-dev
dependencies stay out of the main module's dependency graph.

Each module can only access the other module's Public elements. Useful applications are therefore
limited, primarily to black-box use cases such as usage examples.

* **Candidates:** I-5 and I-6 are good fits (see the interface categories table).
* **Feasibility:** Bazel registries support several modules from one repository and release. The
  ``source.json`` of a module version can set ``strip_prefix`` to a subdirectory, as used by the Bazel
  Central Registry for ``rules_python`` and ``rules_python_gazelle_plugin``. The S-CORE Bazel registry
  tooling currently expects ``MODULE.bazel`` at the repository root and would need an extension.
* **Releases:** Companion modules are not released today. Releasing them would require a registry entry
  per companion module and a release process that keeps the versions of both modules identical.
  Bazel does not enforce this: Minimal Version Selection only guarantees that the main module is at
  least the version required by the companion module.
