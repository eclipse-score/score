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

ETAS KVS change impact analysis
===============================

.. gd_temp:: ETAS KVS change impact analysis
   :id: gd_temp__etas_kvs_change_impact_analysis
   :status: valid
   :version: 3
   :complies: std_req__aspice_40__SUP-10-BP2[version==1],
              std_req__aspice_40__iic-18-57[version==1],
              std_req__iso26262__support_8431[version==1],
              std_req__iso26262__support_8432[version==1],
              std_req__isopas8926__44612[version==1],
              std_req__isopas8926__4462[version==1],
              std_req__iso26262__management_644[version==1],
              std_req__isopas8926__4431[version==1],
              std_req__iso26262__management_6452[version==1]


Type of Change Request
----------------------

Change type: Feature Modification

The change improves performance, efficiency, and user experience of the key-value storage. The modifications are API compatible.

Dependencies on other Change Requests
-------------------------------------

None

Estimates for Realization
-------------------------

Baselines & Repositories
^^^^^^^^^^^^^^^^^^^^^^^^

The target repository is the existing ``eclipse-score/persistency`` repository.

Baselines:

- For the initial integration (side-by-side delivery), the baseline is v1.0.0.
- For the full cutover, the baseline is v1.1.0.

Affected elements and work products
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Source code (``eclipse-score/persistency/score/kvs/``) and Bazel build files will be replaced.
- Feature requirements: Not affected, as the ETAS C++ KVS is implemented against the existing feature requirements.
- Component requirements: A new set of component requirements is part of the published solution.
- Architecture and detailed design: Part of the published solution.
- Component tests, feature integration tests: Tests using GoogleTest/FIT are included as part of the pitch and will be executed to validate the integration.

API & Storage Format Deltas
^^^^^^^^^^^^^^^^^^^^^^^^^^^

The C++ public headers from the ETAS C++ KVS implementation are 100% compatible with the current implementation. Although the ETAS implementation uses native types from the standard type library, the serialization for ``KvsValue`` is implemented. This is a precondition for seamless migration.

The on-disk format of the persisted data differs from the current implementation. The JSON serialization used by the existing S-CORE implementation is human-readable, while the ETAS implementation uses a binary serialization format that is more efficient but not human-readable. If the persisted data is read bypassing the Persistency layer, it will not be interpretable without the ETAS serialization logic.
This shall be considered, e.g., when an application reads the data directly from the on-disk storage.

Dependencies
^^^^^^^^^^^^

The following upstream and internal dependencies are introduced with the feature modification:

- rules_cc
- score_baselibs
- lz4
- MurMur3 HASH
- nlohmann_json
- `json_schema_validator <https://github.com/pboettch/json-schema-validator/archive/refs/tags/2.4.1.tar.gz>`_

Verification and realization
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Each component integration PR includes unit tests using GoogleTest and component integration tests (CIT) using ITF. Reuse or adapt the existing feature integration tests (FIT) and, where feasible, run CIT/FIT against both implementations for comparison and regression testing; the `KVS tool <https://github.com/eclipse-score/persistency/issues/441>`_ may support this. Rust-binding verification is planned in `eclipse-score/persistency#772 <https://github.com/eclipse-score/persistency/issues/772>`_.

Component integration issues define test targets and acceptance criteria; their PRs provide verification evidence.

The DR records the rough release schedule. The Persistency Feature Team owns detailed implementation and verification planning under `eclipse-score/persistency#735 <https://github.com/eclipse-score/persistency/issues/735>`_; component integration issues capture effort, resources, risks, responsible GitHub usernames, cross-organization responsibilities, ongoing maintenance, milestones, and dependencies.

Potential Impact on the platform
--------------------------------

The goal is to preserve the C++/Rust APIs; any later breaking change follows the applicable S-CORE process. Stored data and snapshots, configuration, and runtime behavior will change, with documentation and tests reviewed during integration.
The transition may use conversion where feasible and needed, or recreation/reset where acceptable to affected consumers, explicitly accounting for data loss.

The integration is non-breaking in S-CORE v1.0.0, achieved by side-by-side coexistence under ``eclipse-score/persistency/score/kvs/``, while v1.0.0 continues to use the existing C++ KVS.
Replacement is targeted for v1.1.0, when the legacy C++ implementation will be removed.

Affected Consumers
^^^^^^^^^^^^^^^^^^

Known consumers: `config_management <https://github.com/eclipse-score/config_management>`_ and `reference_integration <https://github.com/eclipse-score/reference_integration>`_; the impact is to be assessed during module and integration builds.
Neither of these consumers reads the persisted data directly from the disk storage. Therefore, no immediate changes are required for these components to accommodate the new ETAS C++ KVS implementation.

Toolchain Impact
^^^^^^^^^^^^^^^^

No impact, as the ETAS C++ KVS does not introduce new OS, compiler, or build-flag requirements across supported S-CORE targets (Linux and QNX x86_64/aarch64).

Potential Impact on Security
----------------------------

- Security-related features are not yet implemented, neither in S-CORE nor in the ETAS C++ KVS.
- No additional external attack surfaces, network interfaces, IPC channels, or cryptographic mechanisms are introduced by the initial ETAS KVS integration. It operates strictly as a local storage library with trust boundaries equivalent to the existing KVS.
- Data integrity and access control: All files and folders created by the ETAS C++ KVS inherit the permissions of the hosting process. Currently, there is no additional mechanism for tamper detection; only non-cryptographic checks are performed.

Potential Impact on Safety
--------------------------

The Persistency module declares ASIL_B; incoming implementation suitability is unproven.

- The target ASIL level of the Persistency KVS component is ASIL_B; the current level is QM.
- Fault detection and data integrity mechanisms: The ETAS C++ KVS protects against data corruption, incomplete writes, and invalid reads (using checksums/CRC, atomic file updates, snapshot fallback, and error reporting via ``score::result``). Compared to the current KVS safety concept, it provides enhanced protection mechanisms.
- Safety work products and qualification evidence: Not available.

License impact
--------------

ETAS will contribute the implementation under Apache-2.0. Integration PRs undergo the standard S-CORE contribution and license checks.
ETAS committers confirm the contribution authorization and whether third-party content requires additional review.
