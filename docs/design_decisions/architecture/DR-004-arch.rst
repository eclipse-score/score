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

DR-004-Arch: Integrate the ETAS KVS implementation
============================================================

.. warning::

   Working draft, 2026-11-20; not accepted or ready for Final Comment Period (FCP). TODO DR004-18: recheck provisional DR numbering before merge; no conflict was found on 2026-11-20.

.. dec_rec:: Integrate the ETAS KVS implementation through staged replacement
   :id: dec_rec__arch__etas_kvs_integration
   :status: proposed
   :context: ETAS offers an existing proprietary KVS implementation requiring an agreed integration, compatibility and verification strategy.
   :decision: Propose bottom-up integration alongside the existing KVS, followed by a gated switch to the ETAS C++ implementation.
   :tracking: https://github.com/eclipse-score/score/issues/3513
   :version: 1
   :affects: feat__persistency
   :consequences: Existing C++ implementation will be gradually replaced by the ETAS KVS implementation through a staged integration process; the switch is targeted for v1.1.0, conditional on the readiness gates. Existing Rust implementation will be retained in parallel.

* Author: `@tizava <https://github.com/tizava>`_.
* Shepherd: `@umaucher <https://github.com/umaucher>`_.
* Classification: Enhancement / major Feature Modification proposed. See chapter "Type of Change Request" in :doc:`DR-004-arch/impact-analysis` for more details.
* Umbrella epic: `eclipse-score/persistency#735 <https://github.com/eclipse-score/persistency/issues/735>`_; focused delivery topics use sub-issues.

Context / Problem
-----------------

Persistency currently provides C++ and Rust implementations. ETAS proposes integrating its existing KVS implementation to improve internal data handling and configuration. The `ETAS component presentation`_ provides supporting details on the improvements, benefits and replacement rationale.

Decision proposed
-----------------

1. Retain the existing C++ implementation as the only shipped C++ implementation for S-CORE v1.0.0; ETAS code is not part of the v1.0.0 release.
2. After v1.0.0, FEP acceptance and applicable contribution clearance, integrate reviewable ETAS component batches bottom-up under ``score/kvs/<component>``.
3. Keep the C++ implementations side-by-side temporarily, using distinct build targets and explicit selection; the ETAS implementation is inactive by default and existing defaults are not silently changed.
4. Retain the existing Rust implementation in parallel. A Rust binding to the ETAS C++ backend may be provided as an additional, optional implementation; replacing the existing Rust implementation is out of scope of this DR and requires a separate decision and impact analysis.
5. Target the C++ default switch and retirement of the legacy C++ implementation for v1.1.0, conditional on the readiness gates (see "Readiness gates"). If the gates are not met, the legacy C++ implementation is retained and the switch is deferred. Each component batch already needs its own tests and review documentation.

The FEP establishes the integration approach and architectural boundaries, not a complete implementation design. Component models, dependencies, configuration flows, interfaces and build-selection details are refined incrementally and reviewed with the corresponding component integration PRs. Each batch includes the documentation and tests needed to assess it; merging a batch does not replace the existing implementation or change its default selection.

Rust-binding planning, FFI build dependencies, Rust consumer impact and design/verification follow-up are tracked in `eclipse-score/persistency#772 <https://github.com/eclipse-score/persistency/issues/772>`_. The existing Rust implementation, its tests and consumers remain unchanged by this DR.

Backwards Compatibility
-----------------------

API compatibility is the goal; expected non-API changes and transition requirements are described in :doc:`DR-004-arch/impact-analysis` under "API & Storage Format Deltas" and "Potential Impact on the platform".

Alternatives Considered
-----------------------

* Port selected improvements: less replacement risk, but may duplicate ETAS work; the delivered delta must justify replacement.
* Single large replacement: shorter coexistence, but a larger review and rollback surface.
* Retain independent C++/Rust backends permanently: avoids new FFI obligations, but retains duplicated maintenance and parity work. Applied to the Rust implementation for the scope of this DR; consolidation may be revisited in a separate decision.

Rationale
---------

Staging separates contribution review from default selection. Consolidation may reduce duplicated maintenance, but ETAS must demonstrate that benefits outweigh migration and FFI costs. Proprietary production use alone does not establish S-CORE compliance or ASIL-B suitability.

Consequences
------------

Complete :doc:`DR-004-arch/impact-analysis` and update its identified work products; neither draft replaces the required requirements, architecture or assurance evidence. Coordination, delivery sub-issues and lifecycle status belong in `eclipse-score/score#3513 <https://github.com/eclipse-score/score/issues/3513>`_.

Readiness gates
---------------

Before FCP, establish the integration scope, architectural boundaries, compatibility approach and impact assessment sufficiently for stakeholders to judge the proposal. Detailed component and Rust-binding design may mature through the reviewed implementation work described above; decisions needed to assess the proposal cannot be deferred as implementation details. Publication, review and Feature Team planning are tracked in GitHub.

TODO DR004-19: before the C++ default switch and removal of the legacy C++ implementation (targeted for v1.1.0), merge required components, documentation and FIT; demonstrate accepted contracts or approved migrations; obtain assurance/integration/release dispositions; verify data-safe rollback or explicitly agree downgrade restrictions. Material deviations from the accepted design require a follow-up FEP.

References
----------

* `Current FEP guide`_
* `DR-002-Proc`_
* `Change Management Plan`_
* `ETAS component presentation`_ (2026-11-02)

.. _Current FEP guide: https://eclipse-score.github.io/score/main/contribute/contribution_request/feature_request.html
.. _DR-002-Proc: https://eclipse-score.github.io/score/main/design_decisions/process/DR-002-proc.html
.. _Change Management Plan: https://eclipse-score.github.io/score/main/platform_management_plan/change_management.html
.. _ETAS component presentation: https://github.com/user-attachments/files/35339296/PersistencyImprovements_2026_11_02.pdf

.. toctree::
   :hidden:

   DR-004-arch/impact-analysis
