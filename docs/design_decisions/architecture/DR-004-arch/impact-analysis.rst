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

The change replaces the C++ implementation of the key-value storage. It closes gaps in the coverage of the existing feature requirements (write amplification, multiple-process protection, integrity check, reset resistance) and improves performance and usability. API compatibility is the goal; the remaining API deltas are listed under "API & Storage Format Deltas".

The limitations of the existing implementation, the solution concept and the measured performance are documented in the DR, section "Context / Problem"; the coverage of the feature requirements is in "Feature requirement coverage" below.

Dependencies on other Change Requests
-------------------------------------

None

Estimates for Realization
-------------------------

Baselines & Repositories
^^^^^^^^^^^^^^^^^^^^^^^^

The target repository is the existing ``eclipse-score/persistency`` repository. The ETAS C++ KVS is published there in January 2027 under ``score/kvs_etas`` (`code <https://github.com/eclipse-score/persistency/tree/main/score/kvs_etas>`__), side-by-side with the existing C++ implementation under ``score/kvs``. This impact analysis refers to that published code; file references below are relative to ``score/kvs_etas``.

Baselines:

- For the publication and side-by-side delivery (January 2027, before the FCP, not part of the v1.0.0 release), the baseline is v1.0.0.
- For the cutover (rename of ``score/kvs_etas`` to ``score/kvs`` and deletion of the existing C++ implementation), the baseline is the latest release after v1.0.0 at the time the readiness gates are met; the target release is v1.1.0 (DR, decision 5). If the gates are not met in time, the cutover moves to a later release.

Affected elements and work products
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- C++ source code and Bazel build files: the ETAS C++ KVS is added side-by-side under ``eclipse-score/persistency/score/kvs_etas/``; the existing C++ implementation under ``score/kvs/`` is replaced only at cutover (v1.1.0, conditional, see below), when ``score/kvs_etas`` is renamed to ``score/kvs``.
- Rust implementation: the existing Rust implementation, its tests and its consumers are retained unchanged in parallel to the ETAS C++ KVS; no Rust sources or tests are removed by this change.
- Rust binding to the ETAS C++ KVS (FFI bindings, e.g., cxx/bindgen, and the related Bazel rules): added as an additional, optional implementation next to the existing Rust one. Scope, FFI build dependencies, Rust consumer impact, and verification are assessed in `eclipse-score/persistency#772 <https://github.com/eclipse-score/persistency/issues/772>`_. Replacing the Rust implementation by the binding is not part of this change and requires a separate decision and impact analysis.
- Feature requirements: affected. No change to the wording of any feature requirement is proposed by this DR, but their realization and coverage change ("Feature requirement coverage"). Requirements whose coverage changes, and how each is handled:

  - Improved by the ETAS C++ KVS (DR, "What and how", group A): :need:`feat_req__persistency__write_amplification`, :need:`feat_req__persistency__integrity_check`, :need:`feat_req__persistency__multiple_app`, :need:`feat_req__persistency__reset_resistant`, :need:`feat_req__persistency__recovery_from_reset`, :need:`feat_req__persistency__atomic_store`, :need:`feat_req__persistency__async_api`, :need:`feat_req__persistency__async_completion`, :need:`feat_req__persistency__support_datatype_keys`, :need:`feat_req__persistency__support_datatype_value`, :need:`feat_req__persistency__variant_management`, and partially :need:`feat_req__persistency__dynamic_memory_alloc`.
  - Not yet met by the ETAS C++ KVS and closed before the cutover (group C): :need:`feat_req__persistency__default_values`, :need:`feat_req__persistency__default_value_file`, :need:`feat_req__persistency__default_value_get`, :need:`feat_req__persistency__reset_to_default`, :need:`feat_req__persistency__cfg` (gap C2), and :need:`feat_req__persistency__tooling` (gap C4).
  - :need:`feat_req__persistency__tooling` and the binary format: viewing and modifying key-value pairs during development and debugging requires a tool for the binary format, because the files are no longer human-readable. This tool is a readiness gate for the cutover (gap C4). It also covers the "easily debuggable" expectation in the rationale of the feature description (``docs/features/persistency/index.rst``). This DR does not propose a change to that feature description.
  - :need:`feat_req__persistency__storage_backends`: fulfilled by neither implementation (one storage format each, no compile-time selection). The change does not make the coverage worse. This DR does not propose a requirement change; if one is needed, it follows as a separate change request.
  - :need:`feat_req__persistency__update_mechanism` (valid from v2.0.0) and :need:`feat_req__persistency__versioning` (valid from v1.5.0) do not bind the v1.1.0 cutover. The one-time format change from JSON to the binary format at the cutover is handled by the migration described in "Migration of persisted data".
- Component requirements: A new set of component requirements is part of the published solution.
- Architecture and detailed design: Part of the published solution.
- Component tests, feature integration tests: Tests using GoogleTest/FIT are included as part of the pitch and will be executed to validate the integration.

API & Storage Format Deltas
^^^^^^^^^^^^^^^^^^^^^^^^^^^

API compatibility is the goal of the integration, but it is not complete today:

- The ETAS public headers (``kvs.hpp``, ``kvsbuilder.hpp``, ``kvsvalue.hpp``, ``kvserror.hpp``) implement the earlier snake_case S-CORE API in namespace ``score::mw::per::kvs``, including ``KvsValue`` and its serialization. Upstream has since moved to ``score::kvs`` with a PascalCase API and keeps the snake_case methods as deprecated wrappers.
- Missing compared with upstream: ``is_value_default``, ``remove_all_keys``, ``discard_pending_changes``, ``get_storage_file_size``, ``calculate_potential_size``, a configurable snapshot max count, and ``need_defaults_flag(KvsDefaults)`` (ETAS takes a ``bool``).
- Present but not functional yet: ``get_default_value``, ``reset_key``, ``has_default_value``, ``get_kvs_filename`` and ``get_hash_filename`` return an error; the ``need_defaults`` and ``need_kvs`` flags are ignored.
- Additional in ETAS: ``snapshot_create`` and ``snapshot_delete`` with explicit IDs, ``init_finished(timeout)``, typed ``set_value<T>`` and ``get_value<T>``, and the builder options ``cache_medium_values`` and ``deferred_loading``. ``KvsBuilder::dir()`` accepts either a directory (configuration-less mode) or the path of a binary configuration file.

Aligning the ETAS headers with the then-current upstream API, and implementing the missing methods, is a readiness gate for the C++ default switch (DR, "What and how", gap C3). Consumers that use only ``KvsValue``-based calls then need no source changes.

The on-disk format of the persisted data differs from the current implementation. The JSON serialization used by the existing S-CORE implementation is human-readable, while the ETAS implementation uses a binary serialization format that is more efficient but not human-readable. If the persisted data is read bypassing the Persistency layer, it will not be interpretable without the ETAS serialization logic.
This shall be considered, e.g., when an application reads the data directly from the on-disk storage.

Feature requirement coverage
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Assessment of both C++ implementations against :need:`doc__feature_persistency_requirements`. Existing C++: ``eclipse-score/persistency`` at commit ``f26ad42`` (2026-12-21); file references are relative to ``score/kvs``. ETAS C++: the code published under ``score/kvs_etas``; references name its components. TODO DR004-22: replace the component names with permalinks into the published baseline.

F = fulfilled, P = partially fulfilled, N = not fulfilled, n.a. = valid from a later release than v1.1.0.

.. list-table::
   :header-rows: 1
   :widths: 18 6 30 30 16

   * - Requirement
     - ASIL
     - Existing C++
     - ETAS C++
     - Change
   * - :need:`feat_req__persistency__cpp_rust`
     - QM
     - F: C++ ``score/kvs`` and Rust ``rust_kvs``.
     - N: C++ only.
     - Existing Rust implementation retained (DR decision 4).
   * - :need:`feat_req__persistency__os_agnostic`
     - QM
     - F: POSIX via ``score::os``; Linux and QNX in CI.
     - F: POSIX via the ``fileio`` abstraction; Linux and QNX 8, x86_64 and aarch64, in CI.
     - Equal.
   * - :need:`feat_req__persistency__variant_management`
     - QM
     - N: no version information in data files (FIT strict xfail, #440).
     - P: versioned model factory; format version in value files and configuration; only version 1 exists.
     - Improved.
   * - :need:`feat_req__persistency__dynamic_memory_alloc`
     - B
     - N: ``std::unordered_map``, ``std::string`` and a JSON DOM allocate at runtime (``dfa.rst:278``).
     - P: central structures reserved at initialization; type aliases (``types/``) switch all containers and strings to ``score::cpp::pmr`` variants with a custom allocator; default build uses ``std``, no preallocating memory resource yet.
     - Improved; gap remains.
   * - :need:`feat_req__persistency__multiple_kvs`
     - QM
     - F: up to 10 instances per process.
     - F: one directory, file set and lock per instance.
     - Equal.
   * - :need:`feat_req__persistency__multiple_app`
     - B
     - N: no inter-process lock (#794).
     - F: exclusive ``lockf`` lock per instance (advisory) and in-process registry; error ``ResourceBusy``.
     - Solved.
   * - :need:`feat_req__persistency__access_control`
     - B
     - P: files 0640, directory 01750; relies on OS access control.
     - P: owner-only permissions (files 0600, directories 0700); relies on OS access control; verified by a QNX DAC/MAC security integration test.
     - Improved (stricter defaults, tested).
   * - :need:`feat_req__persistency__cfg`
     - B
     - P: optional JSON configuration; no "Access Mode".
     - P: optional FlatBuffers configuration, verified on load, plus configuration-less mode; no "Access Mode"; "Need Defaults" and "Need Kvs" missing; snapshot count fixed at 3; ``max_storage`` not enforced.
     - Gap C2.
   * - :need:`feat_req__persistency__cfg_priority`
     - B
     - F
     - F: a configuration file replaces the builder options; not yet traced.
     - Gap C2 (traceability).
   * - :need:`feat_req__persistency__support_datatype_keys`
     - B
     - P: printable ASCII only, at most 32 bytes.
     - P: any byte string of 1 to 32 bytes (UTF-8 accepted, not validated).
     - Improved.
   * - :need:`feat_req__persistency__support_datatype_value`
     - B
     - P: ``KvsValue`` only (nested arrays and objects); each element wrapped in a ``KvsValue``.
     - F: ``KvsValue`` plus typed serialization of all standard library types.
     - Improved.
   * - :need:`feat_req__persistency__default_values`
     - B
     - F
     - N: storage layout prepared, not implemented.
     - Gap C1.
   * - :need:`feat_req__persistency__default_value_file`
     - B
     - F: JSON plus Adler-32 hash file.
     - N
     - Gap C1.
   * - :need:`feat_req__persistency__default_value_get`
     - B
     - F
     - N: ``get_default_value`` returns an error.
     - Gap C1.
   * - :need:`feat_req__persistency__reset_to_default`
     - B
     - F
     - N: ``reset_key`` returns an error.
     - Gap C1.
   * - :need:`feat_req__persistency__store_data`
     - B
     - F
     - F
     - Equal.
   * - :need:`feat_req__persistency__reset_resistant`
     - B
     - P: data and hash committed by two renames (``kvs.cpp:1042-1055``).
     - F: metadata and small values by the A/B commit; medium and large values with the configurable write strategy ``kCopyOnWrite`` (default ``kInPlace``).
     - Solved (configurable).
   * - :need:`feat_req__persistency__recovery_from_reset`
     - B
     - P: detection only; recovery by opening a snapshot manually.
     - F: automatic recovery of metadata from the second file; medium and large values with ``kCopyOnWrite`` (with ``kInPlace`` detected, not recovered).
     - Solved (configurable).
   * - :need:`feat_req__persistency__atomic_store`
     - B
     - P: data file atomic, data plus hash not.
     - F: all metadata of one ``flush()`` atomic; medium and large values with ``kCopyOnWrite``.
     - Solved (configurable).
   * - :need:`feat_req__persistency__write_amplification`
     - B
     - N: whole file rewritten on every flush (``fmea.rst:186``).
     - F: only modified 4 KiB blocks and changed values written; LZ4 for large values.
     - Solved.
   * - :need:`feat_req__persistency__load_data`
     - B
     - F
     - F
     - Equal.
   * - :need:`feat_req__persistency__cached_access`
     - B
     - F: full cache only.
     - F: cached, direct and deferred access.
     - Extended.
   * - :need:`feat_req__persistency__integrity_check`
     - B
     - P: one Adler-32 per file.
     - F: CRC32C per metadata record, Murmur3-128 per header and medium/large value.
     - Solved.
   * - :need:`feat_req__persistency__confidential_storage`
     - QM
     - n.a. (v2.0.0)
     - n.a. (v2.0.0)
     - —
   * - :need:`feat_req__persistency__storage_backends`
     - B
     - N: JSON hard-wired.
     - N: one binary format.
     - Gap in both.
   * - :need:`feat_req__persistency__async_api`
     - B
     - N
     - P: asynchronous initialization (deferred loading) only.
     - Improved.
   * - :need:`feat_req__persistency__async_completion`
     - B
     - N
     - P: ``init_finished(timeout)``; no callback.
     - Improved.
   * - :need:`feat_req__persistency__snapshot_create`
     - B
     - P: full data copy into reusable slots; no layout version.
     - P: metadata-only copy into reusable slots; no layout version.
     - Improved efficiency; gap in both.
   * - :need:`feat_req__persistency__snapshot_restore`
     - B
     - F: snapshot file is read and parsed into memory; ``Flush()`` needed to persist.
     - F: metadata-only restore, committed atomically.
     - Improved efficiency.
   * - :need:`feat_req__persistency__snapshot_remove`
     - B
     - F
     - F
     - Equal.
   * - :need:`feat_req__persistency__concurrency`
     - B
     - F: one mutex per instance.
     - F: one mutex per instance; stress tests.
     - Equal.
   * - :need:`feat_req__persistency__bounded_execution`
     - B
     - P: storage quota optional (default unlimited), checked at flush only.
     - P: statically bounded structures (keys, record blocks, snapshots, arena size); timeouts while loading; ``max_storage`` not enforced; no WCET analysis; not yet traced.
     - Improved; gap remains (C2).
   * - :need:`feat_req__persistency__versioning`
     - B
     - n.a. (v1.5.0); not implemented.
     - n.a. (v1.5.0); groundwork only.
     - —
   * - :need:`feat_req__persistency__update_mechanism`
     - B
     - n.a. (v2.0.0)
     - n.a. (v2.0.0)
     - —
   * - :need:`feat_req__persistency__fast_access`
     - QM
     - F: hash map, average O(1).
     - F: hash map, average O(1).
     - Equal.
   * - :need:`feat_req__persistency__tooling`
     - B
     - P: Rust ``kvs_tool`` for the JSON format.
     - N: configuration generator only.
     - Gap C4.

Dependencies
^^^^^^^^^^^^

The following runtime and build-time dependencies are used by the ETAS C++ KVS. Test-only dependencies (``googletest``, ``google_benchmark``, ITF) are already used by ``eclipse-score/persistency`` or are dev dependencies that do not reach consumers. The only new dependency compared with the existing C++ implementation is ``lz4`` (runtime); FlatBuffers is already a transitive dependency through ``score_baselibs``.

.. list-table::
   :header-rows: 1
   :widths: 20 18 15 47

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
     - S-CORE Bazel registry; already used by the existing implementation. The ETAS C++ KVS currently uses 0.2.19, ``eclipse-score/persistency`` uses 0.4.0; the ETAS C++ KVS is aligned to the version used by ``eclipse-score/persistency`` with the publication, and local patches are upstreamed or removed.
   * - FlatBuffers (``flatbufferscpp`` runtime library, ``flatc`` code generator)
     - Runtime (verification and access of the binary configuration); build time (C++ header and JSON schema generation from ``per_config.fbs``)
     - Apache-2.0
     - Not a direct dependency: used through ``@score_baselibs//score/flatbuffers``, which declares the BCR module ``flatbuffers`` 25.12.19.bcr.1. Every consumer of ``score_baselibs`` resolves it already.
   * - ``lz4`` (library only)
     - Runtime (compression of large values)
     - BSD-2-Clause
     - BCR module ``lz4`` 1.10.0.bcr.2; not available in the S-CORE Bazel registry. Resolution by consumers: see "Toolchain Impact".
   * - Python 3
     - Build time only (embedding of the default configuration as a C++ header)
     - PSF-2.0
     - Host interpreter, as already required by the S-CORE documentation and tooling build.
   * - MurmurHash3
     - Runtime (hashing)
     - Public domain
     - Included as source in the ETAS C++ KVS (``src/cpp/util/details/murmur3.hpp``); no external dependency.


Verification and realization
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The published code includes unit tests (GoogleTest, about 1,300 test cases), component tests, feature integration tests, crash-recovery tests with injected process termination, and a QNX security integration test. These run in CI on x86_64 Linux (with ASan, UBSan, LSan and LLVM coverage) and x86_64 QNX, and on aarch64 QNX and Linux for main and release builds. The coverage figures of the presentation (2026-11-02: unit test line/branch coverage 76% / 88% for ETAS against 90% / 95% for the existing implementation) are re-measured on the published baseline; reaching at least the coverage level of the existing implementation is part of the readiness gates. Reuse or adapt the existing feature integration tests (FIT) and, where feasible, run CIT/FIT against both implementations for comparison and regression testing; the `KVS tool <https://github.com/eclipse-score/persistency/issues/441>`_ may support this. Rust-binding verification is planned in `eclipse-score/persistency#772 <https://github.com/eclipse-score/persistency/issues/772>`_.

Follow-up issues for the readiness gates (DR, "What and how", group C) define test targets and acceptance criteria; their PRs provide verification evidence.

The DR records the rough release schedule. The Persistency Feature Team owns detailed implementation and verification planning under `eclipse-score/persistency#735 <https://github.com/eclipse-score/persistency/issues/735>`_; its sub-issues capture effort, resources, risks, responsible GitHub usernames, cross-organization responsibilities, ongoing maintenance, milestones, and dependencies.

Potential Impact on the platform
--------------------------------

The goal is to preserve the C++ API (remaining deltas: "API & Storage Format Deltas"); the Rust API is not affected. Stored data and snapshots, the configuration file format and runtime behavior change.

Migration of persisted data
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Data persisted by the existing C++ implementation (JSON data files, default-value files and snapshots, each with its Adler-32 hash file) cannot be read by the ETAS C++ KVS. At the cutover, the data is migrated as follows:

- Conversion: a migration tool reads an existing JSON instance (data, defaults, snapshots), verifies its hash, and writes the key-value pairs through the ``KvsValue`` API of the ETAS C++ KVS into a new instance; the source files are kept unchanged until the conversion has been committed. The tool is provided and tested against the existing FIT data before the cutover (DR, "What and how", gap C6).
- Version detection: the ETAS C++ KVS is extended (part of gap C6) to recognize the files of the existing implementation in an instance directory and to report this as a dedicated error instead of treating the instance as empty, so that the application or the integrator runs the conversion and existing data is never silently lost.
- Rollback: because the source files are kept, a downgrade to the existing implementation reads the unchanged JSON data. Changes made after the conversion are not transferred back; this downgrade restriction is documented in the release notes of the cutover release.
- Reset instead of conversion is allowed only for consumers that explicitly accept the loss of persisted data. TODO DR004-24: confirm per known consumer (see "Affected Consumers") whether conversion is needed or a reset is acceptable.

The ETAS C++ KVS is not part of the S-CORE v1.0.0 release; v1.0.0 ships and uses only the existing C++ KVS and is therefore unaffected.
From January 2027, the ETAS implementation is available side-by-side with the existing one under ``eclipse-score/persistency/score/kvs_etas/``, inactive by default, so the publication is non-breaking.
Switching to the ETAS implementation and retiring the legacy C++ implementation is targeted for v1.1.0, conditional on the readiness gates in the DR (decision 5 and section "Readiness gates") being met. If the gates are not met, the legacy C++ implementation is retained and the switch is deferred.

Affected Consumers
^^^^^^^^^^^^^^^^^^

Known consumers:

- `config_management <https://github.com/eclipse-score/config_management>`_
- `reference_integration <https://github.com/eclipse-score/reference_integration>`_
- `os_autosd <https://github.com/eclipse-score/os_autosd>`_: two examples depend on ``@score_persistency//:kvs_cpp`` (``examples/score_os_autosd_example_persistency`` and ``examples/hello_world_arm``), and its CI builds persistency from ``main`` (``tests/score-modules/bazel/score_target_modules.MODULE.bazel``).

None of these consumers reads the persisted data directly from the disk storage.

Impact of the publication on ``main`` (side-by-side phase), which reaches os_autosd immediately and the other consumers with their next update:

- Build targets: ``score/kvs_etas`` adds new targets only; ``:kvs_cpp`` and the other existing targets keep their sources and dependencies. No consumer references the new targets, so no consumer binary changes.
- Module graph: ``eclipse-score/persistency`` gains the ``bazel_dep`` on ``lz4``. Bazel resolves the complete module graph of the root module, including modules of targets that are never built, so every consumer has to resolve ``lz4`` from the publication onwards (see "Toolchain Impact").
- ``score_baselibs`` version: unchanged, because the ETAS C++ KVS is aligned to the version used by ``eclipse-score/persistency`` (see "Dependencies").

Impact of the cutover: ``:kvs_cpp`` then builds the ETAS C++ KVS. Consumers need source changes only if they use API deltas that are not closed by gap C3, and their persisted data is migrated as described in "Migration of persisted data".

Toolchain Impact
^^^^^^^^^^^^^^^^

No impact on OS, compiler or build flags: the ETAS C++ KVS builds with the S-CORE toolchains already used by ``eclipse-score/persistency`` for the supported targets (Linux and QNX, x86_64 and aarch64).

Registry resolution: Bazel uses the registry list of the root module, not that of ``eclipse-score/persistency``. ``lz4`` and ``flatbuffers`` are available only in the BCR, not in the S-CORE Bazel registry. All known consumers list the BCR after the S-CORE registry in their ``.bazelrc`` (verified on 2026-12-22: ``reference_integration/.bazelrc:5-6``, ``config_management/.bazelrc:15-16``, ``os_autosd/.bazelrc:8-9``), so they resolve ``lz4`` without changes, as they already resolve ``flatbuffers`` for ``score_baselibs``. Consumers without a BCR fallback would need to add it, or ``lz4`` is added to the S-CORE Bazel registry. This is checked again with the publication.

The optional Rust binding to the ETAS C++ KVS may add FFI tooling and a C++/Rust interop build dependency to the Rust toolchain. This is assessed in `eclipse-score/persistency#772 <https://github.com/eclipse-score/persistency/issues/772>`_; as the existing Rust implementation is retained in parallel, Rust consumers are not affected until they opt in to the binding.

Potential Impact on Security
----------------------------

The ETAS C++ KVS operates as a local storage library within the hosting process. It introduces no network interfaces, IPC channels or cryptographic mechanisms, and its trust boundaries are equivalent to the existing KVS: the API is called by the hosting application, and the persisted files and the configuration file are read from local storage. Confidential storage (encryption) is implemented neither in the existing S-CORE KVS nor in the ETAS C++ KVS.

How could a malicious user take advantage of the change?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The change introduces two new inputs compared to the existing KVS:

- New parsers for data from storage: The persisted files (binary format), the binary configuration file and LZ4-compressed values are read from the file system and parsed by new code. An attacker with write access to the storage could provide manipulated files to trigger out-of-bounds reads, excessive memory or CPU consumption, or a misinterpretation of data. This replaces the JSON parsing of the existing KVS; the storage remains an input of the same trust level.
- New third-party dependency (supply chain): ``lz4`` is added as a runtime dependency (see "Dependencies"). FlatBuffers is already a transitive dependency through ``score_baselibs``, but its runtime verifier now processes an input from storage (the binary configuration file). The MurmurHash3 implementation is public-domain code included in the ETAS sources and is not an external dependency. ``rules_cc`` and ``score_baselibs`` are already used by the existing implementation.

Mitigations already provided:

- The binary configuration file is validated with the FlatBuffers verifier before use; invalid or oversized configuration files are rejected.
- File headers and checksums (CRC32C, MurmurHash3) of persisted data are verified on read; data with an invalid header, checksum or size is rejected with an error via ``score::result``.
- LZ4 decompression uses the LZ4 frame API with a fixed-size output buffer, which bounds the memory consumption per decompression step.
- ``lz4`` is consumed as a pinned version from the Bazel Central Registry (``lz4`` 1.10.0.bcr.2) and is included in the SBOM (``score_sbom``); it is subject to the S-CORE dependency and license review.

The checksums detect accidental corruption but are not cryptographic; they do not protect against intentional manipulation by an attacker with write access to the storage (see below).

Which security requirements are affected or have to be changed?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

No change to the wording of a security-relevant feature requirement is proposed. The realization of the following security-relevant requirements changes and their verification has to be re-established for the ETAS C++ KVS:

- :need:`feat_req__persistency__cfg` and :need:`feat_req__persistency__cfg_priority`: configuration via a new binary configuration file with a new parser.
- :need:`feat_req__persistency__reset_resistant`: new write and recovery mechanism (file header as transaction-complete indicator).
- :need:`feat_req__persistency__access_control`: realization still based on OS access control, as in the existing implementation; the ETAS C++ KVS creates files with mode 0600 and directories with mode 0700 (existing implementation: 0640 and 01750).
- :need:`feat_req__persistency__confidential_storage` (QM): not implemented, as in the existing implementation.

Could the change enable new threat scenarios or attack paths?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


No new attack path is introduced: manipulating the persisted data or configuration still requires write access to the storage, as for the existing KVS. The threat scenario "malformed file from storage" is shifted from the JSON parser to the new binary, configuration and LZ4 parsers, and the supply-chain scenario is extended by ``lz4``. Both are mitigated as described above and are verified by robustness tests with corrupted, truncated and oversized input. Fuzz testing of the parsers is evaluated before the cutover.

Could the change impact functional safety?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Yes, a manipulated file that is not detected would affect data integrity (:need:`feat_req__persistency__integrity_check`). The non-cryptographic checks detect accidental corruption only. Protection against intentional manipulation relies on OS access control, as for the existing KVS. See "Potential Impact on Safety".

Are the cybersecurity claims and assumptions still valid after the change?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Yes, with the extensions above. The existing assumptions remain valid: the KVS runs within the hosting process, the storage is protected by OS access control, and no confidentiality is provided. The claim that only data from the trusted local storage is parsed is unchanged; the parsers that process it are new and are covered by the mitigations and verification above. The security analyses (trust boundary, vulnerability analysis) are not yet available. ETAS provides them for the published code and improves them iteratively, as allowed by :need:`gd_temp__change_impact_analysis`; they are a readiness gate for the cutover.

Which additional security measures must be implemented to mitigate the risk?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Robustness tests (corrupted, truncated, oversized input) for all new parsers (persisted files, binary configuration, LZ4) before the cutover.
- Evaluation of fuzz testing for the binary format, configuration and LZ4 parsers.
- Inclusion of ``lz4`` in the SBOM and in the S-CORE dependency and vulnerability monitoring.

Cryptographic tamper protection and confidential storage are out of scope of this change, as for the existing KVS.

Security work products and plan:

- The Persistency Security Manager (:need:`rl__security_manager`) is involved in the review of this impact analysis and of the security analyses, because the change has security impact (new parsers for input from storage, new supply-chain dependency ``lz4``).
- The security analyses and the measures above are tracked in TODO DR004-23: create the persistency issue for the security analyses, analogous to `eclipse-score/persistency#854 <https://github.com/eclipse-score/persistency/issues/854>`_ for safety, and link it here.

Potential Impact on Safety
--------------------------

Classification: The Persistency feature (:need:`feat__persistency`) is classified ASIL_B; 30 of its 36 feature requirements (``feat_req__persistency__*``) are ASIL_B, the remaining 6 are QM. The ETAS C++ KVS does not change this classification and targets ASIL_B as well.

Current status: Neither the existing KVS implementation nor the ETAS C++ KVS provides full ASIL_B qualification evidence yet. The change therefore does not lower the current safety status, but the ASIL_B suitability of the ETAS C++ KVS has to be demonstrated by the safety work products listed at the end of this chapter. The platform DFA (``docs/safety/platform_dfa.rst`` in ``eclipse-score/score``) analyses ``feat__persistency`` and has to be re-checked for the changed implementation.

Which safety requirements are affected or have to be changed?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

No change to the wording of an ASIL_B feature requirement is proposed. Because the implementation fulfilling them is replaced, the verification evidence of all ASIL_B feature requirements has to be re-established for the ETAS C++ KVS. The ETAS component requirements are part of the published code (see "Affected elements and work products").

The following ASIL_B feature requirements are directly affected by a changed realization and need particular attention:

- Changed fault detection and data integrity mechanisms: :need:`feat_req__persistency__integrity_check`, :need:`feat_req__persistency__reset_resistant`, :need:`feat_req__persistency__recovery_from_reset`, :need:`feat_req__persistency__atomic_store`, :need:`feat_req__persistency__snapshot_create`, :need:`feat_req__persistency__snapshot_restore`, :need:`feat_req__persistency__snapshot_remove`. The ETAS C++ KVS uses checksums (CRC32C, MurmurHash3), a dual-file metadata commit with the file header as transaction-complete indicator, and automatic recovery from the second file, with error reporting via ``score::Result``. For medium and large values, reset resistance requires the write strategy ``kCopyOnWrite`` (see DR, "What and how", group A).
- Changed on-disk format (binary instead of JSON): :need:`feat_req__persistency__tooling` and :need:`feat_req__persistency__default_value_file`. Tool support for the binary format (gap C4), default-value import (gap C1) and the migration of JSON data (gap C6, "Migration of persisted data") are readiness gates for the cutover.
- Changed configuration (binary FlatBuffers configuration file, or configuration-less mode): :need:`feat_req__persistency__cfg`, :need:`feat_req__persistency__cfg_priority`.
- Changed process protection: :need:`feat_req__persistency__multiple_app` is newly realized by an exclusive file lock per instance.
- Changed memory, concurrency and timing behavior: :need:`feat_req__persistency__dynamic_memory_alloc`, :need:`feat_req__persistency__concurrency`, :need:`feat_req__persistency__cached_access`, :need:`feat_req__persistency__bounded_execution`, :need:`feat_req__persistency__write_amplification`, :need:`feat_req__persistency__async_api`, :need:`feat_req__persistency__async_completion`.
- Unchanged coverage: :need:`feat_req__persistency__storage_backends` is fulfilled by neither implementation (see "Affected elements and work products"); :need:`feat_req__persistency__access_control` still relies on OS access control.

QM requirements are out of scope for this assessment. Whether any of the requirements above has to be changed is confirmed by the safety analyses and the review of the ETAS component requirements.

Could the change be a potential common cause or cascading failure initiator?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

No new common cause or cascading failure initiator is identified. Rationale:

- Exclusive implementation per binary: Both C++ implementations provide their public API in namespace ``score::mw::per::kvs`` (in the existing implementation as an alias of ``score::kvs``). If both were linked into one binary, duplicate non-inline symbols would fail the link, but inline and template code would be an undetected ODR violation. This is prevented by the build, not by the linker:

  - A single Bazel build setting selects the C++ implementation, for example ``--//score:kvs_impl=legacy|etas`` with ``legacy`` as default during coexistence. ``:kvs_cpp`` becomes an alias that selects the implementation from this setting, and the library targets of each implementation carry ``target_compatible_with`` on the matching setting value. A target that depends on both implementations is therefore incompatible in every configuration and cannot be built.
  - CI builds and runs the FIT in both configurations, and a build test checks that a target depending on both implementations is reported as incompatible.
  - The mechanism is delivered with the publication. TODO DR004-26: reference the targets and the CI job once published. Until then, "do not link both C++ KVS implementations into one binary" is an assumption of use for integrators.
- No shared persisted data: The implementations use different file names and on-disk formats, and a KVS instance is accessed by one implementation only. The ETAS C++ KVS verifies the file header and checksums of all persisted data and configuration and rejects corrupted data with an error via ``score::Result``. Existing JSON data in an instance directory is reported instead of being silently ignored or overwritten (gap C6, "Migration of persisted data"). Access to a KVS instance from multiple OS processes is prevented by :need:`feat_req__persistency__multiple_app`.
- No propagation of undetected corruption: Data corruption, incomplete writes and invalid reads are detected and reported to the application, so corrupted data is not passed on to consumers.
- Unchanged platform dependencies: The remaining shared elements (base libraries ``score_baselibs``, OS, file system and storage medium) are the same as for the existing implementation and are covered by the platform DFA.

This assessment is confirmed by re-checking the platform DFA and by the DFA of the ETAS C++ KVS.

Which additional safety measures must be implemented to mitigate the risk?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

No additional safety measures are identified so far; the DFA of the ETAS C++ KVS confirms this (see below). The following existing and planned mechanisms are verified before the cutover:

- Exclusive selection of one C++ implementation per build, with the existing implementation as default during coexistence (see "Could the change be a potential common cause or cascading failure initiator?" and DR, decision 3).
- Integrity checks on all persisted data and configuration, with error reporting via ``score::Result`` and automatic metadata recovery.
- Verification of the requirements listed above against both implementations using the shared FIT, where feasible (see "Verification and realization").

Should the DFA identify further risks, the resulting measures are added as component requirements.

Whether these mechanisms are sufficient, and how they compare to the current KVS safety concept, is assessed in the safety analyses; no claim of improved safety is made before that.

Safety work products and plan:

- Safety analyses (DFA, Safety Software Criticality Analysis), safety requirement traceability, and verification evidence are not yet available. ETAS provides them for the published code in follow-up PRs and improves them iteratively as allowed by :need:`gd_temp__change_impact_analysis`.
- The complete set of safety work products is a readiness gate for the C++ default switch targeted for v1.1.0 (see DR, decision 5 and section "Readiness gates").
- The Persistency Safety Manager (:need:`rl__safety_manager`) is involved in the review of this impact analysis and of every follow-up PR with safety impact. Planning is tracked in `eclipse-score/persistency#854 <https://github.com/eclipse-score/persistency/issues/854>`_.

License impact
--------------

License transition in two steps:

1. Publication for review (January 2027): The code under ``score/kvs_etas`` carries the ETAS GmbH copyright notice until this FEP has been accepted. This allows the code-based review of the proposal before the contribution decision is taken. It is not selected by default and not part of any S-CORE release while under ETAS copyright.
2. Contribution (after FEP acceptance): ETAS re-licenses the code under Apache-2.0, the license of ``eclipse-score/persistency``, replaces the ETAS copyright header with the Eclipse Foundation contributor header (SPDX ``Apache-2.0``), and renames ``score/kvs_etas`` to ``score/kvs`` with the C++ default switch. ETAS committers confirm the contribution authorization.

Eclipse IP due diligence:

- Initial contribution: Due to its size, the ETAS C++ KVS is an initial contribution that is reviewed by the Eclipse IP Team in an IPLab issue according to the Eclipse IP Policy and the Eclipse Project Handbook. TODO DR004-21: confirm with the Eclipse IP Team and the project leads that the publication under ETAS copyright in step 1 is acceptable in ``eclipse-score/persistency`` (alternative: a review branch or an ETAS-owned mirror referenced from this DR); open the IPLab issue no later than the re-licensing in step 2.
- Third-party content: The licenses of the runtime and build-time dependencies (see "Dependencies") are compatible with Apache-2.0 (Apache-2.0 for ``rules_cc``, ``score_baselibs`` and FlatBuffers; BSD-2-Clause for ``lz4``; PSF-2.0 for the Python 3 host interpreter; public domain for MurmurHash3). They are vetted with the Eclipse Dash License Tool; dependencies not yet approved will be submitted to the Eclipse IP Team for review.
- Included third-party source: The MurmurHash3 source included in the ETAS C++ KVS keeps its original public-domain attribution and is reported as third-party content in the IP review.

Each integration PR undergoes the standard S-CORE contribution and license checks.
