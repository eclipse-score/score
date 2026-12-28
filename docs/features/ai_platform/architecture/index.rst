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

AI Platform Architecture
########################

.. document:: AI Platform Architecture
   :id: doc__ai_platform_architecture
   :status: draft
   :version: 2
   :safety: ASIL_B
   :security: YES
   :realizes: wp__feature_arch[version==1]

AI Platform Feature
===================

.. feat:: AI-Platform
   :id: feat__ai_platform
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 2

   Governed, mixed-criticality AI platform for S-CORE. It provides inference as a platform
   service with a static ASIL B SAFETY profile on QNX and QM profiles on Linux (outlook: Android).
   It covers model identity and integrity, admission and resource budgets, health
   supervision, and zero-trust handling of AI-proposed vehicle actions.


Static View: AI Platform Module Cluster
=======================================

The cluster has nine platform-owned services. Everything else is reused from S-CORE.

.. uml::

   @startuml
   skinparam shadowing false
   skinparam defaultFontSize 11
   skinparam componentStyle rectangle

   package "QNX safety partition (≤ ASIL B)" #e3f1ef {
     component "Safety Inference Service" as SIS
     component "Model Manager" as MM
     component "Resource Arbiter" as RA
     component "AI Safety Monitor\n(plausibility, ODD)" as MONQ
     component "AAL backend adapter\n(SAFETY)" as AALS
   }
   package "Linux / Android QM" #eef2fb {
     component "QM Inference Service" as QIS
     component "GenAI extension\n+ tool gateway" as GEN
     component "Audit & Compliance Logger" as AUD
     component "AAL backend adapter\n(QM)" as AALQ
   }
   package "Safety island / external MCU" #fbe9e7 {
     component "AI Safety Monitor\n(timing, heartbeat, KAT)" as MONI
   }
   package "TEE" {
     component "Integrity service" as INT
   }
   package "Reused S-CORE" {
     component "mw::com / LoLa" as COM
     component "FEO · lifecycle · health" as FEO
     component "mw::log · update · crypto · time" as LOG
   }

   SIS --> RA : admission_if
   QIS --> RA : admission_if
   SIS --> AALS : backend_if
   QIS --> AALQ : backend_if
   SIS --> MONI : health_if (E2E job record)
   SIS --> MONQ
   MM --> INT : integrity_if
   SIS --> MM : model_mgmt_if
   GEN --> QIS : inference_if
   GEN ..> COM : tool_gateway_if (proposal only)
   SIS --> COM
   SIS --> FEO
   AUD --> LOG
   @enduml

.. list-table::
   :header-rows: 1
   :widths: 20 34 26 20

   * - Module
     - Responsibility
     - Key interface / output
     - Host · integrity
   * - Safety Inference Service
     - Static ASIL-scoped sessions, fixed pools, released target binaries
     - load · invoke → result + health + E2E
     - QNX · ≤ B
   * - QM Inference Service
     - Comfort and GenAI workloads under quotas; restartable
     - Same API, flexible backend
     - Linux / Android · QM
   * - Model Manager
     - Identity, signature, compatibility, evidence gate, A/B slots, golden cache
     - install · activate · revert · query identity
     - QNX · ≤ B
   * - Accelerator Abstraction Layer (AAL)
     - Vendor-neutral backend contract; vendor SDKs only behind it
     - Capabilities: ops, dtypes, partitions, chunk bound, timeout, reset time
     - Per profile
   * - Resource Arbiter
     - Admission, priority classes, NPU / CPU / bandwidth / memory budgets, thermal state
     - SAFETY · COMFORT · BEST_EFFORT; reject if bound unknown
     - QNX · ≤ B
   * - AI Safety Monitor (split)
     - Island: timing, heartbeat, KAT result. QNX: plausibility, ODD, cross-check
     - Health state + reason + data age
     - Island (per SoC manual) · QNX ≤ B
   * - GenAI extension
     - LLM serving, KV-cache cap, signed RAG, tool gateway (decision point)
     - Proposal → target ECU (never a command)
     - Linux · QM
   * - Integrity service
     - Signature verification, read-only mapping, periodic attestation
     - Attestation quote → audit / backend
     - TEE + QNX
   * - Audit & Compliance Logger
     - Hash-chained model, health, tool and OTA events; retention classes
     - Tamper-evident event stream
     - QM storage


Logical Interfaces
==================

Inference Interface
-------------------

The inference interface is the application-facing entry point of the AI Platform.
It is intentionally narrow: it exposes the common denominator of the supported backends and omits vendor-specific
options, accelerator selection and memory placement, which remain platform-internal.

.. logic_arc_int:: Inference Interface
   :id: logic_arc_int__ai_platform__inference_if
   :included_by: feat__ai_platform
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 2
   :fulfils: feat_req__ai_platform__workloads_execution[version==2], feat_req__ai_platform__qnx_linux_support[version==2], feat_req__ai_platform__zero_copy_pipeline[version==1], feat_req__ai_platform__safety_backends[version==2], feat_req__ai_platform__static_backend[version==2], feat_req__ai_platform__embedded_efficiency[version==2], feat_req__ai_platform__result_health_status[version==1], feat_req__ai_platform__integrity_allocation[version==1]

   Session-based inference service, offered with the same logical API by the Safety
   Inference Service (SAFETY profile) and the QM Inference Service (QM profiles).

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_interface(need(), needs) }}

.. logic_arc_int_op:: load
   :id: logic_arc_int_op__ai_platform__load
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 2
   :included_by: logic_arc_int__ai_platform__inference_if

   Resolves a model by identity and version constraint, opens a session with the given
   session configuration and returns a session handle. Backend and WCET are taken from the
   signed model manifest. Admission is requested from the Resource Arbiter. In the SAFETY
   profile the call fails if the allocation is above ASIL B, the backend is not statically
   bound, or the artifact needs a CPU fallback.
   Input and output descriptors are fixed once the model is loaded.

.. logic_arc_int_op:: describe
   :id: logic_arc_int_op__ai_platform__describe
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 2
   :included_by: logic_arc_int__ai_platform__inference_if

   Returns the input and output descriptors (name, data type, shape and layout), the
   executed model identity (artifact hash), the declared WCET and the backend of an open
   session.

.. logic_arc_int_op:: invoke
   :id: logic_arc_int_op__ai_platform__invoke
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 2
   :included_by: logic_arc_int__ai_platform__inference_if

   Executes one inference on a pre-allocated input slot and returns an InferenceResult:
   output tensor reference (read-only LoLa view), health state (OK, DEGRADED, INVALID,
   LOST), reason code, sensor capture time, data age, executed model identity and E2E
   header. Deadline and data age are supervised on the local monotonic clock. Exceeding the
   deadline is reported as INVALID instead of blocking the caller indefinitely.

.. logic_arc_int_op:: invoke_async
   :id: logic_arc_int_op__ai_platform__invoke_async
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 2
   :included_by: logic_arc_int__ai_platform__inference_if

   Asynchronous variant of invoke. Completion is interrupt-driven (no polling), and the
   result carries the same status fields as invoke.

.. logic_arc_int_op:: cancel
   :id: logic_arc_int_op__ai_platform__cancel
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 2
   :included_by: logic_arc_int__ai_platform__inference_if

   Cancels a pending inference. Cancellation is a state transition, not an early return.
   All buffers and accelerator resources are released through RAII ownership.

.. logic_arc_int_op:: unload
   :id: logic_arc_int_op__ai_platform__unload
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 2
   :included_by: logic_arc_int__ai_platform__inference_if

   Closes a session and returns its budget to the Resource Arbiter. In the SAFETY profile
   pools stay allocated, so that no fragmentation occurs during operation.

Model Management Interface
--------------------------

.. logic_arc_int:: Model Management Interface
   :id: logic_arc_int__ai_platform__model_mgmt_if
   :included_by: feat__ai_platform
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1
   :fulfils: feat_req__ai_platform__static_backend[version==2], feat_req__ai_platform__model_verification[version==2], feat_req__ai_platform__model_lifecycle[version==2], feat_req__ai_platform__evidence_gate[version==1]

   Lifecycle of signed model packages: installation into A/B slots, activation, revert and
   identity queries. Provided by the Model Manager.

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_interface(need(), needs) }}

.. logic_arc_int_op:: install
   :id: logic_arc_int_op__ai_platform__install
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__model_mgmt_if

   Installs a model package received through UN R156 SUMS into the inactive slot. The
   package is rejected if the signature, target compatibility, minimum security version,
   CPU-fallback check or evidence blocks (ODD, dataset, KPI, target validation for the
   exact artifact hash) fail.

.. logic_arc_int_op:: activate
   :id: logic_arc_int_op__ai_platform__activate
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__model_mgmt_if

   Activates an installed, safety-released slot after a load canary that rejects any
   exceedance of the declared WCET.

.. logic_arc_int_op:: revert
   :id: logic_arc_int_op__ai_platform__revert
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__model_mgmt_if

   Reverts to the other safety-released slot only after the function has reached its safe
   state. A remote request is accepted only if it is OEM-PKI signed, scoped, fresh and
   anti-rollback checked. Local safety triggers need no remote authentication.

.. logic_arc_int_op:: query_identity
   :id: logic_arc_int_op__ai_platform__query_identity
   :security: NO
   :safety: QM
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__model_mgmt_if

   Returns the executed model identity, artifact hash, active slot and RXSWIN impact for
   diagnostics (UDS) and audit.

Resource Admission Interface
----------------------------

.. logic_arc_int:: Resource Admission Interface
   :id: logic_arc_int__ai_platform__admission_if
   :included_by: feat__ai_platform
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1
   :fulfils: feat_req__ai_platform__accelerator_ffi[version==1], feat_req__ai_platform__agent_execution[version==2], feat_req__ai_platform__genai_serving[version==1]

   Admission control and budgets for NPU, CPU, memory and DRAM bandwidth per priority class
   (SAFETY, COMFORT, BEST_EFFORT), including thermal state. Provided by the Resource Arbiter.

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_interface(need(), needs) }}

.. logic_arc_int_op:: request_budget
   :id: logic_arc_int_op__ai_platform__request_budget
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__admission_if

   Requests admission for a declared budget and priority class. A SAFETY request is
   rejected if its blocking bound is unknown or if the reservation does not fit at the
   thermally throttled clock.

.. logic_arc_int_op:: release_budget
   :id: logic_arc_int_op__ai_platform__release_budget
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__admission_if

   Returns a previously granted budget.

.. logic_arc_int_op:: thermal_state
   :id: logic_arc_int_op__ai_platform__thermal_state
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__admission_if

   Publishes the thermal state (NOMINAL, ELEVATED, CRITICAL, ENVELOPE EXIT) within 100 ms
   (PROP) and triggers the corresponding load shedding or switch to a degraded profile.

.. logic_arc_int_op:: pause_class
   :id: logic_arc_int_op__ai_platform__pause_class
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__admission_if

   Pauses or resumes a QM priority class, for example LLM decode, when ADAS or thermal
   demand requires capacity.

Health and Supervision Interface
--------------------------------

.. logic_arc_int:: Health and Supervision Interface
   :id: logic_arc_int__ai_platform__health_if
   :included_by: feat__ai_platform
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1
   :fulfils: feat_req__ai_platform__result_health_status[version==1], feat_req__ai_platform__integrity_allocation[version==1], feat_req__ai_platform__deadline_supervision[version==1], feat_req__ai_platform__independent_monitor[version==1], feat_req__ai_platform__hw_fault_diagnostics[version==1], feat_req__ai_platform__odd_monitoring[version==1], feat_req__ai_platform__observability[version==2]

   Health reporting from the AI path to a supervisor independent of it (safety island or
   external safety MCU), and health publication to function mode managers. Provided by the
   AI Safety Monitor.

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_interface(need(), needs) }}

.. logic_arc_int_op:: report_job
   :id: logic_arc_int_op__ai_platform__report_job
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__health_if

   Writes one E2E-protected record per job (session, sequence, deadline result, data age,
   KAT status, state) to the supervisor over the mailbox doorbell and shared-SRAM ring.

.. logic_arc_int_op:: watch_health
   :id: logic_arc_int_op__ai_platform__watch_health
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__health_if

   Lets a function mode manager receive the health state and reason code of a session
   within the platform FRTI.

.. logic_arc_int_op:: raise_degrade
   :id: logic_arc_int_op__ai_platform__raise_degrade
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__health_if

   Raised by the supervisor towards the mode manager / safety MCU when a deadline,
   heartbeat, data-age or KAT violation is detected (FRTI ≤ 10 ms, PROP).

Backend Capability Interface
----------------------------

.. logic_arc_int:: Backend Capability Interface
   :id: logic_arc_int__ai_platform__backend_if
   :included_by: feat__ai_platform
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1
   :fulfils: feat_req__ai_platform__qnx_linux_support[version==2], feat_req__ai_platform__safety_backends[version==2], feat_req__ai_platform__embedded_efficiency[version==2], feat_req__ai_platform__accelerator_ffi[version==1], feat_req__ai_platform__hw_fault_diagnostics[version==1], feat_req__ai_platform__trust_domains[version==1]

   Vendor-neutral contract of the Accelerator Abstraction Layer. Vendor SDKs (for example
   TensorRT, QNN, TIDL) are reachable only behind it.

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_interface(need(), needs) }}

.. logic_arc_int_op:: capabilities
   :id: logic_arc_int_op__ai_platform__capabilities
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__backend_if

   Declares supported operators and data types, partitioning / hardware-context support,
   maximum non-preemptible chunk, timeout and context-reset time.

.. logic_arc_int_op:: prepare
   :id: logic_arc_int_op__ai_platform__prepare
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__backend_if

   Binds a verified, read-only mapped context binary to a backend context and its
   pre-allocated buffers.

.. logic_arc_int_op:: execute
   :id: logic_arc_int_op__ai_platform__execute
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__backend_if

   Submits a job at its priority class with interrupt-driven completion. A job watchdog at
   2 × declared WCET (PROP) supervises it.

.. logic_arc_int_op:: reset_context
   :id: logic_arc_int_op__ai_platform__reset_context
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__backend_if

   Aborts a job and resets the accelerator context within the declared and measured reset
   time.

.. logic_arc_int_op:: run_kat
   :id: logic_arc_int_op__ai_platform__run_kat
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__backend_if

   Runs the known-answer test on a given safety-used accelerator context and returns the
   result for the job record.

Integrity Interface
-------------------

.. logic_arc_int:: Integrity Interface
   :id: logic_arc_int__ai_platform__integrity_if
   :included_by: feat__ai_platform
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1
   :fulfils: feat_req__ai_platform__model_verification[version==2]

   Verification, protected decryption, read-only mapping and attestation of model
   artifacts. Provided by the integrity service (TEE + QNX).

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_interface(need(), needs) }}

.. logic_arc_int_op:: verify_package
   :id: logic_arc_int_op__ai_platform__verify_package
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__integrity_if

   Verifies the package signature, target compatibility and minimum security version.

.. logic_arc_int_op:: map_readonly
   :id: logic_arc_int_op__ai_platform__map_readonly
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__integrity_if

   Decrypts the artifact into memory that no QM partition maps and maps it read-only for
   the accelerator (stage-2 + SMMU).

.. logic_arc_int_op:: attest
   :id: logic_arc_int_op__ai_platform__attest
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__integrity_if

   Computes the artifact hash at load and periodically (interval PROP) and returns a
   TEE-signed quote. A mismatch sets the session to LOST and raises a security event.

Tool Gateway Interface
----------------------

.. logic_arc_int:: Tool Gateway Interface
   :id: logic_arc_int__ai_platform__tool_gateway_if
   :included_by: feat__ai_platform
   :security: YES
   :safety: QM
   :status: valid
   :version: 1
   :fulfils: feat_req__ai_platform__agentic_actuation[version==1]

   Policy decision point for AI-proposed vehicle actions. The enforcement point is the
   receiving ECU. Used by the GenAI extension (see :doc:`../gen_ai/index`). The gateway is
   an additional QM check. It does not replace the Action Validator required by
   :need:`feat_req__gen_ai__validator`.

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_interface(need(), needs) }}

.. logic_arc_int_op:: propose_action
   :id: logic_arc_int_op__ai_platform__propose_action
   :security: YES
   :safety: QM
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__tool_gateway_if

   Submits a tool call with its origin label (USER or UNTRUSTED), verb class and
   parameters. Only USER-origin proposals of verb class 0–2 can create state-changing
   calls. Verb class 3 (driving-relevant) is not exposed.

.. logic_arc_int_op:: get_decision
   :id: logic_arc_int_op__ai_platform__get_decision
   :security: YES
   :safety: QM
   :status: valid
   :version: 1
   :included_by: logic_arc_int__ai_platform__tool_gateway_if

   Returns the gateway decision (forwarded, denied with reason, rate-limited, circuit
   breaker open) and the target ECU feedback. Allowed and denied decisions are both
   logged.


Dynamic View: Life of a Safety Inference
========================================

Camera to function decision: every step is bounded, supervised and reported. Timings are
proposals (PROP) and must be measured on target.

.. uml::

   @startuml
   skinparam shadowing false
   skinparam defaultFontSize 11
   participant "Camera / ISP" as CAM
   participant "ADAS app" as APP
   participant "Safety Inference Svc" as SIS
   participant "Resource Arbiter" as RA
   participant "Runtime + NPU" as NPU
   participant "Safety island" as ISL
   participant "Function / mode mgr" as MM

   APP -> SIS : load(model, alloc B(D), period 33 ms, deadline 30 ms)
   SIS -> RA : request_budget: WCET ≤ bound? slot free?
   RA --> SIS : granted SAFETY
   SIS -> NPU : prepare: map verified context binary read-only
   loop every frame (30 fps)
     CAM -> SIS : slot ready (seq, t_sensor)
     APP -> SIS : invoke(slot) · data-age check
     SIS -> NPU : execute @SAFETY · watchdog 2 × WCET
     NPU --> SIS : done ≈ 8 ms (target-measured)
     SIS -> ISL : report_job (heartbeat, deadline result, E2E)
     SIS --> APP : Result{state, reason, age, executed, E2E}
     APP -> MM : publish only if OK / DEGRADED
     ISL -> MM : raise_degrade on violation (≤ 10 ms)
   end
   @enduml


Interface Sketch
================

.. note::

   Illustrative only. The normative contract is the logical interface definition above.

.. code-block:: cpp

   namespace score::ai {

   struct SessionConfig {
     ModelId       model;       // model identity
     VersionConstraint version; // resolved by the platform
     ItemIntegrity item_goal;   // QM | ASIL_A .. ASIL_D (safety goal ASIL)
     Allocation    allocation;  // QM, A, B, A(C), B(C), A(D), B(D); HPC SAFETY accepts <= B
     ChannelRole   role;        // NOMINAL | INDEP_CHECK
     Duration      period;      // e.g. 33 ms
     Duration      deadline;    // e.g. 30 ms, local monotonic clock
     PoolId        buffers;     // pre-allocated, safety-owned
   };

   enum class Health { OK, DEGRADED, INVALID, LOST };

   struct InferenceResult {
     TensorRef  outputs;        // LoLa shm, read-only view
     Health     state;          // consumers must act on it
     ReasonCode reason;         // DEADLINE, STALE, OOD, KAT, E2E, ATTEST, ...
     Timestamp  t_sensor;       // gPTP capture time
     Duration   data_age;       // local monotonic at publish
     ModelInstance executed;    // version and artifact hash actually run
     E2EHeader  e2e;            // CRC, counter, data ID
   };

   class Session {
    public:
     static Result<Session> Load(const SessionConfig&);   // admission by Resource Arbiter
     ModelDescription Describe() const;
     Result<InferenceResult> Invoke(BufferSlot input);
     Future<InferenceResult> InvokeAsync(BufferSlot input);
     void Cancel();                                        // cancellation is a state, RAII-safe
     void Unload();
   };

   }  // namespace score::ai

Properties implied by this interface:

- **Identity instead of paths**: applications reference a model by identity and version constraint, so model artifacts
  can be updated, signed and rolled back without changing the application.
- **Fixed shapes after load**: descriptors are known after loading, which allows buffer allocation and timing analysis
  before the first execution.
- **Explicit deadlines**: every session carries a deadline, so a missed deadline is a defined, reportable error.
- **Buffer handles instead of pointers**: data may stay in accelerator memory, which keeps zero-copy paths possible
  without exposing the memory model to the application.
- **No backend in the signature**: the selected runtime (e.g. ONNX Runtime, TensorRT, QNN) is a deployment decision and
  does not appear in application code.
- **Status with every result**: health state, data age and executed model identity are part of the result, so that a
  consumer cannot mistake an outdated or implausible tensor for a valid one.
