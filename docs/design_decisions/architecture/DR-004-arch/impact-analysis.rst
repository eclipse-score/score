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

Impact analyses are based on the :need:`gd_temp__change_impact_analysis`.

Type of Change Request
----------------------

Change type: Feature Modification

The change improves performance, efficiency, and user experience of the key-value storage. The modifications are API compatible.

Improvements of user experience and performance as direct comparision with exisintg implementation are documented `here <https://github.com/user-attachments/files/35339296/PersistencyImprovements_2026_11_02.pdf>`__.

Dependencies on other Change Requests
-------------------------------------

None

Estimates for Realization
-------------------------

Baselines & Repositories
^^^^^^^^^^^^^^^^^^^^^^^^

The target repository is the existing ``eclipse-score/persistency`` repository.

Baselines:

- For the initial integration (side-by-side delivery after FEP acceptance, not part of the v1.0.0 release), the baseline is v1.0.0.
- For the full cutover (conditional on the readiness gates in the DR, decision 5 and section "Readiness gates"), the baseline is v1.1.0.

Affected elements and work products
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- C++ source code and Bazel build files: the ETAS C++ KVS is added side-by-side under ``eclipse-score/persistency/score/kvs/``; the existing C++ implementation is replaced only at cutover (v1.1.0, conditional, see below).
- Rust implementation: the existing Rust implementation, its tests and its consumers are retained unchanged in parallel to the ETAS C++ KVS; no Rust sources or tests are removed by this change.
- Rust binding to the ETAS C++ KVS (FFI bindings, e.g., cxx/bindgen, and the related Bazel rules): added as an additional, optional implementation next to the existing Rust one. Scope, FFI build dependencies, Rust consumer impact, and verification are assessed in `eclipse-score/persistency#772 <https://github.com/eclipse-score/persistency/issues/772>`_. Replacing the Rust implementation by the binding is not part of this change and requires a separate decision and impact analysis.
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

The following dependencies are used by the ETAS C++ KVS. Only ``lz4`` is a new third-party dependency.

.. list-table::
   :header-rows: 1
   :widths: 20 15 20 45

   * - Dependency
     - Usage
     - License
     - Provided to the build
   * - ``rules_cc``
     - Build rules
     - Apache-2.0
     - Bazel Central Registry (BCR); already used by the existing implementation.
   * - ``score_baselibs``
     - Runtime
     - Apache-2.0
     - S-CORE Bazel registry; already used by the existing implementation. The ETAS C++ KVS is aligned to the version used by ``eclipse-score/persistency`` during integration; local patches are upstreamed or removed.
   * - ``lz4`` (library only)
     - Runtime (compression)
     - BSD-2-Clause
     - BCR module ``lz4`` 1.10.0.bcr.2; not available in the S-CORE Bazel registry, resolved via the BCR fallback already configured in ``eclipse-score/persistency``.
   * - MurmurHash3
     - Runtime (hashing)
     - Public domain
     - Included as source in the ETAS C++ KVS (``src/cpp/util/details/murmur3.hpp``); no external dependency.

Verification and realization
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Each component integration PR includes unit tests using GoogleTest and component integration tests (CIT) using ITF. Reuse or adapt the existing feature integration tests (FIT) and, where feasible, run CIT/FIT against both implementations for comparison and regression testing; the `KVS tool <https://github.com/eclipse-score/persistency/issues/441>`_ may support this. Rust-binding verification is planned in `eclipse-score/persistency#772 <https://github.com/eclipse-score/persistency/issues/772>`_.

Component integration issues define test targets and acceptance criteria; their PRs provide verification evidence.

The DR records the rough release schedule. The Persistency Feature Team owns detailed implementation and verification planning under `eclipse-score/persistency#735 <https://github.com/eclipse-score/persistency/issues/735>`_; component integration issues capture effort, resources, risks, responsible GitHub usernames, cross-organization responsibilities, ongoing maintenance, milestones, and dependencies.

Potential Impact on the platform
--------------------------------

The goal is to preserve the C++/Rust APIs; any later breaking change follows the applicable S-CORE process. Stored data and snapshots, configuration, and runtime behavior will change, with documentation and tests reviewed during integration.
The transition may use conversion where feasible and needed, or recreation/reset where acceptable to affected consumers, explicitly accounting for data loss.

The ETAS C++ KVS is not part of the S-CORE v1.0.0 release; v1.0.0 ships and uses only the existing C++ KVS and is therefore unaffected.
After FEP acceptance, the ETAS implementation is integrated side-by-side with the existing one under ``eclipse-score/persistency/score/kvs/``, inactive by default, so the integration is non-breaking.
Switching to the ETAS implementation and retiring the legacy C++ implementation is targeted for v1.1.0, conditional on the readiness gates in the DR (decision 5 and section "Readiness gates") being met. If the gates are not met, the legacy C++ implementation is retained and the switch is deferred.

Affected Consumers
^^^^^^^^^^^^^^^^^^

Known consumers: `config_management <https://github.com/eclipse-score/config_management>`_ and `reference_integration <https://github.com/eclipse-score/reference_integration>`_; the impact is to be assessed during module and integration builds.
Neither of these consumers reads the persisted data directly from the disk storage. Therefore, no immediate changes are required for these components to accommodate the new ETAS C++ KVS implementation.

Toolchain Impact
^^^^^^^^^^^^^^^^

No impact for the C++ side, as the ETAS C++ KVS does not introduce new OS, compiler, or build-flag requirements across supported S-CORE targets (Linux and QNX x86_64/aarch64).

Build impact: ``lz4`` is resolved from the BCR, which is already configured as fallback registry in ``eclipse-score/persistency``; no change to the S-CORE Bazel registry is needed.

The optional Rust binding to the ETAS C++ KVS may add FFI tooling and a C++/Rust interop build dependency to the Rust toolchain. This is assessed in `eclipse-score/persistency#772 <https://github.com/eclipse-score/persistency/issues/772>`_; as the existing Rust implementation is retained in parallel, Rust consumers are not affected until they opt in to the binding.

Potential Impact on Security
----------------------------

The ETAS C++ KVS operates as a local storage library within the hosting process. It introduces no network interfaces, IPC channels or cryptographic mechanisms, and its trust boundaries are equivalent to the existing KVS: the API is called by the hosting application, and the persisted files and the configuration file are read from local storage. Confidential storage (encryption) is implemented neither in the existing S-CORE KVS nor in the ETAS C++ KVS.

How could a malicious user take advantage of the change?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The change introduces two new inputs compared to the existing KVS:

- New parsers for data from storage: The persisted files (binary format), the binary configuration file and LZ4-compressed values are read from the file system and parsed by new code. An attacker with write access to the storage could provide manipulated files to trigger out-of-bounds reads, excessive memory or CPU consumption, or a misinterpretation of data. This replaces the JSON parsing of the existing KVS; the storage remains an input of the same trust level.
- New third-party dependency (supply chain): ``lz4`` is added as a runtime dependency. The MurmurHash3 implementation is public-domain code included in the ETAS sources and is not an external dependency. ``rules_cc`` and ``score_baselibs`` are already used by the existing implementation.

Mitigations already provided:

- The binary configuration file is validated with the FlatBuffers verifier before use; invalid or oversized configuration files are rejected.
- File headers and checksums (CRC32, MurmurHash3) of persisted data are verified on read; data with an invalid header, checksum or size is rejected with an error via ``score::result``.
- LZ4 decompression uses the LZ4 frame API with a fixed-size output buffer, which bounds the memory consumption per decompression step.
- ``lz4`` is consumed as a pinned version from the Bazel Central Registry (``lz4`` 1.10.0) and is included in the SBOM (``score_sbom``); it is subject to the S-CORE dependency and license review of the integration PRs.

The checksums detect accidental corruption but are not cryptographic; they do not protect against intentional manipulation by an attacker with write access to the storage (see below).

Which security requirements are affected or have to be changed?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

No change to the wording of a security-relevant feature requirement is proposed. The realization of the following security-relevant requirements changes and their verification has to be re-established for the ETAS C++ KVS:

- ``feat_req__persistency__cfg`` and ``feat_req__persistency__cfg_priority``: configuration via a new binary configuration file with a new parser.
- ``feat_req__persistency__reset_resistant``: new write and recovery mechanism (file header as transaction-complete indicator).
- ``feat_req__persistency__access_control``: unchanged realization; files and folders inherit the permissions of the hosting process and rely on OS access control, as in the existing implementation.
- ``feat_req__persistency__confidential_storage`` (QM): not implemented, as in the existing implementation.

Could the change enable new threat scenarios or attack paths?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

No new attack path is introduced: manipulating the persisted data or configuration still requires write access to the storage, as for the existing KVS. The threat scenario "malformed file from storage" is shifted from the JSON parser to the new binary, configuration and LZ4 parsers, and the supply-chain scenario is extended by ``lz4``. Both are mitigated as described above and are verified by robustness tests with corrupted, truncated and oversized input. Fuzz testing of the parsers is evaluated as part of the component integration.

Could the change impact functional safety?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Yes, a manipulated file that is not detected would affect data integrity (``feat_req__persistency__integrity_check``). The non-cryptographic checks detect accidental corruption only. Protection against intentional manipulation relies on OS access control, as for the existing KVS. See "Potential Impact on Safety".

Are the cybersecurity claims and assumptions still valid after the change?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Yes, with the extensions above. The existing assumptions remain valid: the KVS runs within the hosting process, the storage is protected by OS access control, and no confidentiality is provided. The claim that only data from the trusted local storage is parsed is unchanged; the parsers that process it are new and are covered by the mitigations and verification above. The security analyses (trust boundary, vulnerability analysis) are not yet available and are improved iteratively with the component integration, as allowed by :need:`gd_temp__change_impact_analysis`.

Which additional security measures must be implemented to mitigate the risk?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Robustness tests (corrupted, truncated, oversized input) for all new parsers as part of each component batch.
- Evaluation of fuzz testing for the binary format, configuration and LZ4 parsers.
- Inclusion of ``lz4`` in the SBOM and in the S-CORE dependency and vulnerability monitoring.

Cryptographic tamper protection and confidential storage are out of scope of this change, as for the existing KVS.

Potential Impact on Safety
--------------------------

Classification: The Persistency feature (:need:`feat__persistency`) is classified ASIL_B; 30 of its 36 feature requirements (``feat_req__persistency__*``) are ASIL_B, the remaining 6 are QM. The ETAS C++ KVS does not change this classification and targets ASIL_B as well.

Current status: Neither the existing KVS implementation nor the ETAS C++ KVS provides full ASIL_B qualification evidence yet. The change therefore does not lower the current safety status, but the ASIL_B suitability of the ETAS C++ KVS has to be demonstrated by the safety work products listed at the end of this chapter. The platform DFA (``docs/safety/platform_dfa.rst`` in ``eclipse-score/score``) analyses ``feat__persistency`` and has to be re-checked for the changed implementation.

Which safety requirements are affected or have to be changed?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The ETAS C++ KVS is implemented against the existing feature requirements; no change to the wording of an ASIL_B feature requirement is proposed. Because the implementation fulfilling them is replaced, the verification evidence of all ASIL_B ``feat_req__persistency__*`` has to be re-established for the ETAS C++ KVS. New component requirements are added with the integration (see "Affected elements and work products").

The following ASIL_B feature requirements are directly affected by a changed realization and need particular attention:

- Changed fault detection and data integrity mechanisms: ``integrity_check``, ``reset_resistant``, ``recovery_from_reset``, ``atomic_store``, ``snapshot_create``, ``snapshot_restore``, ``snapshot_remove``. The ETAS C++ KVS uses checksums (CRC32, MurmurHash3), the file header as transaction-complete indicator, and snapshot fallback, with error reporting via ``score::result``.
- Changed on-disk format (binary instead of JSON): ``versioning``, ``update_mechanism``, ``tooling``, ``default_value_file``. Migration from the JSON format and tool support (`KVS tool <https://github.com/eclipse-score/persistency/issues/441>`_) have to be demonstrated.
- Changed configuration (binary configuration file selectable via ``open()``): ``cfg``, ``cfg_priority``.
- Changed backend architecture (direct storage access instead of the S-CORE backend interface): ``storage_backends``. Compliance with the compile-time backend selection has to be confirmed; if it cannot be met, a requirement change is proposed via the S-CORE change process.
- Changed memory, concurrency and timing behavior: ``dynamic_memory_alloc``, ``concurrency``, ``cached_access``, ``bounded_execution``, ``write_amplification``, ``async_api``, ``async_completion``.

Not affected by the change: ``multiple_app`` and ``access_control``, which rely on process isolation and file system permissions as in the existing implementation. QM requirements are out of scope for this assessment.

Whether any of the requirements above has to be changed is confirmed by the safety analyses and the component requirement review per component batch.

Could the change be a potential common cause or cascading failure initiator?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

No new common cause or cascading failure initiator is identified. Rationale:

- Exclusive implementation per binary: Both C++ implementations provide the same public API in the same namespace (``score::mw::per::kvs``) and are selected via distinct build targets. They cannot be linked into the same binary, so they never run in the same process; side-by-side coexistence exists at repository and build level only.
- No shared persisted data: The implementations use different on-disk formats. The ETAS C++ KVS verifies the file header and checksums of all persisted data and configuration and rejects foreign or corrupted data with an error via ``score::result``; it neither misinterprets nor silently overwrites data written by the existing implementation. Access to a KVS instance from multiple OS processes is excluded by ``feat_req__persistency__multiple_app``.
- No propagation of undetected corruption: Data corruption, incomplete writes and invalid reads are detected and reported to the application, so corrupted data is not passed on to consumers.
- Unchanged platform dependencies: The remaining shared elements (base libraries ``score_baselibs``, OS, file system and storage medium) are the same as for the existing implementation and are covered by the platform DFA.

This assessment is confirmed by re-checking the platform DFA and by the DFA of each component batch.

Which additional safety measures must be implemented to mitigate the risk?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

No additional safety measures are required beyond the mechanisms already provided by the ETAS C++ KVS and the integration approach. These mechanisms are verified as part of the integration:

- Explicit implementation selection via distinct build targets, with the ETAS C++ KVS inactive by default (see DR, decision 3).
- Integrity checks on all persisted data and configuration, including rejection of data in a foreign format, with error reporting via ``score::result`` and snapshot fallback.
- Verification of the requirements listed above against both implementations using the shared FIT, where feasible (see "Verification and realization").

Should the DFA of a component batch identify further risks, the resulting measures are added as component requirements.

Whether these mechanisms are sufficient, and how they compare to the current KVS safety concept, is assessed in the safety analyses; no claim of improved safety is made before that.

Safety work products and plan:

- Safety analyses (DFA, Safety Software Criticality Analysis), safety requirement traceability, and verification evidence are not yet available. ETAS provides them per component batch together with the corresponding integration PR, and improves them iteratively as allowed by :need:`gd_temp__change_impact_analysis`.
- The complete set of safety work products is a readiness gate for the C++ default switch targeted for v1.1.0 (see DR, decision 5 and section "Readiness gates").
- The Persistency Safety Manager (:need:`rl__safety_manager`) is involved in the review of this impact analysis and of each component batch with safety impact. Planning is tracked in `eclipse-score/persistency#854 <https://github.com/eclipse-score/persistency/issues/854>`_.

License impact
--------------

ETAS contributes the implementation under Apache-2.0, the license of ``eclipse-score/persistency``. ETAS committers confirm the contribution authorization.

Eclipse IP due diligence:

- Initial contribution: Due to its size, the ETAS C++ KVS is an initial contribution that is reviewed by the Eclipse IP Team in an IPLab issue before it is merged, according to the Eclipse IP Policy and the Eclipse Project Handbook. The IPLab issue will be created for each applicable PR.
- Third-party content: The licenses of all dependencies (see "Dependencies") are compatible with Apache-2.0 (Apache-2.0, BSD-2-Clause, public domain). They are vetted with the Eclipse Dash License Tool; dependencies not yet approved will be submitted to the Eclipse IP Team for review.
- Included third-party source: The MurmurHash3 source included in the ETAS C++ KVS keeps its original public-domain attribution and is reported as third-party content in the IP review.

Each integration PR undergoes the standard S-CORE contribution and license checks.
