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

.. _ai_platform_requirements:

AI Platform Requirements
########################

.. document:: AI Platform Requirements
   :id: doc__ai_platform_requirements
   :status: draft
   :version: 2
   :safety: ASIL_B
   :security: YES
   :realizes: wp__requirements_feat[version==1]
   :tags: ai-platform

Numeric values in the notes are proposed defaults. The series project confirms them through HARA, TARA, FMEDA and
measurement on the target. Obligations of the integrator are stated as assumptions of use in :doc:`aou_req`.


.. feat_req:: ML Execution
   :id: feat_req__ai_platform__workloads_execution
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__ai__ml_workloads[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 2
   :valid_from: v2.0.0

   The platform shall support the execution of traditional ML models on embedded automotive hardware through a central,
   session-based inference service, so that applications do not embed their own inference runtimes.

.. feat_req:: ASIL-B ML Inference
   :id: feat_req__ai_platform__safety_backends
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__ai__safety_support[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 2
   :valid_from: v2.0.0

   The platform shall support deployment of safety-certified inference backends and abstraction layers for ASIL-B use cases
   in a SAFETY profile that executes only released, precompiled model artifacts.

   Note: The SAFETY profile runs in the QNX safety partition and covers allocations up to ASIL B, including B(C) and B(D).

.. feat_req:: Efficient Embedded Runtime
   :id: feat_req__ai_platform__embedded_efficiency
   :reqtype: Non-Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__performance__runtime_efficiency[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 2
   :valid_from: v2.0.0

   The platform shall bound runtime and memory usage of AI workloads to the constraints of automotive edge hardware:

   * SAFETY profile: all buffers, pools and worker threads are allocated at initialization, no dynamic memory is allocated
     during operation, and accelerator completion is signaled without busy-waiting.
   * QM profiles: CPU and memory usage stay within configured quotas.

.. feat_req:: Cross-OS Portability
   :id: feat_req__ai_platform__qnx_linux_support
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__portability__posix[version==1], stkh_req__compatibility__qnx[version==1], stkh_req__compatibility__linux[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 2
   :valid_from: v2.0.0

   The platform shall support portable AI components that run on both QNX (ASIL-B) and Linux environments by offering the
   same logical inference interface in all runtime profiles and by restricting access to vendor SDKs to the backend
   capability interface.

.. feat_req:: Verified Model Execution
   :id: feat_req__ai_platform__model_verification
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :derived_from: stkh_req__ai__model_integrity[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 2
   :valid_from: v2.0.0

   The platform shall protect the integrity of model artifacts by the following measures:

   * cryptographic signature, target compatibility and minimum security version are verified before execution,
   * model loading is restricted to trusted paths,
   * model artifacts of the SAFETY profile are mapped read-only for the accelerator and are not mapped by any QM partition,
   * model artifacts are attested at load and periodically during operation,
   * execution is prevented or terminated and a security event is raised if verification or attestation fails.

.. feat_req:: Static Backend Selection
   :id: feat_req__ai_platform__static_backend
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__ai__predictable_execution[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 2
   :valid_from: v2.0.0

   The platform shall select the inference backend of each SAFETY session statically at build time and reject, at
   installation and at load, any SAFETY model artifact that requires a CPU fallback, to ensure deterministic runtime behavior.

.. feat_req:: AI Agent Resource Budgets
   :id: feat_req__ai_platform__agent_execution
   :reqtype: Non-Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__ai__ml_workloads[version==1], stkh_req__performance__qos[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 2
   :valid_from: v2.0.0

   The platform shall schedule AI workloads via the existing execution management mechanisms with configurable resource
   budgets per criticality domain:

   * a workload is admitted only if its declared accelerator, CPU, memory and bandwidth budget fits,
   * a SAFETY session is rejected if its blocking bound is unknown,
   * the safety reservation is sized for the thermally throttled clock,
   * QM workloads are reduced before safety-related workloads when the thermal state rises.

.. feat_req:: Model Artifact Lifecycle Management
   :id: feat_req__ai_platform__model_lifecycle
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :derived_from: stkh_req__ai__model_lifecycle[version==1], stkh_req__security__secure_software_update[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 2
   :valid_from: v2.0.0

   The platform shall manage AI model artifacts as signed packages with unique version identification and shall support update
   and rollback of model artifacts independently of the application software:

   * the package manifest binds model identity, artifact hash, toolchain and runtime versions, timing and evidence references,
   * a safety-related model is reverted only to a safety-released version and only after the function has reached its safe state.

.. feat_req:: AI Workload Metrics
   :id: feat_req__ai_platform__observability
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__observability__ai_workloads[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 2
   :valid_from: v2.0.0

   The platform shall report the following data of AI workloads per model and backend via the existing logging and tracing
   mechanisms:

   * inference latency, memory consumption and inference errors,
   * CPU-fallback count, executed model identity and health reason codes,
   * self-test and attestation events and tool-call decisions, protected against undetected modification.

.. feat_req:: Inference Result Health State
   :id: feat_req__ai_platform__result_health_status
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__ai__safety_support[version==1], stkh_req__safety__error_reporting[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The platform shall provide with every inference result a health state (OK, DEGRADED, INVALID, LOST), a reason code, the
   sensor capture time, the data age, the identity of the executed model and end-to-end protection data.

.. feat_req:: Integrity Allocation per Session
   :id: feat_req__ai_platform__integrity_allocation
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__ai__safety_support[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The platform shall reject a session whose allocated integrity exceeds ASIL B.

   Note: Each session declares the ASIL of its safety goal and its allocated integrity. Items above ASIL B are supported by
   decomposition with an independent element, see :need:`aou_req__ai_platform__decomposition`.

.. feat_req:: Deadline and Data-Age Supervision
   :id: feat_req__ai_platform__deadline_supervision
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__ai__predictable_execution[version==1], stkh_req__safety__health_management[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The platform shall supervise the deadline and the input data age of each SAFETY inference on a local monotonic clock, mark
   the result as INVALID within the configured fault detection time if a limit is exceeded, and escalate to LOST if the
   violation persists.

   Note: Proposed fault detection time: at most 35 ms for an FTTI of 100 ms.

.. feat_req:: Supervision Independent of the AI Path
   :id: feat_req__ai_platform__independent_monitor
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__safety__external_supervision[version==1], stkh_req__ai__safety_support[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The platform shall report heartbeat, deadline result, data age and self-test status of each SAFETY inference over an
   end-to-end protected interface to a supervisor that does not run on the supervised accelerator.

.. feat_req:: Accelerator Freedom from Interference
   :id: feat_req__ai_platform__accelerator_ffi
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__ai__predictable_execution[version==1], stkh_req__safety__shared_resource_protection[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The platform shall bound the interference of QM workloads on SAFETY inferences that share an accelerator or memory:

   * accelerator: by spatial partitioning, by a declared maximum non-preemptible chunk, or by exclusive SAFETY time windows,
   * memory bandwidth: by hardware regulation per master class,
   * overrun: by aborting a job that exceeds its configured execution limit and resetting its accelerator context.

   Note: Proposed execution limit: twice the declared WCET.

.. feat_req:: Random Hardware Fault Diagnostics
   :id: feat_req__ai_platform__hw_fault_diagnostics
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__safety__hw_self_test[version==1], stkh_req__safety__mem_error_correction[version==1], stkh_req__safety__dma_protection[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The platform shall detect random hardware faults of the accelerator path that affect SAFETY inferences by known-answer
   tests of every accelerator context in use, by cyclic integrity checks of the model weights, and by restricting accelerator
   DMA to permitted memory regions.

   Note: Proposed test interval: at most 1 s with at most 2 % of the accelerator time.

.. feat_req:: Isolation of QM Accelerator Clients
   :id: feat_req__ai_platform__trust_domains
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :derived_from: stkh_req__security__mandatory_access_control[version==1], stkh_req__safety__memory_protection[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The platform shall restrict accelerator access of QM partitions to a separate hardware context or to a proxy that validates
   requests and enforces quotas, without any request path into the safety partition.

.. feat_req:: Cybersecurity Assurance Declaration
   :id: feat_req__ai_platform__cal_assurance
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__security__cal_2_support[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The platform shall declare for each AI platform component the maximum cybersecurity assurance level (CAL) that its
   verification evidence supports.

   Note: The S-CORE stakeholder requirements cover CAL 2. Cybersecurity goals with a higher CAL need additional evidence of
   the series project, see :need:`aou_req__ai_platform__required_cal`.

.. feat_req:: Model Evidence Gate
   :id: feat_req__ai_platform__evidence_gate
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__ai__model_lifecycle[version==1], stkh_req__ai__safety_support[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The platform shall reject the installation of a safety-related model package that lacks ODD, dataset, KPI or
   target-validation evidence for the exact artifact hash.

.. feat_req:: Runtime ODD and OOD Monitoring
   :id: feat_req__ai_platform__odd_monitoring
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__ai__safety_support[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The platform shall monitor the ODD conditions given in the model manifest, the out-of-distribution score and the input
   quality of SAFETY inferences and report persistent deviations as DEGRADED or INVALID with a reason code.

.. feat_req:: Zero-Copy Data Exchange
   :id: feat_req__ai_platform__zero_copy_pipeline
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :derived_from: stkh_req__communication__zero_copy[version==1], stkh_req__safety__memory_protection[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The platform shall exchange tensors between partitions via shared memory without write access of QM partitions to
   safety-owned buffers:

   * safety to QM: static read-only mapping created at initialization,
   * QM to safety: copy into a safety-owned buffer, followed by validation.

.. feat_req:: Governed Tool Calls
   :id: feat_req__ai_platform__agentic_actuation
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__ai__vehicle_integration[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The platform shall treat AI-generated tool calls as proposals and forward a state-changing proposal only if it originates
   from a user request, passes schema, capability and rate-limit checks and does not address a driving-relevant function.

   Note: This check is in addition to :need:`feat_req__gen_ai__validator` and does not replace it. The authorization in the
   receiving ECU is covered by :need:`aou_req__ai_platform__target_ecu_auth`.

.. feat_req:: Bounded and Pausable GenAI Serving
   :id: feat_req__ai_platform__genai_serving
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__ai__genai_workloads[version==1], stkh_req__performance__qos[version==1]
   :satisfied_by: feat__ai_platform[version==2]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The platform shall limit memory, context cache and token rate of GenAI workloads and pause them when safety-related
   workloads or the thermal state require capacity.
