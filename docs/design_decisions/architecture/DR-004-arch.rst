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

   Working draft, 2026-12-22; not accepted or ready for Final Comment Period (FCP). TODO DR004-18: recheck provisional DR numbering before merge; no conflict was found on 2026-11-20.

.. dec_rec:: Integrate the ETAS KVS implementation through staged replacement
   :id: dec_rec__arch__etas_kvs_integration
   :status: proposed
   :context: ETAS offers an existing proprietary KVS implementation requiring an agreed integration, compatibility and verification strategy.
   :decision: Publish the ETAS C++ KVS side-by-side with the existing KVS under score/kvs_etas, followed by a gated switch to the ETAS C++ implementation.
   :tracking: https://github.com/eclipse-score/score/issues/3513
   :version: 1
   :affects: feat__persistency
   :consequences: Existing C++ implementation will be completely replaced by the ETAS KVS implementation: score/kvs_etas is renamed to score/kvs and the existing C++ implementation is deleted, targeted for v1.1.0 and conditional on the readiness gates. Existing Rust implementation will be retained in parallel.

* Author: `@tizava <https://github.com/tizava>`_.
* Shepherd: `@umaucher <https://github.com/umaucher>`_.
* Classification: Enhancement / major Feature Modification proposed. See chapter "Type of Change Request" in :doc:`DR-004-arch/impact-analysis` for more details.
* Umbrella epic: `eclipse-score/persistency#735 <https://github.com/eclipse-score/persistency/issues/735>`_; focused delivery topics use sub-issues.

Context / Problem
-----------------

Persistency currently provides C++ and Rust implementations; this DR concerns the C++ implementation only. The existing S-CORE C++ KVS (``score/kvs``) and the ETAS C++ KVS were developed independently against the identical feature requirements (:need:`doc__feature_persistency_requirements`). This section contains the content of the `ETAS component presentation`_ that is relevant for the decision; the presentation is not needed to understand the DR.

Statements about the existing implementation refer to ``eclipse-score/persistency`` at commit `f26ad42 <https://github.com/eclipse-score/persistency/tree/f26ad42d0baf3819e4c5166e79feb509783e97fb/score/kvs>`__ (2026-12-21); many of the limitations are also recorded in its own safety analyses (``score/kvs/docs/safety_analysis/dfa.rst`` and ``fmea.rst``).

Limitations of the existing C++ implementation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **Late data availability at startup.** Only full cached access exists: ``Build()`` reads and parses the complete JSON file into an ``std::unordered_map`` before the instance can be used. Startup time and RAM consumption grow with the total data size, independent of which keys the application actually needs early.
2. **High write amplification** (:need:`feat_req__persistency__write_amplification`, not fulfilled). Every ``Flush()`` serializes the complete storage to JSON and rewrites the whole data file and hash file, also when nothing has changed (``kvs.cpp:1074-1091``; ``fmea.rst:186``). On eMMC/UFS flash this directly consumes program/erase cycles.
3. **Reset-resistance gap** (:need:`feat_req__persistency__reset_resistant`, :need:`feat_req__persistency__atomic_store`, :need:`feat_req__persistency__recovery_from_reset`, partially fulfilled). The data file is written via temporary file, ``fdatasync`` and ``rename``, but data and hash are committed by two separate renames (``kvs.cpp:1042-1055``). A reset between them leaves new data with the old hash while the previous state is already replaced, so neither state can be loaded (``fmea.rst:121-124``). Recovery is not automatic: the implementation only detects the mismatch, and the application has to select and open a previously created snapshot itself (``kvs_builder.h:38-50``). Because snapshots are created only explicitly, as required by :need:`feat_req__persistency__snapshot_create`, an application that has not created a snapshot loses its persisted data in this case.
4. **Coarse integrity check** (:need:`feat_req__persistency__integrity_check`, partially fulfilled). One Adler-32 checksum per file, stored in a separate ``.hash`` file (``internal/kvs_helper.cpp:182-229``). Corruption is detected only for the file as a whole, so a single corrupted byte makes the whole instance unreadable, and Adler-32 has weak error detection for short data.
5. **No optimization for medium and large values.** All values are stored as JSON text in one file and are re-encoded on every flush. For 64 KiB values this dominates set, get and flush times (see "Measured effect").
6. **Limited API usability for composite values.** Every element of an array or object has to be wrapped in a ``KvsValue`` temporary; the example ``std::map<std::string, std::vector<uint8_t>>`` with three entries needs 14 ``KvsValue`` objects. There is no typed ``get``.
7. **Further ASIL_B requirements not fulfilled:** no protection against access from a second process (:need:`feat_req__persistency__multiple_app`, `#794 <https://github.com/eclipse-score/persistency/issues/794>`_), no asynchronous API or completion signalling (:need:`feat_req__persistency__async_api`, :need:`feat_req__persistency__async_completion`; ``dfa.rst:237,252``), JSON hard-wired without backend abstraction (:need:`feat_req__persistency__storage_backends`), and heap allocation at runtime (:need:`feat_req__persistency__dynamic_memory_alloc`; ``dfa.rst:278``).

Solution concept of the ETAS implementation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Separation of metadata and data.** Each key has 64 bytes of metadata: a 32-byte name slot and a 32-byte value record with its own CRC32C. Small values (scalars up to 8 bytes) are stored inline in the record, medium values in a buddy-allocated arena file, and large values in one file per key and revision, LZ4-compressed from 4 KiB.
* **Power-fail-safe metadata commit.** Metadata is kept in a dual-file (A/B) pair. Changed 4 KiB record blocks are written to the passive file and synced, then a 4 KiB header with a monotonic counter and a Murmur3-128 checksum is written with ``O_DSYNC`` as the commit marker. On open, the newest valid file wins, and the other one is recovered from it automatically. Recovery to the last committed state therefore needs neither a snapshot nor an action of the application. The A/B pair is not an implicit snapshot in the sense of :need:`feat_req__persistency__snapshot_create`: it duplicates only the 64-byte metadata per key, is internal to the commit protocol, and is not visible or restorable as a point-in-time view; snapshots remain explicit.
* **Low write amplification.** Only modified record blocks are written; unchanged data is not rewritten on ``flush()``.
* **Early availability.** Metadata is loaded at open and individual values are read on demand. Medium values can optionally be cached, and deferred loading fills the cache in the background while read access is already possible. Write access becomes available when loading has finished (``init_finished(timeout)``).
* **Metadata-only snapshots.** A snapshot copies the value records and pins the referenced medium and large payloads instead of copying the data.
* **Typed API in addition to** ``KvsValue``. ``set_value<T>`` and ``get_value<T>`` serialize standard library types (integral, floating point, strings, containers, tuples, ``std::optional``, ``std::variant``, enums) without intermediate ``KvsValue`` objects; ``KvsValue`` remains supported for migration.

Measured effect
^^^^^^^^^^^^^^^

Setup: Raspberry Pi 4 with SD card; Google Benchmark; head of both main branches on 2026-10-30; ETAS in cached mode, because the existing implementation supports only this mode. The data layout follows a diagnostic application: 7 arrays of 4 KiB and 3 scalar values of 64 bit. The benchmark sources are published with the code (``benchmark/``) so that the figures can be reproduced. The Raspberry Pi 4 runs aarch64 Linux, but with an SD card it is not an S-CORE reference target. TODO DR004-27: repeat the measurements on the published baseline on an S-CORE reference target (aarch64 QNX and Linux) and replace the figures below.

.. list-table::
   :header-rows: 1
   :widths: 40 20 20 20

   * - Operation
     - Existing C++
     - ETAS C++
     - Factor
   * - Startup, regular (data exists)
     - 57 ms
     - 8 ms
     - 7x faster
   * - Startup, first (factory boot, structures created)
     - 0.05 ms
     - 40 ms
     - one-time cost
   * - ``flush()``, 0 of 7 values modified
     - 449 ms
     - 10 ms
     - 45x faster
   * - ``flush()``, 1 of 7 values modified
     - 531 ms
     - 13.2 ms
     - 40x faster
   * - ``flush()``, 7 of 7 values modified
     - 585 ms
     - 38 ms
     - 15x faster
   * - ``set_value()``, 100 medium values (64 KiB)
     - 695 ms
     - 4.8 ms
     - 145x faster
   * - ``get_value()``, 100 medium values (64 KiB)
     - 390 ms
     - 3.51 ms
     - 110x faster
   * - ``set_value()``, 100 small values
     - 19 µs
     - 51 µs
     - 2.7x slower
   * - ``get_value()``, 100 small values
     - 18 µs
     - 33 µs
     - 1.8x slower

The ETAS implementation is slower for in-memory access to small values (both in the microsecond range) and for the very first startup, and much faster wherever storage I/O or medium values are involved.

Corrections to the presentation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The following statements of the presentation are corrected or not taken over into this DR:

* The existing implementation uses Adler-32, not CRC32. Its write operation as a whole is not power-fail-safe, but for a more specific reason than the presentation states: each file is replaced atomically (temporary file, ``fdatasync``, ``rename``), but data and checksum are committed separately, and there is no automatic recovery (limitation 3).
* "Public API 100% S-CORE compatible": the ETAS public headers implement the snake_case API in namespace ``score::mw::per::kvs``. Upstream has since moved to ``score::kvs`` with a PascalCase API, and some methods are missing or still stubs; see "API & Storage Format Deltas" in :doc:`DR-004-arch/impact-analysis`.
* "Power fail safe: Yes" and "Copy on write" apply to metadata and small values unconditionally, and to medium and large values only with the write strategy ``kCopyOnWrite``. The current default ``kInPlace`` is not reset-resistant for those values; the write strategy is configurable (see "What and how", group A).
* Not taken over: the AUTOSAR R24-11 API (not part of this contribution); "values up to 2^64 - 1 bytes" (bounded by the configured storage); "no dependency on operating system or file system features" (the implementation requires POSIX, like the existing one); the lines-of-code comparison; the illustrative infographic on write amplification.

What and how: feature requirement coverage
------------------------------------------

The full per-requirement assessment of both C++ implementations against all 36 feature requirements, with evidence, is in "Feature requirement coverage" in :doc:`DR-004-arch/impact-analysis`. Summary (F = fulfilled, P = partially, N = not fulfilled; requirements valid from v1.5.0 or later are excluded):

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * -
     - Existing C++
     - ETAS C++
   * - Fulfilled / partially / not fulfilled (of 33)
     - 15 / 11 / 7
     - 17 / 9 / 7
   * - Better realization of the requirement (of 33; 9 equal)
     - 7
     - 17

The status counts show only whether a requirement is met, not how well. The second row compares the realization per requirement (column "Change" in the impact analysis): the ETAS implementation is better for 17 requirements, among them all requirements on data safety (reset resistance, atomicity, recovery, integrity, process protection) and on storage efficiency (write amplification, snapshots, cached access). The existing implementation is better for 7, which are default values, configuration attributes, tooling and the Rust API (group C); these are closed before the switch, except the Rust API, which remains provided by the existing Rust implementation. In the lists below, "X → Y" means: status of the existing implementation → status of the ETAS implementation; "X / Y" means the same order.

**A. Requirements the existing implementation does not or only partially cover, and how the ETAS implementation solves them:**

* :need:`feat_req__persistency__write_amplification` (N → F): only modified 4 KiB metadata blocks and changed values are written; LZ4 compression for large values; metadata-only snapshots.
* :need:`feat_req__persistency__reset_resistant`, :need:`feat_req__persistency__atomic_store`, :need:`feat_req__persistency__recovery_from_reset` (P → F): the A/B metadata commit with a header written last makes all metadata changes of a ``flush()`` atomic, and recovery is automatic. Medium and large values are covered when the configurable write strategy ``kCopyOnWrite`` is selected; with ``kInPlace`` (current default) the user trades reset resistance of these values for lower write amplification.
* :need:`feat_req__persistency__integrity_check` (P → F): CRC32C per metadata record (hardware-accelerated on x86_64 SSE4.2 and ARMv8), Murmur3-128 on file headers and on every medium and large value read; errors are reported as ``IntegrityCorrupted``. Corruption is localized to the affected key instead of making the whole instance unreadable.
* :need:`feat_req__persistency__multiple_app` (N → F): an exclusive POSIX record lock on the instance directory, plus an in-process registry, rejects a second opener with ``ResourceBusy``. The lock is advisory; protection against processes that bypass the library relies on OS access control, as for :need:`feat_req__persistency__access_control`.
* :need:`feat_req__persistency__async_api`, :need:`feat_req__persistency__async_completion` (N → P): initialization is asynchronous (deferred loading) with completion via ``init_finished(timeout)``. There is no asynchronous set, flush or snapshot API and no callback.
* :need:`feat_req__persistency__cached_access` (F → F, extended): cached, direct and deferred access instead of full caching only; this removes the late-availability limitation.
* Direct access (former requirement, N → F): the requirement was removed because the architecture of the existing implementation is not compatible with direct access, which the ETAS implementation supports.
* :need:`feat_req__persistency__support_datatype_value` (P → F): serialization of all standard library types is supported.
* :need:`feat_req__persistency__variant_management` (N → P): versioned model factory and format version in value files; versioned migration is not implemented yet.
* :need:`feat_req__persistency__support_datatype_keys` (P → P, improved): any byte string of 1 to 32 bytes is accepted, so UTF-8 keys work, instead of printable ASCII only.
* :need:`feat_req__persistency__snapshot_create`, :need:`feat_req__persistency__snapshot_restore` (P → P and F → F, improved): snapshots copy and restore only the 64-byte metadata per key and pin the referenced values, instead of copying and re-parsing all data; restore is committed atomically.
* :need:`feat_req__persistency__access_control` (P → P, improved): owner-only permissions by default (files 0600, directories 0700 instead of 0640 and 01750), verified by a QNX DAC/MAC security integration test.
* :need:`feat_req__persistency__bounded_execution` (P → P, improved): all internal data structures are statically bounded (keys, record blocks, snapshots, arena size), and waiting for deferred loading is limited by a timeout; the existing implementation has an unlimited storage quota by default.

**Advantages beyond the requirement status.** Some benefits are not visible in a fulfilled/not fulfilled rating:

* **Performance:** 7x faster regular startup, 15x to 45x faster ``flush()``, and more than 100x faster access to medium values (see "Measured effect").
* **Storage lifetime:** writes are limited to changed data, which directly reduces wear of eMMC/UFS flash compared with rewriting the complete file on every flush.
* **Early availability:** applications can read individual values before the complete storage is loaded, which shortens the startup path of the application, not only of the KVS.
* **Verification depth:** about 1,300 unit test cases (existing C++: about 250), crash-recovery tests that terminate the process at defined points during write operations, sanitizer runs (ASan, UBSan, LSan) in CI, and CI on Linux and QNX for x86_64 and aarch64.
* **Usability:** typed ``set_value<T>``/``get_value<T>`` for standard library types without intermediate ``KvsValue`` objects, while the ``KvsValue`` API remains available.

**B. Gaps in both implementations** (to be addressed independently of this DR):

* :need:`feat_req__persistency__dynamic_memory_alloc` (N / P): both allocate from the heap at runtime in their default build. The ETAS implementation reserves its central structures at initialization, has statically bounded data structures, and uses project-wide type aliases (``types/``) that switch all containers and strings at compile time from ``std`` to the ``score::cpp::pmr`` variants with a custom allocator. The default build still uses the ``std`` variants, and no memory resource that preallocates at initialization is provided yet; the corresponding ETAS component requirement is therefore marked invalid.
* :need:`feat_req__persistency__storage_backends` (N / N): one storage format each, no compile-time selection.
* :need:`feat_req__persistency__snapshot_create` (P / P): snapshot IDs are reusable slot indices, and no data layout version is stored in the snapshot.

**C. Gaps of the ETAS implementation that the existing implementation covers.** These must be closed before the C++ default switch (see "Readiness gates"):

1. Default values (:need:`feat_req__persistency__default_values`, :need:`feat_req__persistency__default_value_file`, :need:`feat_req__persistency__default_value_get`, :need:`feat_req__persistency__reset_to_default`): the storage layout provides a default-value file pair, but import and API are not implemented yet; ``get_default_value``, ``reset_key`` and ``has_default_value`` currently return an error. The current S-CORE concept compromises usability, because applications have to provide the default data explicitly. An improved solution shall be developed.
2. Configuration (:need:`feat_req__persistency__cfg`): "Need Defaults" and "Need Kvs" are ignored, "Snapshots max count" is fixed at 3, and "Storage size" (``max_storage``) is validated but not enforced. :need:`feat_req__persistency__cfg_priority` and :need:`feat_req__persistency__bounded_execution` are fulfilled or partially fulfilled but not yet traced by component requirements. The current S-CORE concept impairs performance, because the initialization has to be performed several times. A more efficient solution shall be developed.
3. Public API alignment with the current upstream API (``score::kvs``, PascalCase), including ``is_value_default``, ``remove_all_keys``, ``discard_pending_changes``, ``get_storage_file_size``, ``calculate_potential_size``, the stubs ``get_kvs_filename`` and ``get_hash_filename``, and the ``KvsDefaults`` parameter of ``need_defaults_flag``. The APIs are renamed as part of publishing the code.
4. :need:`feat_req__persistency__tooling`: no viewer/editor or default-value provisioning tool for the binary format yet; the existing Rust ``kvs_tool`` works only on the JSON format.
5. :need:`feat_req__persistency__cpp_rust`: the ETAS implementation is C++ only. This does not block the C++ switch because the existing Rust implementation is retained (decision 4).
6. Migration of persisted data: a migration tool that converts JSON instances of the existing implementation (data, defaults, snapshots) into the ETAS format, and detection of unconverted JSON data, so that existing data is not silently lost at the switch. Details: "Migration of persisted data" in :doc:`DR-004-arch/impact-analysis`.

Decision proposed
-----------------

1. Retain the existing C++ implementation as the only shipped C++ implementation for S-CORE v1.0.0; ETAS code is not part of the v1.0.0 release.
2. Publish the complete ETAS C++ KVS source code, including its tests, component requirements, architecture and detailed design, in January 2027 as the first step, before the FCP, in ``eclipse-score/persistency`` under ``score/kvs_etas`` (see "Code availability"). This code base is the reference for reviewing the claims of this DR and of the impact analysis.
3. Keep the C++ implementations side-by-side temporarily: the existing implementation remains under ``score/kvs``, the ETAS implementation under ``score/kvs_etas``, using distinct build targets. One build setting selects the C++ implementation, and the build prevents both implementations from being linked into one binary (see "Could the change be a potential common cause or cascading failure initiator?" in :doc:`DR-004-arch/impact-analysis`). The ETAS implementation is inactive by default and existing defaults are not silently changed.
4. Retain the existing Rust implementation in parallel. A Rust binding to the ETAS C++ backend may be provided as an additional, optional implementation; replacing the existing Rust implementation is out of scope of this DR and requires a separate decision and impact analysis.
5. Target the C++ default switch and retirement of the legacy C++ implementation for v1.1.0, conditional on the readiness gates (see "Readiness gates"). If the gates are not met, the legacy C++ implementation is retained and the switch is deferred. At the switch, the legacy C++ implementation is deleted and ``score/kvs_etas`` is renamed to ``score/kvs``.

The FEP establishes the integration approach and architectural boundaries. The published code (decision 2) makes the implementation, its design and its verification evidence available for review before the FCP. Follow-up changes to the published code (alignment with S-CORE baselibs versions, renaming, findings from review) are delivered in reviewable PRs. Publishing or changing the code under ``score/kvs_etas`` does not replace the existing implementation or change its default selection.

Code availability
-----------------

* Location: `eclipse-score/persistency/score/kvs_etas <https://github.com/eclipse-score/persistency/tree/main/score/kvs_etas>`_, published in January 2027. TODO DR004-20: add the commit or tag of the published baseline once available.
* Content: C++ sources, Bazel build files, unit tests, component tests, feature integration tests, component requirements, architecture and detailed design, and benchmarks used for the figures in "Context / Problem".
* Coexistence: ``score/kvs_etas`` uses its own Bazel package and build targets; it does not alter ``score/kvs`` or the targets its consumers use. The only change visible to consumers is the new ``lz4`` module in the dependency graph (see "Affected Consumers" in :doc:`DR-004-arch/impact-analysis`).
* Buildability: before publication, the ``score_baselibs`` version is aligned with ``eclipse-score/persistency``, so that the published code builds with public dependencies only.
* Copyright and license: Until this FEP has been accepted, the published code carries the ETAS GmbH copyright notice, so that the code can be reviewed before the contribution decision is taken. After FEP acceptance, ETAS re-licenses the code under Apache-2.0 with the standard Eclipse Foundation contributor header, and it is renamed to ``score/kvs`` with the C++ default switch (decision 5). The license transition is part of the readiness gates and of the Eclipse IP due diligence (see "License impact" in :doc:`DR-004-arch/impact-analysis`).

Rust-binding planning, FFI build dependencies, Rust consumer impact and design/verification follow-up are tracked in `eclipse-score/persistency#772 <https://github.com/eclipse-score/persistency/issues/772>`_. The existing Rust implementation, its tests and consumers remain unchanged by this DR.

Backwards Compatibility
-----------------------

API compatibility is the goal; expected non-API changes and transition requirements are described in :doc:`DR-004-arch/impact-analysis` under "API & Storage Format Deltas" and "Potential Impact on the platform".

Alternatives Considered
-----------------------

The proposed approach is a complete replacement of the existing C++ implementation in two steps:

1. Publish the ETAS C++ KVS under ``score/kvs_etas`` next to the existing ``score/kvs`` (decision 2) for review and side-by-side comparison.
2. After FEP acceptance and once the readiness gates are met, rename ``score/kvs_etas`` to ``score/kvs`` and delete the existing C++ implementation (decision 5).

The following alternatives were considered and rejected:

* **Port selected ETAS improvements into the existing implementation.** Rejected. The main gaps of the existing implementation follow from its basic design, a single JSON document that is fully loaded into an in-memory map and fully rewritten on every flush:

  * **Write amplification** (:need:`feat_req__persistency__write_amplification`) requires per-key records, dirty tracking, block-wise commit and size-tiered value storage. That means a new on-disk format, a new commit protocol and a new recovery logic, which is the core of the ETAS implementation.
  * **Performance** (startup, flush, medium values; see "Measured effect") follows from the same storage layout and the on-demand and deferred access built on it. It cannot be reached by optimizing the JSON serialization.
  * **User experience (API):** the typed ``set_value<T>`` and ``get_value<T>`` API depends on the ETAS serialization framework, which is tied to its binary format.

  Porting these parts would mean rewriting the core of ``score/kvs`` step by step. The result would be a second, unproven implementation of the same concepts, with several intermediate on-disk formats and migrations for consumers instead of one. The parts in which the existing implementation is ahead (default values, configuration attributes, tooling; "What and how", group C) are much smaller, so they are added to the ETAS implementation instead (readiness gates).
* **Keep both C++ implementations permanently as selectable alternatives.** Rejected: it doubles maintenance, verification and safety evidence for the same feature requirements, and consumers would have to choose between two implementations with different on-disk formats. Coexistence is limited to the transition period (decision 3).
* **Replace in a single step without coexistence.** Rejected: no side-by-side comparison with the existing FIT, and no fallback if the readiness gates are not met by v1.1.0.
* **Integrate bottom-up in component batches instead of publishing the complete code.** Rejected: reviewers could not assess the claims of this DR against the complete implementation before the FCP. Follow-up changes to the published code are still delivered in reviewable PRs.
* **Replace the Rust implementation as well.** Out of scope of this DR: the ETAS implementation is C++ only. A Rust binding and any consolidation of the Rust implementation require a separate decision (decision 4).

Rationale
---------

* **One C++ implementation.** The goal is a single C++ KVS in S-CORE. Coexistence under ``score/kvs_etas`` is temporary and serves review and comparison only.
* **Replacement instead of porting.** Write amplification, performance and API usability require a different storage design. The ETAS implementation provides that design today, with tests, component requirements and detailed design that can be reviewed in the published code. The remaining gaps of the ETAS implementation are smaller and well-defined (group C).
* **Code before decision.** Publishing first lets reviewers check every claim of this DR against code, tests and benchmarks before the FCP.
* **Gated switch.** The rename and the deletion of the existing implementation happen only when the readiness gates are met. Until then, ``score/kvs`` remains the default and consumers are not affected.
* **Limits of the evidence.** Production use of the ETAS implementation outside S-CORE does not by itself establish S-CORE compliance or ASIL_B suitability; both are demonstrated with S-CORE work products (see the safety chapter of :doc:`DR-004-arch/impact-analysis`).

Consequences
------------

* **After the switch:** ``score/kvs`` contains the former ETAS implementation. The existing C++ sources, their tests and their C++-specific documentation (component requirements, architecture, detailed design, DFA, FMEA) are deleted. The ETAS work products take their place, and traceability to the feature requirements is re-established.
* **Consumers:** C++ consumers keep using the ``score/kvs`` targets. Remaining API deltas are closed before the switch (gap C3). Persisted data changes from JSON to the binary format, so data written by the existing implementation is converted by the migration tool (gap C6), or reset where a consumer explicitly accepts this, as described in "Migration of persisted data" in :doc:`DR-004-arch/impact-analysis`.
* **Rust:** the existing Rust implementation remains and keeps its JSON format. C++ and Rust instances can then no longer share persisted data, and the Rust ``kvs_tool`` no longer applies to C++ storage until a tool for the binary format exists (gap C4).
* **Verification:** the shared FIT run against both C++ implementations during coexistence and against the ETAS implementation only after the switch.
* **Maintenance:** ETAS contributors maintain the implementation within the Persistency Feature Team.
* **Fallback:** if the readiness gates are not met for v1.1.0, the existing implementation stays the default and the switch is deferred; ``score/kvs_etas`` is not removed by this.
* **Tracking:** coordination, delivery sub-issues and lifecycle status are tracked in `eclipse-score/score#3513 <https://github.com/eclipse-score/score/issues/3513>`_.

Readiness gates
---------------

Before FCP: the ETAS C++ KVS is published under ``score/kvs_etas`` (decision 2, "Code availability") and referenced in the impact analysis; the requirement coverage in "What and how" can be checked against the published code and tests. Rust-binding design may mature through later reviewed work; decisions needed to assess the proposal cannot be deferred as implementation details. Review and Feature Team planning are tracked in GitHub.

TODO DR004-19: before the C++ default switch and removal of the legacy C++ implementation (targeted for v1.1.0), complete the re-licensing to Apache-2.0 and the Eclipse IP review, close the gaps C1 to C4 and C6 listed under "What and how", provide the security and safety analyses, rename ``score/kvs_etas`` to ``score/kvs``, merge required documentation and FIT; demonstrate accepted contracts or approved migrations; obtain assurance/integration/release dispositions; verify data-safe rollback or explicitly agree downgrade restrictions. Material deviations from the accepted design require a follow-up FEP.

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
