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

.. document:: Release Management Plan
   :id: doc__platform_release_management_plan
   :status: draft
   :version: 2
   :safety: ASIL_B
   :security: NO
   :tags: platform_management
   :realizes: wp__platform_sw_release_plan[version==1]

Release Management Plan
-----------------------

This document implements parts of the :need:`wp__platform_mgmt`.

Purpose
+++++++

The release management plan describes how releases of the SW platform and modules are performed in the S-CORE project.

Objectives and scope
++++++++++++++++++++

Goal of this plan is to describe

* what is the scope of a release
* which types of releases exist
* how these are planned and executed
* how they are identified

Approach
++++++++

Release Scope
^^^^^^^^^^^^^

One release contains all the files of one repository. So there is a platform release and separate releases for the modules.
It contains also all the verification reports (including their input e.g. test run logs) and documentation collaterals
(e.g. the html's for the S-CORE homepage) as created during the CI build based on the release tagged repository files.
It does not contain the binary produced in the CI build, as this is not a qualified work product of S-CORE and
the user will need to re-build in the context of their system. Furthermore the binary build with Bazel
is reproducible, so this can be re-created from source any time.

Release Types and Maturity
^^^^^^^^^^^^^^^^^^^^^^^^^^

A release has two independent properties:

* **Version type:** a pre-release (``MAJOR.MINOR.PATCH-<pre-release-tag>``) or an official release, see
  "Identification" below. Pre-releases are done during development to sync between the module repositories.
* **Maturity** of a module, as defined in :need:`dec_rec__strat__module_maturity_levels`:

  * **Experimental:** the process artifacts are missing or incomplete, so no statement about the quality of the
    module is possible.
  * **Preview:** all process artifacts are present, and they document the major deviations that still exist,
    e.g. requirements not yet implemented or not yet tested.
  * **Release:** all process artifacts are present, all requirements are implemented and verified, only minor
    deviations remain.

Each module declares its maturity in the ``maturity`` option of its ``mod`` need. The module release note
(:need:`gd_temp__rel_mod_rel_note`) states it, and the platform release note (:need:`gd_temp__rel_plat_rel_note`)
lists it for every module.

Every official release, of every maturity, is verified and approved as described in
"Release Verification and Approval" below. The maturity tells how complete the evidence is, not whether the
process was followed.

Independent of its maturity, a module can contain experimental features behind feature flags with the
``experimental_`` prefix, see :ref:`feature_flags`.

Maturity of a Platform Release
""""""""""""""""""""""""""""""

A platform release has no maturity of its own. It integrates modules of different maturity and lists the
maturity of each module.

The verification evidence of the platform release is the consistent set of verifications, see
"Consistent Set of Verifications" in :need:`doc__verification_plan`.

Relation to the Eclipse Release Process
"""""""""""""""""""""""""""""""""""""""

The maturity is an S-CORE classification. It does not change what the
`Eclipse Project Handbook - Releases <https://www.eclipse.org/projects/handbook/#release-releases>`_
requires:

* The Eclipse IP Due Diligence Process is an ongoing obligation of the project team, not a review
  per release or per module. All content of an official release, of every maturity, must be vetted
  by it, including module versions published in the S-CORE Bazel registry.
* Major and minor releases are allowed for one year after a successful Eclipse release or progress review.
  This review covers the project, not a single release or maturity. Service releases (PATCH) based on such a
  release need no review.
* Pre-releases correspond to Eclipse milestone builds: they need no review and may contain content whose IP
  review is not yet finished, but its licenses must be known and compatible, and they must be clearly labelled as
  pre-release.
* While S-CORE is in the incubation phase, it follows the
  `incubation branding <https://www.eclipse.org/projects/handbook/#incubation-branding>`_.


Release Planning and Execution
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Generally release planning and execution is described in :need:`wf__rel_mod_rel_note` process.
It is part of project planning and therefore also documented with the same means. Generally a release
is planned as an issue linked to a milestone in the `GitHub Milestone Planning <https://github.com/orgs/eclipse-score/projects/13>`_.
And this issue is closed by merging a pull request which creates/updates a release note.

Before every release there will be a phase in which, for the features to be released, no functional
updates will be allowed but only bug fixes, addition of tests and quality improvements.
This period will be planned by the :need:`PL <rl__project_lead>` in the milestone planning. There is no general
time-span defined for this, but for the first releases a period of four weeks is recommended as good practice.
With increasing maturity of the modules it is expected that this period can be reduced.

As defined in the process, the releases on module and platform level need to be coordinated.
Modules follow semantic versioning, see "Identification" below. Platform releases (1.0, 1.1, ...) follow a release
train, not semantic versioning: there is no compatibility guarantee between platform versions, and every platform
release may contain breaking API changes. The reference integration may carry temporary patches against module
releases; each of them is proposed to the module first (upstream first). This was decided by the Technical Lead
Circle on 2026-11-23 (`minutes <https://github.com/orgs/eclipse-score/discussions/516>`_).

For the release execution follow the steps described in :ref:`module_release_manual`.
The platform release is prepared on a release branch of the
`reference integration <https://github.com/eclipse-score/reference_integration>`_,
see "Branches and Baselines" in :need:`doc__config_mgt_plan` for the approval of the release candidate.

.. _pmp_rm_pre_release_check:

Weekly Pre-Release Check
""""""""""""""""""""""""

Every week the reference integration runs a pre-release check: on a pre-release branch all modules are bumped to
their latest release, so that problems between module releases are found early and not only during the release
preparation. Modules already pinned to a newer, not yet released commit keep that commit, so the check may also
include unreleased code. The results are discussed in the Integration & Release meeting
(see :ref:`pmp_pm_meetings`).

Release Verification and Approval
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Before a module or platform release is finalized, it is verified and approved by the
:need:`rl__quality_manager` and the :need:`rl__project_lead` (:need:`wf__vy_ap_modrelease`,
:need:`wf__vy_ap_pltrelease`). This confirms that the process conformance check
(:need:`wp__qms_report`) has been performed where the Quantitative Quality Goals of the
:need:`doc__platform_quality_plan` require it, and that the :need:`wp__qms_plan` is up to date.

This also confirms that the required Work Product Reviews (:need:`wf__exe_wp_review`) have been
performed and passed, as documented in :need:`wp__verification_platform_ver_report` or
:need:`wp__verification_module_ver_report`, and that work products are not left in draft or
template state (see "Work Product Quality Goals" in :need:`doc__platform_quality_plan`).

Identification
^^^^^^^^^^^^^^

1. Semantic Versioning Format

   Use the format MAJOR.MINOR.PATCH for version numbers. Platform releases use the same format, but without the
   compatibility meaning of the components below, see "Release Planning and Execution".


2. Version Components

   * MAJOR: Incremented for incompatible API changes.
   * MINOR: Incremented for backward-compatible functionality additions.
   * PATCH: Incremented for backward-compatible bug fixes.

3. Rules for Incrementing Versions

   * Major Version (MAJOR)

      Increment the MAJOR version when making changes that break backward compatibility.

      Examples:

      * Removing or renaming public APIs.
      * Significant changes to the architecture that require modifications from dependent modules.

   * Minor Version (MINOR)

      Increment the MINOR version when adding new features or functionality in a backward-compatible manner.

      Examples:

      * Adding new APIs or modules.
      * Enhancements to existing features that do not affect existing functionality.

   * Patch Version (PATCH)

      Increment the PATCH version when making backward-compatible bug fixes.

      Examples:

      * Fixing bugs or issues in the existing code.
      * Minor improvements that do not add new features or change existing ones.

4. Pre-Release Versions

   * Use pre-release versions for features or fixes that are not yet ready for production.
   * Format: MAJOR.MINOR.PATCH-<pre-release-tag>, e.g., 1.0.0-alpha, 1.0.0-beta.

5. Tagging Releases

   * Tag each release in the repository with the version number.
   * Format: vMAJOR.MINOR.PATCH, e.g., v1.3.0.
