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

.. _ai_platform_feature:

AI Platform
###########

.. document:: AI Platform
   :id: doc__ai_platform
   :status: draft
   :version: 2
   :safety: ASIL_B
   :security: YES
   :tags: feature_request
   :realizes: wp__feat_request[version==1]

.. toctree::
   :maxdepth: 1
   :glob:
   :titlesonly:
   :hidden:

   */index
   requirements/aou_req
   glossary


Feature flag
============

To activate this feature, use the following feature flag:

``experimental_ai_platform``


Abstract
========

This feature request outlines the foundational requirements for integrating AI workloads into the S-CORE automotive platform,
with a particular emphasis on enabling inference capabilities across both QNX and Linux operating systems.
The primary goal is to provide support for ASIL-B compliant use cases on QNX through a thin,
vendor-agnostic abstraction layer for AI backends such as TensorRT or QNN.
For non-safety-critical applications, a standardized inference backend—such as ONNX Runtime—should be supported,
despite its current lack of compatibility with QNX.
Generative AI (GenAI) workloads are part of the platform scope on Linux,
enabling on-device LLM inference for intelligent in-vehicle interactions.
The platform's support for GenAI is outlined in a seperate feature request :doc:`./gen_ai/index`.

The document proposes extending S-CORE components (e.g., FEO, Communication, Error Handling)
to support AI models natively, avoiding duplicate logic across software domains.
Furthermore, it introduces a scoped investigation into GPU shared memory (SHM) and
data pipelining mechanisms to abstract communication of GPU-resident objects.

The platform is a Safety Element out of Context (:term:`SEooC`) that treats on-board inference as a governed platform service.
The platform owns **admission, model identity, execution health and evidence**. The vehicle function owns **safe state and
actuation authority**. AI on the high-performance computer (HPC) carries at most ASIL B. Items with ASIL C or D are supported
by decomposition with an independent element outside the HPC. Abbreviations are explained in the :doc:`glossary`.


Motivation
==========

The AI Platform is needed to support the industry's transition from traditional rule-based systems and fixed-function ECUs to
software-defined and increasingly AI-defined vehicles.
As automotive platforms evolve, intelligent systems must be able to process perception, planning and driver interaction using machine-learned behavior.
The AI Platform enables modular, safety-aligned integration of ML and GenAI components
and provides the foundation for moving from a Software-Defined Vehicle (SDV) architecture to an AI-Defined Vehicle (AIDV).

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - SDV / AIDV shift
     - Consequence for the AI platform
   * - Distributed ECUs → central HPC + zone controllers
     - ADAS, DMS, cockpit and GenAI share one CPU, NPU, DRAM bus and thermal envelope, so freedom from interference must be engineered
   * - Hardware-coupled function → software-defined feature
     - Models become signed, versioned, updatable and revertible vehicle software artifacts
   * - Cloud intelligence → edge/cloud continuum
     - Real-time safety and actuation stay on the vehicle; the cloud trains, validates and aggregates fleet evidence
   * - Rule-based → learned behaviour
     - Evidence expands from code to ODD, data, KPIs, robustness and runtime monitoring
   * - Perception-only AI → AI in the driving loop
     - Learned planners and foundation models need deterministic safety envelopes on independent silicon


Rationale
=========

This approach in this Feature Request was selected to ensure a modular, certifiable, and platform-agnostic AI integration layer for automotive applications.
By abstracting inference backends and structuring data flow through standardized interfaces, the architecture enables safety certification (ASIL-B),
supports reuse across Linux and QNX, and allows for flexibility in deploying both ML and GenAI models.
It balances the need for runtime efficiency, safety alignment, and support for future AI-defined vehicle concepts.

The mechanisms of this feature trace back to the following design goals:

.. list-table::
   :header-rows: 1
   :widths: 8 27 65

   * - Goal
     - Name
     - Meaning
   * - G1
     - Platform service
     - Central inference services and IDL contracts replace per-application runtimes
   * - G2
     - Freedom from interference
     - Time, space, bandwidth and memory are bounded and measured
   * - G3
     - Integrity by allocation
     - Never claim an ASIL the silicon cannot carry; C/D by decomposition
   * - G4
     - Portable contract, target evidence
     - One API; every backend artifact validated on target
   * - G5
     - Safety / QM split
     - Static QNX SAFETY profile; flexible Linux / Android QM profiles
   * - G6
     - Model = software
     - Signed, versioned, compatible, revertible, linked to evidence
   * - G7
     - Observable by construction
     - Latency, memory, fallback, ODD and integrity are outputs
   * - G8
     - Zero-trust actuation
     - AI output is data; the receiving ECU authorizes
   * - G9
     - Recoverable
     - A/B slots, safe-state-first rollback, field monitoring
   * - G10
     - Opt-in and open
     - Optional per ECU; reusable core upstream, item policy downstream


Specification
=============

This feature request aims to extend the S-CORE platform to support AI workloads across both QNX and Linux environments,
enabling safe and efficient execution of models for both safety-critical and non-critical automotive functions.
The architectural concept focuses on a modular inference pipeline, supporting a unified abstraction for AI model execution,
backend integration, and GPU-based communication.

Claim status used in this specification:

- **REQ**: standard or regulatory requirement
- **DEC**: architecture decision
- **PROP**: proposed default value
- **CONFIRM**: OEM, supplier or series project to confirm

Unless marked REQ, numeric timings, diagnostic intervals and test volumes are proposals,
to be confirmed by HARA, TARA, FMEDA and target measurement.

Scope, Assumptions and Responsibility Split
___________________________________________

.. list-table::
   :header-rows: 1
   :widths: 18 22 48 12

   * - Decision
     - Baseline
     - Consequence
     - Status
   * - Automation
     - L0–L3 designed; L4 outlook
     - Single HPC up to hands-free L2 (driver responsible). L3 adds a fail-operational second channel and an independent MRM / arbitration controller.
     - DEC
   * - Item integrity
     - QM to ASIL D
     - HPC-hosted AI ≤ ASIL B; ASIL C/D only via ISO 26262-9 decomposition with an independent element
     - DEC
   * - Supervision vs authority
     - On-die island supervises; external safety MCU decides
     - Island: timing and health, capability per SoC safety manual. External lockstep MCU: ASIL D arbitration, MRM, fencing.
     - DEC, CONFIRM
   * - Cybersecurity
     - CAL-scaled assurance (informative)
     - TARA sets the required CAL per goal; each component states the maximum CAL its evidence supports. The S-CORE stakeholder requirements cover CAL 2 (:need:`stkh_req__security__cal_2_support`).
     - REQ, DEC
   * - OS domains
     - QNX for ASIL partitions; Linux QM; Android QM (outlook)
     - ONNX Runtime, LiteRT and GenAI runtimes are never on the ASIL path
     - DEC
   * - Timing and silicon
     - FTTI placeholders; HPC-independent
     - HARA values override all budgets; SoC capabilities confirmed per safety manual
     - PROP, CONFIRM

.. list-table::
   :header-rows: 1
   :widths: 25 25 25 25

   * - OEM
     - Tier-1
     - Eclipse S-CORE
     - Silicon supplier
   * - Item integration, vehicle safe states, ODD / KPI ownership, homologation, fleet operation, incident response
     - Platform distribution, SoC integration, safety and cybersecurity evidence, HIL and calibration, supplier coordination
     - **Logical interfaces, health states, manifest schema, backend capability contract, reference integration, verification harness**
     - Safety manual, FMEDA, runtime and driver evidence, QoS and partitioning capabilities


Operating System Support and ASIL Alignment
___________________________________________

The platform must support both Linux and QNX, with differing priorities and use-case profiles.
QNX is prioritized (Priority 1) due to its relevance in safety applications.
Linux support (Priority 2) primarily targets non-safety-critical applications.
Safety use-cases will adhere to the constraints imposed by functional safety requirements,
whereas Linux allows for more flexible development.
All features available on QNX will also be available on Linux.
An Android IVI guest is considered as an additional QM environment. It is an outlook, because no stakeholder requirement for
Android exists yet.


QNX
---

The figure below shows the high level scope for the QNX platform with a target of ASIL-B.
The two main components are the **Vendor Abstraction** (Backend Adapter) and the **Data Pipeline**.

.. image:: _assets/score-aip-qnx.drawio.svg
   :alt: AI Platform Architecture Overview QNX


Linux
-----

The next figure shows the scope of the Linux-based platform.
All components running on QNX shall also run on Linux - but not the other way around.
In addition to the QNX scope, GenAI related components like **MCP Server** a **Context API** included.

.. image:: _assets/score-aip-linux.drawio.svg
   :alt: AI Platform Architecture Overview Linux


Architecture Principles and Scope Boundary
__________________________________________

The following principles define where the platform standardizes and, equally important, where it does not.

- **Standardization above the vendor runtimes**: The platform standardizes model execution on top of vendor inference
  runtimes such as TensorRT, QNN or ONNX Runtime. It does not define a hardware abstraction layer for accelerators
  (NPU, GPU) — that layer remains the responsibility of the hardware vendors.
- **Inference as a platform service**: Applications consume a platform-provided inference interface and remain
  independent of the selected vendor runtime and of the underlying accelerator.
- **Minimal and auditable abstraction**: The abstraction exposes the common denominator of the supported backends only,
  so that it can be analyzed and certified independently of the wrapped runtimes.
- **Reuse of existing platform mechanisms**: Scheduling, communication, error handling and recording of AI workloads
  reuse existing platform components instead of AI-specific parallel mechanisms.


Layered Architecture
____________________

AI services consume S-CORE core middleware. Safety and QM domains are separated from the
hypervisor upwards.

.. uml::

   @startuml
   skinparam rectangleBorderColor #5b6770
   skinparam shadowing false
   skinparam defaultFontSize 11

   rectangle "L6 Cloud–edge continuum" as L6 {
     rectangle "Fleet MLOps · data lake" as c1
     rectangle "Model registry · signing" as c2
     rectangle "OTA backend (R156 SUMS)" as c3
     rectangle "Shadow-mode aggregation" as c4
     rectangle "VSOC" as c5
   }
   rectangle "L5 Vehicle applications" as L5 {
     rectangle "ADAS perception · fusion" as a1 #e3f1ef
     rectangle "DMS (hands-free L2)" as a2 #e3f1ef
     rectangle "Planning + safety envelope" as a3 #e3f1ef
     rectangle "Cockpit assistant" as a4 #eef2fb
     rectangle "IVI · personalization" as a5 #eef2fb
     rectangle "Diagnostics · energy" as a6 #eef2fb
   }
   rectangle "L4 AI platform services" as L4 {
     rectangle "Safety Inference Service" as s1 #e3f1ef
     rectangle "Model Manager" as s2 #e3f1ef
     rectangle "Resource Arbiter" as s3 #e3f1ef
     rectangle "AI Safety Monitor" as s4 #e3f1ef
     rectangle "QM Inference Service" as s5 #eef2fb
     rectangle "GenAI ext. + tool gateway" as s6 #eef2fb
     rectangle "Attestation · audit" as s7 #eef2fb
   }
   rectangle "L3 S-CORE core middleware" as L3 {
     rectangle "mw::com / LoLa" as m1
     rectangle "FEO · lifecycle" as m2
     rectangle "Health · error mgmt" as m3
     rectangle "mw::log · recording" as m4
     rectangle "Persistency" as m5
     rectangle "Time sync" as m6
     rectangle "Update" as m7
     rectangle "Crypto" as m8
   }
   rectangle "L2 OS · hypervisor · runtimes" as L2 {
     rectangle "QNX safety partition\nvendor safety runtime" as o1 #e3f1ef
     rectangle "Linux QM\nONNX RT / ExecuTorch" as o2 #eef2fb
     rectangle "Android IVI\nLiteRT + delegate" as o3 #eef2fb
   }
   rectangle "L1 Heterogeneous hardware" as L1 {
     rectangle "CPU · GPU · NPU · ISP / DSP" as h1
     rectangle "Safety island" as h2
     rectangle "ECC DRAM · NoC QoS · SMMU" as h3
     rectangle "HSM / TEE" as h4
   }
   rectangle "Outside the HPC" as OUT #fbe9e7 {
     rectangle "External safety MCU (lockstep)\narbitration · safety envelope · MRM · fencing" as x1
     rectangle "Radar ECU\nindependent perception channel" as x2
     rectangle "Zone controllers (AUTOSAR Classic)\ntarget-side authorization" as x3
     rectangle "L3 fallback channel\nindependent power" as x4
   }
   L6 -[hidden]down- L5
   L5 -[hidden]down- L4
   L4 -[hidden]down- L3
   L3 -[hidden]down- L2
   L2 -[hidden]down- L1
   L4 -[hidden]right- OUT
   @enduml

Green elements are safety-scoped (QNX, ≤ ASIL B). Blue elements are QM, restartable and
quota-controlled. Red elements are independent elements outside the HPC and outside the
S-CORE scope.


Deployment Topology
___________________

The HPC never carries the ASIL D argument alone.

- **Central HPC** (SoC + hypervisor qualified for the highest allocated integrity):
  QNX safety partition (ASIL ≤ B), Linux QM (GenAI, services), Android IVI (QM apps),
  on-die safety island (timing, health), NPU with safety and QM slices, GPU, ISP,
  ECC DRAM, NoC QoS, SMMU, and HSM / TEE.
- **Radar ECU**: independent channel, ASIL B(D). The radar object list also feeds the
  safety MCU directly over CAN-FD + SecOC, so the independent path does not pass through the HPC.
- **External safety MCU** (lockstep, ASIL D per its safety manual): arbitration, safety
  envelope, MRM, fencing.
- **L3 only**: fallback compute channel with reduced perception, its own power supply and MRM capability.
- **Zone controllers** (AUTOSAR Classic): the target-side policy enforcement point for
  AI-requested actions.
- **Links**: Automotive Ethernet TSN + gPTP + MACsec (HPC ↔ zones, sensors); CAN-FD +
  SecOC (safety MCU, radar); island health reports to the external MRM / arbitration
  controller (L3); mTLS via TCU to the backend.


Partitioning and Virtualization
_______________________________

Spatial isolation comes first. Every path that crosses a partition boundary is a policed,
quota-limited conduit.

.. list-table::
   :header-rows: 1
   :widths: 22 20 58

   * - Partition
     - Integrity
     - Content
   * - QNX safety partition
     - ASIL ≤ B, static
     - Safety Inference Service, ADAS perception and DMS sessions, plausibility checker, camera / ISP driver ownership, fixed pools, no runtime heap
   * - Accelerator service partition
     - QM↔safety boundary, CAL 3
     - NPU proxy for QM clients with size, type and ownership checks, per-client quotas and rate limits. Only needed if the NPU lacks hardware contexts.
   * - Linux QM partition
     - QM, restartable
     - QM Inference Service, GenAI sandbox (LLM, RAG), tool gateway (decision point), diagnostics / energy advisory
   * - Android IVI guest
     - QM, untrusted apps
     - IVI apps, assistant UI, LiteRT + vendor delegate; AI only via policed IPC; no path to the safety partition
   * - On-die safety island
     - Per SoC safety manual
     - Timing, heartbeat and health supervision, KAT result check
   * - TEE / HSM
     - Root of trust
     - Keys, model decryption, attestation quotes

The hypervisor must be qualified for the highest allocated integrity, per its safety
manual and AoU. It provides the stage-2 MMU, SMMU stream IDs per DMA master, static memory
carve-outs, MPAM / NoC bandwidth regulation, and interrupt and timer partitioning (DEC).
The preferred setup gives QM its own NPU context or cores and no request path into the
safety partition.


Inference Backend Integration and Abstraction Layer
___________________________________________________

The idea of this component is to provide a lightweight and certifiable abstraction layer that decouples applications from vendor specific APIs.

To provide model execution capability, the system must support inference backends via a thin abstraction layer.
This layer will expose a unified interface to the upper layers of the stack while delegating execution to optimized
vendor runtimes underneath — such as TensorRT for NVIDIA, or QNN for Qualcomm-based systems.
For non-safety use cases, a standardized backend like ONNX Runtime [#s1]_ should be supported to ensure portability and developer accessibility.
However, ONNX Runtime currently lacks QNX support - which will further be investigated.
The application-facing form of this interface is specified in :doc:`architecture/index`.
In the architecture, this layer is called Accelerator Abstraction Layer (AAL).


Concept
-------

The diagram below illustrates the architecture of the AIP Abstraction Layer - here called ModelAPI.
It highlights how a unified Adapter Interface allows seamless integration with different hardware-dependent inference backends
(e.g. ONNX Runtime, TensorRT), as well as a mock backend for testing.
The IOUtils module handles preprocessing and input preparation.
Keeping IOUtils as a separate library helps isolate input handling logic from inference logic,
making it easier to test, reuse, and extend preprocessing across different models and backends.
This structure allows isolating and certifying components independently, which is essential for scalable safety certification.


.. uml::

   @startuml
   ' Define components
   component "Main Application" as A
   component "ModelAPI" as B
   component "Adapter Interface" as C
   component "ONNXAdapter\nONNX Runtime" as D1
   component "TRTAdapter\nTensorRT" as D2
   component "MockAdapter\nfor testing" as D3
   component "IOUtils / Preprocessor" as E
   component "Normalize" as F1
   component "Load .pb\nTest Data" as F2
   component "ONNX Runtime Lib" as G1
   component "TensorRT Engine" as G2
   component "Dummy Backend" as G3

   ' Define relationships
   A --> B
   B --> C
   C --> D1
   C --> D2
   C --> D3

   B --> E
   E --> F1
   E --> F2

   D1 --> G1
   D2 --> G2
   D3 ..> G3 : dummy
   @enduml


Key benefits of this concept include:

- Static backend selection at compile time ensures deterministic behavior and reduces runtime complexity
- Clear separation of responsibilities (e.g., IOUtils vs inference adapters) supports modular safety analysis
- MockAdapter enables early testing and CI validation without requiring hardware targets
- Minimal and auditable abstractions make the system easier to verify and validate, especially when wrapping certified inference engines (when used as a Safety Element out of Context, SEooC)


Adapter Class
-------------

The class diagram below shows the object-oriented structure of the Adapter system.
All backend adapters inherit from a shared abstract interface, ensuring consistent model loading and inference APIs across implementations.
One of the main challenges of this approach is to find the common set of features between all backend APIs to be abstracted.
Finding the right balance between abstraction and feature set may be challenging.


.. uml::

   @startuml
   abstract class AdapterInterface {
      +loadModel(path): bool
      +infer(input, output): bool
   }

   class ONNXAdapter {
      +loadModel(path): bool
      +infer(input, output): bool
   }

   class TRTAdapter {
      +loadModel(path): bool
      +infer(input, output): bool
   }

   class MockAdapter {
      +loadModel(path): bool
      +infer(input, output): bool
   }

   AdapterInterface <|-- ONNXAdapter
   AdapterInterface <|-- TRTAdapter
   AdapterInterface <|-- MockAdapter
   @enduml


Backend Selection Mechanism
---------------------------

The following diagram shows how the backend implementation is selected at compile time via CMake flags.
Depending on the configuration, either the ONNX Runtime, TensorRT, or a mock adapter is compiled into the application.
The static backend selection at compile time ensures deterministic behavior and reduces runtime complexity which simplifies certification.
It is mandatory for the SAFETY profile. QM profiles may select the backend by policy.


.. uml::

   @startuml
   object "CMake Configuration" as A
   object "USE_ONNX / USE_MOCK_TRT / USE_TRT" as B
   object "ONNXAdapter enabled" as C
   object "MockAdapter enabled" as D
   object "TRTAdapter enabled" as E

   A --> B
   B --> C : USE_ONNX
   B --> D : USE_MOCK_TRT
   B --> E : USE_TRT
   @enduml


Inference Contract and Health States
____________________________________

A result is a tensor plus status, freshness, identity and integrity. Consumers are obliged
to act on the status. A tensor without a valid status, a fresh timestamp and a known model
identity is not a valid input for a vehicle function.

.. list-table::
   :header-rows: 1
   :widths: 14 43 43

   * - State
     - Meaning
     - Consumer obligation
   * - OK
     - Valid, fresh, inside ODD
     - Use
   * - DEGRADED
     - Valid but reduced confidence: ODD edge, OOD rising, degraded profile
     - Use with restrictions; no new hands-free engagement
   * - INVALID
     - This cycle unusable: deadline, stale, implausible, E2E error
     - Reject; use independent channel; degrade if persistent
   * - LOST
     - Capability lost: KAT failure, attestation mismatch, crash, sensor loss
     - Function off or fallback; DTC; safe state

``item_goal`` is the ASIL of the safety goal. ``allocation`` is what the session may claim.
The HPC SAFETY profile accepts at most B (including B(C) and B(D)). C(D) and D(D) elements
run outside the HPC. See :doc:`architecture/index` for the interface definition.


Runtime Profiles and Qualification Routes
_________________________________________

.. list-table::
   :header-rows: 1
   :widths: 16 28 28 28

   * - Property
     - SAFETY · QNX
     - QM · Linux
     - QM · Android IVI
   * - Runtime
     - Vendor safety runtime or thin static executor
     - ONNX Runtime, ExecuTorch, vendor GenAI SDK
     - LiteRT + vendor delegate (NNAPI deprecated)
   * - Backend binding
     - Static at build time
     - Policy-selected
     - Policy-selected
   * - Artifact
     - Precompiled context binary; no runtime graph partitioning
     - Dynamic load after admission
     - App models via store admission only
   * - CPU fallback
     - Forbidden, checked at install and load
     - Inside CPU quota; counted
     - Inside quota; counted
   * - Memory
     - Bounded pools at init; zero dynamic allocation in operation
     - memcg quotas; KV-cache cap
     - Static guest budget
   * - Failure reaction
     - INVALID / LOST + vehicle reaction
     - Restart, shed or pause
     - Feature off, UI notice

.. list-table::
   :header-rows: 1
   :widths: 24 46 30

   * - ASIL-path element
     - Qualification route
     - Evidence
   * - Hypervisor
     - Qualified / certified as suitable for the highest allocated integrity, per safety manual, configuration and AoU
     - Safety manual, AoU, partition FFI analysis
   * - Safety OS (QNX)
     - Certified SEooC
     - AoU listed in the AI platform safety manual
   * - NPU driver, firmware, runtime
     - Vendor safety package (SEooC) or ISO 26262-8 Cl. 12 qualification of the used subset
     - Qualification report; minimal static executor for precompiled binaries
   * - Converter, quantizer, compiler
     - ISO 26262-8 Cl. 11: TI and TD for the exact tool use; target back-to-back may support a high-TD argument
     - TI / TD analysis, TCL report, pinned versions
   * - S-CORE middleware
     - S-CORE ASIL B process and safety manual
     - S-CORE work products
   * - Learned model
     - Not qualified as software; argued through ISO/PAS 8800 / ISO 21448
     - ODD, data, KPI, robustness and target validation reports
   * - ONNX Runtime, LiteRT, open GenAI runtimes
     - QM only, never linked into the safety partition
     - Dependency analysis of the safety image

.. important::

   Any change to compiler, quantization, runtime, driver, firmware or backend is a model
   change and reopens target validation.


Integrity Allocation from QM to ASIL D
______________________________________

These reference patterns are illustrative. The HPC AI path carries at most ASIL B. Higher
integrity comes from decomposition onto independent silicon. The HARA, the safety analysis,
the DC targets and the DFA set the required independence.

.. list-table::
   :header-rows: 1
   :widths: 6 16 16 20 22 20

   * - ASIL
     - Reference pattern
     - AI execution
     - Independent element
     - Mandatory platform mechanisms
     - Typical functions (HARA decides)
   * - QM
     - Single channel
     - QM profile, Linux / Android
     - —
     - Quotas, observability, restart policy
     - Assistant, IVI, personalization, energy advisory
   * - A
     - Single channel + monitor
     - SAFETY profile, QNX
     - Plausibility in the same partition
     - Deadline, data age, E2E, health states
     - Information and warning functions
   * - B
     - Single channel + independent supervision
     - SAFETY profile on NPU
     - Safety-island timing and health supervisor
     - + KAT, ECC, SMMU, zero CPU fallback, FMEDA share
     - DMS for hands-free L2, camera object / lane channel
   * - C
     - B(C) + A(C)
     - Neural B(C) leg on HPC
     - Classical or radar A(C) leg on separate compute
     - + DFA, cross-check hook, arbitration outside the HPC
     - Lateral control with limited authority
   * - D
     - B(D) + B(D) or D(D) + QM(D) [#d1]_
     - Neural leg, or QM nominal planner, on HPC
     - Radar / classical B(D) leg, or independent D(D) path on external lockstep MCU
     - + diverse sensing, independent power and clock, ASIL D arbiter
     - AEB, L3 motion control

.. warning::

   **Hardware metrics are not decomposed.** SPFM, LFM and PMHF are evaluated at the
   original ASIL of the safety goal (ISO 26262-9 Cl. 5). Decomposition relaxes only the
   systematic requirements. For ASIL D: SPFM ≥ 99 %, LFM ≥ 90 %, PMHF < 10 FIT (REQ).

Two practical ASIL D patterns:

- **Pattern 1, heterogeneous redundancy B(D) + B(D)** for perception-centric functions
  (AEB, ACC, LKA support). Neural perception runs on the HPC NPU, and radar / classical
  perception runs on the radar ECU or safety MCU. Sensors and algorithms are diverse, and
  the two legs use separate silicon, power and clock. The ASIL D arbiter on the safety MCU
  requires both legs to confirm high-authority actions, or a validated single-leg rule.
- **Pattern 2, safety envelope QM(D) + D(D)** for learned planners and end-to-end models.
  The AI nominal planner runs on the HPC as QM. A deterministic safety path on the external
  lockstep MCU checks kinematic limits, free space and TTC / RSS-style gaps and has its own
  MRM trajectory. This is a valid decomposition only if the D(D) path alone enforces the
  goal. It must reject or replace every unsafe output, use an independent world state and
  keep an MRM if the planner is lost. Otherwise the planner is a QM performance component
  outside the safety claim.

.. list-table:: Dependent-failure initiators (ISO 26262-9 Cl. 7)
   :header-rows: 1
   :widths: 35 65

   * - Initiator
     - Design response
   * - Shared sensor or shared camera frame
     - Two NNs on one frame are not by themselves evidence of independence. DFA plus diversity of input, algorithm, training, toolchain and hardware are needed.
   * - Shared power, clock, reset, SoC
     - Second leg and arbiter on separate silicon with own supply and clock monitoring
   * - Shared toolchain, training data, model family
     - Classical or differently trained algorithm; separate tool qualification evidence


Redundancy by Automation Level
______________________________

Pick the row that matches the homologation target. Do not build L3 redundancy into an L2
project.

.. list-table::
   :header-rows: 1
   :widths: 16 18 22 24 20

   * - Level
     - Fallback
     - Compute topology
     - AI platform obligations
     - Transition / MRM
   * - L0–L1 (warnings, AEB, ACC)
     - Driver
     - ADAS ECU or single HPC
     - ASIL per HARA; AEB usually via pattern 1
     - Function off + warning
   * - L2
     - Driver supervises
     - Single HPC + independent channel
     - Health states; degrade inside FTTI
     - Degrade / off + driver warning
   * - Hands-free L2 (UN R171 DCAS)
     - Driver remains responsible and continuously engaged (REQ)
     - Single HPC + ASIL-scoped DMS + independent MRM-capable controller (DEC)
     - DMS liveness / plausibility; hands-free disabled ≤ 500 ms on DMS loss (PROP)
     - Hands-on request → MRM on safety MCU
   * - L3 (UN R157 ALKS)
     - System inside ODD until takeover
     - Two compute channels, independent power, witness bus
     - State replication; fail-operational for the EOTTI; split-brain fencing
     - Transition demand → MRM if not taken over
   * - L4 (outlook)
     - System, no driver
     - ≥ 2 independent channels, diverse sensing, 2oo3 where needed
     - Safety case per ISO/TS 5083 / UL 4600; remote assistance
     - Minimal risk condition without a human

L3 fail-operational design:

- **External authority.** Two nodes cannot vote. An independent MRM / arbitration
  controller (lockstep MCU with its own power and clock) owns channel authorization, fence
  outputs and actuator-source selection. Each safety island only reports the health of its
  own channel, because it shares silicon and power with that channel.
- **Hardware fencing.** The controller fences the losing channel. If health cannot be
  established, both channels are fenced and the controller executes the MRM.
- **Replicated state.** Channel B keeps objects, ego state and plan warm (≈ 20 ms, PROP)
  on its own power domain.
- **EOTTI sizing.** Channel B must drive through the transition demand plus the full MRM.
  That requirement sizes channel B, not the FTTI.


Degradation Matrix
__________________

The platform publishes the state and the mode manager of the function executes the
reaction. MRM behaviour (for example stop in lane) belongs to the vehicle function. The
platform guarantees that the state reaches the mode manager inside its FRTI.

.. list-table::
   :header-rows: 1
   :widths: 22 18 20 20 20

   * - Fault class
     - Platform state
     - L2
     - Hands-free L2
     - L3 system active
   * - Late / missing inference
     - INVALID → LOST if persistent
     - Degrade or off + warning
     - Hands-on request
     - Channel B; transition demand
   * - Stale or desynchronized input
     - INVALID
     - Discard cycle; degrade after 3 cycles
     - + hands-on request
     - Channel B
   * - Implausible output / cross-check disagreement
     - INVALID
     - Independent channel; degrade
     - Hands-on request
     - Arbitration to channel B
   * - NPU, weight or KAT fault
     - LOST + DTC
     - Function unavailable
     - Hands-free unavailable
     - Channel B; MRM if no takeover
   * - ODD exit or persistent OOD
     - DEGRADED
     - Warn; limit function
     - No new hands-free; hands-on request
     - Transition demand before ODD exit
   * - DMS invalid or lost
     - INVALID / LOST
     - Distraction-warning-unavailable telltale
     - Hands-free disabled; hands-on request
     - Takeover readiness unknown → MRM path
   * - Thermal envelope exit
     - DEGRADED → INVALID
     - Validated degraded profile or degrade
     - Hands-on request
     - Transition demand
   * - Attestation / integrity mismatch
     - LOST + security event
     - Function off; revert only after safe state
     - Same
     - Channel B; MRM if no takeover


Timing Contract and AI Safety Monitor
_____________________________________

Platform FDTI + platform FRTI + function reaction < FTTI. An element that is independent
of the AI path supervises this. Example for an assumed FTTI of 100 ms for ADAS perception
(CONFIRM): platform detection ≤ 35 ms (30 ms deadline + 1 ms monitor + 4 ms margin),
platform reaction ≤ 10 ms, function / vehicle reaction ≤ 55 ms (PROP).

.. list-table::
   :header-rows: 1
   :widths: 30 12 14 10 34

   * - Function / fault
     - Assumed FTTI
     - FDTI
     - FRTI
     - Mechanism
   * - ADAS perception: late / invalid output
     - 100 ms
     - ≤ 35 ms
     - ≤ 10 ms
     - Deadline supervision, plausibility, cross-check
   * - Fusion input stale / desynchronized
     - 100 ms
     - ≤ 33 ms
     - ≤ 10 ms
     - Data age / skew on local monotonic + gPTP clock
   * - NPU hang / firmware stall
     - 100 ms
     - ≤ 2 × WCET
     - ≤ 10 ms
     - Job watchdog, bounded context reset
   * - Safety Inference Service crash
     - 100 ms
     - ≤ 20 ms
     - ≤ 10 ms
     - 10 ms heartbeat to island
   * - DMS missing / frozen / invalid
     - 500 ms
     - ≤ 200 ms
     - ≤ 50 ms
     - Liveness + plausibility (3 frames at 15 fps)
   * - NPU latent permanent fault
     - latent
     - start-up + ≤ 1 s
     - ≤ 10 ms
     - Known-answer test
   * - AI-initiated body actuation
     - prevented
     - precondition age ≤ 100 ms
     - reject
     - Target-ECU enforcement

All FTTIs are CONFIRM (HARA) and all budgets are PROP. Per-request security latency (MAC)
is inside the timing budget. Periodic attestation is inside the resource budget.

The **AI Safety Monitor is split**:

- Timing, heartbeat, data age and KAT result run on the safety island or safety MCU
  (capability per safety manual).
- Classical plausibility checks run in an ASIL B QNX process: track continuity,
  kinematics, and radar cross-check in the driving corridor.
- The HPC → island interface is a mailbox doorbell plus a shared-SRAM ring with one
  E2E-protected record per job (session, sequence, deadline result, data age, KAT status,
  state). Island CPU load is ≤ 50 % at worst-case object count (PROP).

.. list-table::
   :header-rows: 1
   :widths: 28 40 32

   * - Failure mode
     - Detecting mechanism
     - Residual / note
   * - False negative (missed object)
     - Radar or classical cross-check in the driving corridor
     - Weak for stationary, low-RCS targets → SOTIF
   * - False positive (phantom braking)
     - Second-modality confirmation + temporal persistence
     - Arbiter rule for high deceleration
   * - Localization error
     - Geometric consistency vs radar range; track continuity
     - Bounded by radar accuracy
   * - Late or stale output
     - Deadline + data age on local monotonic clock
     - Full coverage within FDTI
   * - Corrupted output
     - E2E: CRC, counter, data ID
     - Full coverage
   * - Silent hang / crash
     - Heartbeat + alive supervision on island
     - Full coverage within 20 ms

.. warning::

   The monitor never runs as a second network on the same NPU. That would re-create the
   dependency that the decomposition is meant to break.


Freedom from Interference on Shared NPU and Memory
__________________________________________________

An NPU cannot be preempted mid-kernel, and the LLM is usually the largest DRAM consumer.
Both are bounded by design. Temporal FFI on the accelerator uses the first option that the
silicon supports:

#. **Spatial partition.** Dedicated cores / contexts for SAFETY; QM never shares them.
#. **Else bounded chunks.** The backend declares its maximum non-preemptible chunk;
   violators are rejected.
#. **Else exclusive windows.** QM runs only outside SAFETY windows. This option needs no
   vendor feature.

.. code-block:: text

   Blocking bound for a SAFETY job:  B = C_chunk,max + Σ C_safety,ahead + C_arb + C_dma/cache
   - derived analytically; QM queue depth does not appear (priority queue serves SAFETY first)
   - validated on target under maximum interference: no sample may exceed it (10^6 trials, PROP)
   - protected at runtime: job watchdog at 2 x declared WCET -> abort, bounded context reset, INVALID

**Memory bandwidth.** A first-order estimate of LLM decode traffic is weight bytes ×
tokens/s. For example, 3.8 GB (7 B INT4) × 15 tok/s ≈ 57 GB/s. For comparison,
multi-camera perception is about 35 GB/s and GPU / displays about 30 GB/s (illustrative
values). Bandwidth is regulated in hardware with MPAM or NoC QoS per master class,
configured by the hypervisor. The assistant is budgeted in tokens/s, and ADAS or thermal
demand pauses decode.

.. list-table:: Reference resource budget
   :header-rows: 1
   :widths: 18 30 26 26

   * - Resource
     - Safety reservation
     - QM pool
     - Enforcement
   * - NPU compute
     - Sized at CRITICAL sustained clock
     - Remainder, admission-controlled
     - Spatial slice or exclusive windows
   * - DRAM bandwidth
     - Guaranteed share, measured on target
     - Remainder, throttled first
     - MPAM / NoC QoS regulator
   * - CPU
     - Dedicated cores for QNX partition
     - Linux / Android cores
     - Hypervisor pinning
   * - Memory
     - Static pools at boot
     - memcg quotas, KV cap
     - Stage-2 carve-outs
   * - Sessions
     - Fixed count (e.g. 4–8)
     - Bounded by memory quota
     - Resource Arbiter

The thermal state machine is preventive, and its state is published ≤ 100 ms:

- **NOMINAL**: full budget.
- **ELEVATED**: shed GenAI and comfort load first; LLM decode pauses.
- **CRITICAL**: run the pre-validated degraded safety profile with its own KPIs and timing.
- **ENVELOPE EXIT**: the degraded profile cannot meet its deadline; function degrade,
  hands-on request or transition demand.

A degraded profile exists only if it has been validated as a released configuration of
its own.


Data Pipelining and GPU Communication Abstraction
_________________________________________________

Many models — especially vision-based ones — depend on high-throughput data exchange in GPU memory.
To support efficient data flow, the architecture should provide a data pipelining layer that abstracts objects in the GPU memory space.

This may include:

- Shared memory buffers between producer (e.g. camera driver) and consumer (e.g. model preprocessing)
- Zero-copy mechanisms to minimize CPU-GPU transfers and reduce latency
- Standardized data contracts for tensor formats and metadata

A key challenge here is observability: current S-CORE recording may not capture GPU-to-GPU data flows.
A second challenge is the tight coupling of GPU memory object to vendor specific libraries.
Therefore, the exact scope and feasibilty of this component and its respective gaps must be investigated in-depth by a future feature request.

The figure below shows the high level concept of a data pipeline and backend adapter.

.. image:: _assets/score-aip-abstraction.drawio.svg
   :alt: AI Platform Abstraction


Zero-Copy Data Exchange across Criticality Domains
__________________________________________________

Ownership is decided by who produces the data, never by remapping pages per frame.

.. list-table::
   :header-rows: 1
   :widths: 20 60 20

   * - Flow
     - Rule
     - Mode
   * - Sensor → safety
     - The ISP / camera driver is owned by the safety partition. The SMMU limits the ISP to the ring slots, and the consumer reads a slot after a sequence handoff.
     - Zero-copy
   * - Safety → QM
     - QM gets a static read-only mapping of published outputs, set up once at initialization
     - Zero-copy, read-only
   * - QM → safety
     - Copy into a safety-owned buffer, then validate. Small payloads only (settings, route hints).
     - Copy-then-validate
   * - Every safety output
     - E2E header (CRC, counter, data ID) plus model identity and data age
     - Integrity-protected

mw::com / LoLa shared memory on QNX and Linux is the transport contract. DMA-BUF stays an
implementation detail inside Linux and Android. Revoking producer write access per frame
would cost stage-2 / SMMU TLB invalidations on every buffer, so it is not used.


Random Hardware Faults on a Non-ASIL Accelerator
________________________________________________

Plausibility checks alone cannot establish the ISO 26262-5 metrics. SoC diagnostics and
platform diagnostics are therefore combined and quantified in the SEooC safety manual as
assumptions of use.

.. list-table::
   :header-rows: 1
   :widths: 20 44 22 14

   * - Fault class
     - Diagnostic mechanism
     - Interval / cost
     - Status
   * - DRAM corruption
     - Inline ECC (SECDED) on safety carve-outs
     - Continuous
     - CONFIRM
   * - NPU SRAM corruption
     - ECC / parity per SoC safety manual
     - Continuous
     - CONFIRM
   * - Permanent NPU fault
     - Known-answer tests covering every safety-used context, representative datapaths and operator classes
     - ≤ 1 s, ≤ 2 % NPU
     - PROP
   * - Weight corruption
     - Read-only mapping + ECC; background CRC sweep
     - ≤ 1 s sweep, ≈ 0.1 GB/s for 100 MB
     - PROP
   * - Transient output error
     - Plausibility + independent channel + temporal filter
     - Every frame
     - DEC
   * - Hang / firmware stall
     - Job watchdog 2 × WCET + bounded context reset
     - Every job
     - DEC
   * - Wild DMA
     - SMMU per stream ID; negative DMA tests
     - Continuous
     - DEC

ISO 26262-5 targets at the ASIL of the safety goal (REQ): ASIL B SPFM ≥ 90 %, LFM ≥ 60 %,
PMHF < 100 FIT; ASIL C ≥ 97 % / ≥ 80 % / < 100 FIT; ASIL D ≥ 99 % / ≥ 90 % / < 10 FIT.


Driver Monitoring: One Camera, Two Safety Roles
_______________________________________________

.. list-table::
   :header-rows: 1
   :widths: 24 30 46

   * - Role
     - Basis
     - Integrity / failure reaction
   * - Drowsiness and distraction warning
     - EU GSR DDAW / ADDW
     - Per HARA, typically QM–A; failure → telltale, warning unavailable
   * - Hands-free L2 supervision
     - UN R171 DCAS: driver stays responsible and visually engaged
     - DMS becomes a safety mechanism, ASIL-scoped (typically B per HARA), FTTI 500 ms placeholder. INVALID beyond 200 ms → hands-free disabled ≤ 500 ms (PROP).

The DMS session runs in the QNX partition with a reserved NPU share, static memory and
camera ownership. It checks exposure, occlusion and frozen frames, and it monitors
illuminator current and duty cycle (IR shutdown for eye safety, IEC 62471). QM consumers
get a read-only, lower-priority copy of the DMS output.


Cybersecurity Trust Model and CAL-scaled Assurance
__________________________________________________

Models, data, runtimes, time and update commands are vehicle assets in the TARA.

.. list-table::
   :header-rows: 1
   :widths: 20 30 50

   * - Trust domain
     - Content
     - Controls on its conduits
   * - TD0 Root of trust
     - HSM / TEE, secure boot, keys
     - Backend ↔ vehicle: mTLS, OEM PKI, signed packages, freshness, anti-rollback
   * - TD1 Safety
     - QNX safety partition, island
     - In-vehicle network: MACsec incl. gPTP links; SecOC on AI-triggerable CAN-FD signals
   * - TD2 Boundary
     - Accelerator proxy partition
     - QM ↔ safety: own NPU context or fuzzed proxy partition; per-client quotas
   * - TD3 QM services
     - Linux QM, GenAI, tool gateway
     - Diagnostics / debug: UDS authentication; JTAG fused or authenticated; profilers off
   * - TD4 Untrusted apps
     - Android IVI, app models
     - Time and detection: local monotonic deadlines; IdsM events → VSOC
   * - TD5 External
     - Cloud LLM, backend, tester
     - (all inbound conduits above)

CAL is informative (ISO/SAE 21434 Annex E). It scales the rigour and independence of
activities and is not a certification level. The TARA of the series project sets the
required CAL per cybersecurity goal, and each component states the maximum CAL its
evidence supports. The S-CORE stakeholder requirements cover CAL 2. The CAL 3 and CAL 4 examples below
show what a series project may require. They need additional evidence of that project.

.. list-table:: Platform cybersecurity goal examples (CAL values PROP)
   :header-rows: 1
   :widths: 55 30 15

   * - Cybersecurity goal
     - Impact · attack vector
     - CAL
   * - No unauthorized actuation via the AI path
     - Severe · network
     - 4
   * - Integrity of deployed ASIL models and update commands
     - Severe · network
     - 4
   * - Cabin audio / video privacy
     - Major · network
     - 4
   * - Time-base integrity for fusion
     - Severe · adjacent
     - 4
   * - QM domain cannot disrupt safety inference
     - Severe · local
     - 3
   * - Personalization profile confidentiality
     - Moderate · adjacent
     - 2
   * - Model IP confidentiality (extraction)
     - Major · physical
     - 1

.. list-table:: Verification rigour per CAL (proposal; the series project confirms it in its cybersecurity plan)
   :header-rows: 1
   :widths: 12 88

   * - CAL
     - Activities
   * - CAL 1
     - Requirements-based tests, design and code review, static analysis
   * - CAL 2
     - + dependency CVE monitoring, interface fuzzing, vulnerability scanning
   * - CAL 3
     - + independent penetration test, ≥ 10⁶-case coverage-guided fuzzing, semi-formal review of mechanisms
   * - CAL 4
     - + high-attack-potential pen test, formal / semi-formal verification of parsers and protocol state machines, independent assessment

Security latency sits in the timing budget and periodic attestation sits in the resource
budget. Neither is disabled to rescue performance.


Model Package, Integrity Chain and OTA Release
______________________________________________

One signed manifest links model engineering, safety, security, diagnostics and R156
software update.

.. code-block:: yaml

   model:
     id: front_object_detection
     version: 4.2.0
     item_goal: ASIL_D            # safety goal
     allocation: B(D)
     role: NOMINAL
     artifact_sha256: 9f3c...e1
   target:
     backend: npu_safety_ctx      # static
     runtime: 3.1.2
     driver: 5.4
     fw: 2.0.7
     toolchain: {quantizer: 1.9, compiler: 2.18.1}
     timing: {wcet_ms: 9.6, cpu_fallback_ops: 0}
   evidence:
     odd: odd/front_od_v4.xodd    # ASAM OpenODD
     kpi_report: sha256:7a1d...
     datasets: [ds-hwy-2609@sha256:...]
   release:
     approval: FUSA-REL-0412
     rxswin_impact: update
     min_security_version: 7
     ai_bom: aibom.spdx.json
   signature: <OEM release key, HSM>

Integrity chain:

#. **Sign** with the release key in the backend HSM.
#. **Deliver** as an encrypted R156 SUMS package.
#. **Verify** signature, compatibility and minimum security version.
#. **Decrypt** in the TEE into protected memory that no QM VM maps.
#. **Map read-only** for the NPU (stage-2 + SMMU).
#. **Attest** with a hash at load and periodically, using a TEE-signed quote.

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Event / rule
     - Reaction / practical meaning
   * - Signature or version check fails
     - Package rejected; previous release stays active; security event
   * - Attestation mismatch at runtime
     - Session LOST → DTC → safe state → revert to a released slot → IdsM event
   * - Both A/B slots are safety-released under one RXSWIN
     - Revert is a configured fallback, not an improvisation
   * - Golden copy meets the minimum security version
     - Rollback cannot reintroduce a CVE
   * - Load canary rejects any WCET exceedance
     - The declared WCET is the gate
   * - Remote kill / revert command
     - Accepted only if OEM-PKI signed, scoped, fresh (nonce / counter) and anti-rollback checked; audited. Uses the existing OEM update and diagnostic trust chain, never a separate AI channel.
   * - Local safety trigger (crash loop, KAT)
     - Needs no remote authentication; safe state first

The lifecycle is Build → Validate → Package → Shadow → Limited cohort → Full fleet →
Operate (drift, CVE, IdsM → VSOC) → Recover.

- An incomplete ASIL package is rejected at install.
- Third-party and app-store models are QM-only by construction.
- Production hardening: JTAG fused or certificate-gated, NPU profiling and trace disabled,
  no shell or model-dump tools in the safety image.
- CONFIRM: whether the TEE can decrypt into NPU-only protected memory varies by SoC. The
  fallback is to decrypt in the safety partition into memory with no QM stage-2 mapping.


Agentic AI and GenAI: Zero-Trust Actuation
__________________________________________

The QM assistant proposes. The receiving ECU authorizes with its own signals.

.. uml::

   @startuml
   skinparam shadowing false
   skinparam defaultFontSize 11
   rectangle "Cabin mic → ASR\norigin = USER" as U
   rectangle "RAG, cloud, transcripts\norigin = UNTRUSTED" as R
   rectangle "LLM\nQM sandbox (on-device or cloud)" as L #eef2fb
   rectangle "Tool gateway (decision point)\nschema · capability · origin label\nrate limit · circuit breaker" as G #eef2fb
   rectangle "SOME/IP → signal gateway\nAUTOSAR Classic bridging\nSecOC / MACsec + E2E" as B
   rectangle "Target ECU (enforcement point)\nown live signals: speed, gear,\npinch, occupancy · own ASIL" as T #e3f1ef
   U --> L
   R --> L
   L --> G : proposal
   G --> B
   B --> T
   @enduml

.. list-table::
   :header-rows: 1
   :widths: 24 38 38

   * - Verb class
     - Examples
     - Control
   * - 0 · Information
     - Range, manual Q&A, POI
     - No state change
   * - 1 · Comfort, reversible
     - HVAC, media, seat heating
     - Gateway policy + target plausibility
   * - 2 · Body motion
     - Windows, sunroof, tailgate
     - Target interlocks on own signals
   * - 3 · Driving-relevant
     - ADAS settings, drive mode, lights
     - Not exposed to AI; physical controls only

- **Origin rule.** Only a user utterance can create a state-changing call. RAG, cloud and
  transcript content can inform a decision but can never trigger one.
- **Timing (PROP).** Translation + bus + MAC ≤ 100 ms p99.9.
- **Evidence (PROP).** ≥ 500 red-team prompts, 0 executed actuations.
- **Relation to the Action Validator.** The gateway is a QM check in addition to the Action Validator of the GenAI
  feature (:need:`feat_req__gen_ai__validator`, ASIL B) and does not replace it.
- A bypassed or compromised gateway remains harmless, because the gateway is QM
  defense-in-depth and the enforcement point is the safety-rated target.

On-vehicle GenAI serving (QM, optional):

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Request type
     - Route
     - Why
   * - Anything that becomes a tool call
     - Always on-device
     - Privacy, latency, works with zero connectivity
   * - Open knowledge queries
     - Cloud-preferred, on-device fallback
     - Quality; router checks connectivity and residency flag
   * - Vehicle manual / RAG
     - On-device, signed corpus
     - Verifiable grounding, offline
   * - Cabin media (voice, video)
     - Never leaves the vehicle by default
     - GDPR / PIPL data minimization

Serving controls:

- Hard per-session KV-cache cap with a sliding window.
- Decode pauses when the Arbiter demands capacity.
- RAII release of buffers on barge-in.
- Own memcg with a watermark alarm, and a static guest budget at the hypervisor.

UX targets (PROP): wake to listen < 500 ms, first token < 1 s, sustained decode
10–20 tokens/s capped by the bandwidth budget.


AI Validity: ISO/PAS 8800 and SOTIF Evidence
____________________________________________

A model is good enough only relative to its ODD, its data and its acceptance criteria, and
only as deployed.

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Evidence block
     - Mandatory content · reference
   * - ODD
     - Road, region, weather, illumination, speed, sensor limits · ISO 34503, ASAM OpenODD
   * - Dataset
     - Provenance hashes, strata with minimum counts, label QA, leakage-free splits · ASPICE 4.0 SUP.11
   * - KPIs
     - Per-class / per-stratum limits, calibration, FN / FP bounds · SOTIF acceptance criteria
   * - Robustness + triggering conditions
     - OOD, weather, occlusion, quantization regression; catalogue per release · ISO 21448
   * - Target validation
     - Exact artifact hash, timing under interference, back-to-back · MLE.4
   * - Field learning
     - Shadow divergence, drift, change-controlled retraining

**Runtime ODD and OOD monitoring.** A rule-based ODD monitor checks vehicle signals (speed,
road class, rain / light, sensor health) against the descriptor in the manifest. The OOD
score and input quality (blur, blockage, frozen frame) pass through an N-frame persistence
filter, which produces DEGRADED or INVALID with a reason code.

**Validated = deployed.** The chain is FP32 → quantize → compile → target binary hash, and
the release gate runs on that exact hash on target. The KPI delta is ≤ 1.0 pp per stratum
(PROP). Each backend is re-validated, and ASIL sessions bind one backend statically. The
Model Manager refuses an ASIL package without ODD, KPI or validation blocks: release is
blocked, not just warned about.


S-CORE Integration: FEO, Communication, and Fault Management
____________________________________________________________

AI model execution should be integrated into existing S-CORE components — not implemented as a standalone subsystem.

This includes:

- FEO: Integration allows AI tasks to be scheduled and monitored like any other activity
- Communication: Model inputs and outputs must seamlessly fit into the existing communication model
- Error Handling: Faults and anomalies during inference (e.g., invalid input tensors, timeout, memory access issues) must be reported and handled using S-CORE's diagnostic framework
- Recording: Data between AI/ML nodes with GPU memory object should be recordable in the same manner as regular IPC communication

This unified approach avoids fragmentation and ensures that AI models are treated as first-class citizens within the system.


The feature is optional per ECU:

- a non-AI ECU links nothing,
- a perception ECU links the core,
- only a cockpit ECU links the GenAI extension.


Fallbacks for Missing SoC Capabilities
______________________________________

The architecture does not depend on a specific SoC. The available mechanisms have to be confirmed with the safety manual of
the exact part and SDK release. Each mechanism has a fallback that needs no vendor feature:

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Mechanism
     - Fallback if absent
   * - On-die safety supervisor
     - External safety MCU
   * - Vendor safety runtime
     - Thin static executor with qualification according to ISO 26262-8 Cl. 12
   * - Spatial partitioning of the accelerator
     - Exclusive time windows
   * - Memory-bandwidth regulation
     - Measured interference factor plus margin
   * - Inline ECC on safety regions
     - Larger KAT / CRC coverage and a lower ASIL claim


Verification Gates and Traceability
___________________________________

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Gate
     - Pass criterion (PROP)
   * - FFI timing
     - Analytic bound; no target sample above it under maximum interference (10⁶ runs)
   * - Fault response
     - 100 % of injected faults reach state and reaction in budget
   * - ASIL D independence
     - DFA closed; independent path enforces the goal
   * - L3 fail-operational
     - Channel loss → channel B sustains the EOTTI; split-brain → fence or MRM
   * - Security
     - Proxy fuzzing 0 escapes; red team 0 unauthorized actions; CAL-scaled evidence
   * - Model release
     - Exact binary meets ODD / KPI / timing; 0 safety CPU fallback

Trace example for a late perception output:

- **Safety goal**: late or invalid perception must not cause hazardous steering or braking
  assistance.
- **Platform requirement**: :need:`feat_req__ai_platform__deadline_supervision`.
- **Interface fields**: ``state``, ``reason``, ``deadline``, ``t_sensor``, ``data_age``.
- **Mechanism**: local monotonic deadline supervisor, job watchdog, E2E result contract.
- **Verification**: HIL accelerator-stall injection under maximum QM interference.
- **Acceptance**: 100 % detection, reaction inside the FRTI, no unsafe output consumed.

Work products align with ASPICE 4.0 (SYS, SWE, MLE, SUP.11), ISO 26262, ISO 21448,
ISO/PAS 8800 and ISO/SAE 21434.


Proposed Phasing
________________

The capabilities described above are not intended to be built at once. The following order reflects which parts unblock
the others and which parts depend on decisions that are still open:

1. **Inference as a platform service**: the application-facing inference interface, executed through the backend
   abstraction and integrated with the platform lifecycle. Every later capability attaches to this interface.
2. **Model artifact lifecycle**: models as versioned, signed artifacts with rollback, reusing the existing persistency
   and update mechanisms. This can be developed and tested without accelerator hardware.
3. **AI workload observability**: execution metrics such as latency, memory consumption and error rates, reported
   through the existing logging and tracing mechanisms. It provides the measurements the next step depends on.
4. **Resource budgets and arbitration** between QM AI workloads and safety-relevant workloads on a shared accelerator.
   This requires measured timing behaviour on target hardware and is therefore sequenced after the previous steps.
5. **Agent execution and action gateway**: lifecycle of agents and policy evaluation for agent-initiated vehicle
   actions, building on the structured vehicle interface of the GenAI feature.

The reusable, vendor-neutral content for S-CORE is prioritized as follows. Proprietary datasets, hazards and silicon safety
cases stay outside S-CORE.

- **P0**: inference session and result-status interface, model manifest schema, backend capability contract, vocabulary for
  health states and reason codes
- **P1**: resource-admission framework, QNX / Linux reference integration, proxy-fuzzing harness, interference stress-test
  profile (CPU, NPU, DRAM, thermal)
- **P2**: safety-manual template and assumptions of use, secure tool-gateway framework (with the GenAI feature)


GenAI
_____

The platform's support for Generative AI (GenAI) is outlined in a seperate feature request :doc:`./gen_ai/index`.

GenAI workloads are QM workloads on this platform: they are budgeted, can be paused, are never part of the ASIL path and act
only through proposals to the tool gateway.


Requirements
____________

The related requirements can be found in :doc:`requirements/index`.
The assumptions of use for the integrator can be found in :doc:`requirements/aou_req`.


Backwards Compatibility
=======================

Backwards compatibility to current systems is ensured by supporting established frameworks and only providing light weight abstractions and support-components around it.

The existing requirement and interface IDs are kept. Their content is extended and their version is increased.


Security Impact
===============

The AI Platform introduces several new attack surfaces that require security considerationss.
Therefore, the overall security architecture must be revisited in detail to assess and mitigate potential risks.

The following non-complete list highlights a few security considerations per component.

- Inference Backends
   - Ensure that model binaries are verified, authenticated, and integrity-checked before execution
   - Restrict model file loading to trusted paths and signed artifacts to prevent tampering or malicious injection

Further security impact of the extended scope:

- **New assets.** Models, dataset references, runtimes, the time base and update / revert
  commands are TARA assets. Model integrity and AI-path actuation are
  the goals with the highest proposed CAL.
- **Model integrity chain.** Signed packages, minimum security version, TEE decryption,
  read-only mapping and attestation, each with a defined reaction.
- **QM → safety boundary.** Own NPU context, or a fuzzed and quota-limited proxy partition
  (proposed: CAL 3).
- **Agentic AI.** Prompt injection is contained by origin labelling, capability
  permissions, rate limits, a circuit breaker and target-ECU enforcement.
- **Privacy.** Cabin media stays in the vehicle by default. Audit events are hash-chained
  and have retention classes (GDPR / PIPL).
- **Production hardening.** No debug, trace, shell or model-dump tools in the safety image.


Safety Impact
=============

The AI Platform is designed to support both QM and ASIL-B use cases, with a clear separation between safety-relevant and non-safety-relevant functionality.

The following list gives an idea of safety considerations and is not complete. An in-depth safety analysis must be conducted in the future.

- Inference Backends
   - For safety-related features (e.g. perception), inference backends must be certified
   - The backend abstraction layer must be minimal and deterministic to allow safety analysis and independent certification - it must achieve at least the same ASIL-level as the backends
- Data Pipelines
   - GPU-based data flows used in safety functions must ensure determinism, bounded latency, and isolation from non-safety components
   - Zero-copy paths must ensure safe memory access patterns and partitioning

Safety concept summary:

- The S-CORE AI platform is an **ASIL B SEooC**. Items up to ASIL D are supported only by
  allocation and decomposition. The independent element (radar / classical channel,
  external safety MCU, L3 arbitration controller) is outside the HPC and outside the
  S-CORE scope. S-CORE provides the interface hooks and the assumptions of use.
- Safety-relevant behaviour is carried by:

  - the health-state contract,
  - deadline and data-age supervision,
  - supervision independent of the AI path,
  - accelerator FFI,
  - hardware-fault diagnostics,
  - static SAFETY profiles.

- Each element on the ASIL path has an explicit qualification route (hypervisor, QNX,
  runtime / driver / firmware, toolchain). The learned model is argued under ISO/PAS 8800
  and ISO 21448.
- Assumptions of use (FTTI, island capability, SoC QoS / ECC / partitioning) must be
  confirmed per series project.


License Impact
==============


The AI Platform is expected to be implemented primarily using Free and Open Source Software (FOSS), in alignment with the Eclipse Foundation’s licensing principles.

- All new components (e.g. abstraction layers, adapters, GenAI interfaces) developed under this feature shall be licensed under the Apache 2.0 License
- Third-party runtime dependencies such as ONNX Runtime or llama.cpp are also licensed under permissive FOSS licenses (MIT, Apache 2.0), making them compatible with the overall platform license
- Any optional use of proprietary or closed-source AI runtimes (e.g. vendor-specific TensorRT libraries) must be isolated behind the backend abstraction and excluded from the FOSS-licensed deliverables

No additional licensing constraints are introduced by this feature request beyond those already adopted in S-CORE.


How to Teach This
=================

The following sources are recommended for onboarding:

- ONNX Runtime GitHub Repo [#s1]_
- Inference contract and health states, followed by the life of a safety inference in :doc:`architecture/index`
- Overviews of ISO/PAS 8800, ISO 21448 and ISO/SAE 21434 Annex E (CAL)

And of course: Udemy, Youtube, Google, etc.


Rejected Ideas
==============

Dynamic runtime backend selection was rejected to ensure deterministic behavior and reduce runtime complexity, particularly for ASIL-B use cases.
Static backend selection at build time enables better certification and minimizes safety risks.
Policy-based selection is therefore limited to QM profiles.

Direct integration of inference logic into applications without a common abstraction layer was rejected to avoid code duplication, maintain modularity and enable cross-platform backend support.
The adapter-based architecture allows better testability and reuse across QNX and Linux as well has HW platforms.

Defining a platform-owned hardware abstraction layer for AI accelerators was rejected.
Such a layer would duplicate the vendor-provided runtimes (e.g. TensorRT, QNN) and their accelerator-specific
optimizations without adding portability beyond what the backend abstraction already provides,
while creating a dependency on hardware details that change per SoC generation.

A platform-owned compiler and IR stack (e.g. OpenXLA, MLIR, IREE) as the accelerator abstraction was rejected for the same
reason: it would shift the long-term maintenance and safety qualification of a compiler toolchain onto the platform project,
for a portability gain that the vendor runtimes already provide behind the backend abstraction.

The following ideas were also rejected:

.. list-table::
   :header-rows: 1
   :widths: 38 62

   * - Idea
     - Reason for rejection
   * - Claiming ASIL C/D for AI on the HPC
     - The silicon and runtimes typically cannot carry the evidence; decomposition onto independent silicon is used instead
   * - Two neural networks on the same camera frame as decomposition
     - Shared input and toolchain; not evidence of independence without DFA and diversity
   * - AI safety monitor as a second network on the same NPU
     - Re-creates the dependency that the monitor should break
   * - Safety island as L3 arbiter
     - Shares silicon and power with its channel; acts only as a health witness
   * - Per-frame page remapping for zero-copy ownership transfer
     - TLB invalidation on every buffer adds latency on the safety path
   * - CPU fallback for unsupported operators on the ASIL path
     - Unbounded latency (field example: DMS 6 → 85 ms per frame); forbidden and checked at install and load
   * - QM gateway as the enforcement point for AI actions
     - A QM element cannot carry the safety argument; enforcement is in the receiving ECU
   * - Longer sensor integration as a thermal degradation measure
     - Changes the validated configuration; only pre-validated degraded profiles are allowed


Open Issues
===========

- GPU shared memory data pipeline and tight coupling of GPU memory object to vendor specific libraries
- ONNX support on QNX
- S-CORE recording may not capture GPU-to-GPU data flows
- Decide on inference engine for QNX (e.g. ONNX, LiteRT, ExecuTorch)
- Extent of the AI safety layer beyond action validation: action permissions, output validation and audit logging
- Simulation environment for developing and validating AI-based agents before vehicle deployment
- Resource arbitration between QM AI workloads and safety-relevant workloads on a shared accelerator, including admission control and freedom from interference
- Gateway for agent-initiated vehicle actions with a policy evaluation against live vehicle state, beyond the existing action validation
- Integrity split between the QM tool gateway, the ASIL B Action Validator of the GenAI feature and the authorization in the receiving ECU
- Stakeholder requirement for Android as QM environment
- Stakeholder requirement for cybersecurity assurance above CAL 2
- Availability of a vendor safety runtime on QNX and interference mechanism of the accelerator per SoC
- Confirmation of the proposed timing budgets, test intervals and FTTI values by HARA, FMEDA and target measurement
- Decryption of models into accelerator-only protected memory (SoC-specific)
- Boundary between S-CORE content and series-project content, e.g. safety manual template and stress profiles
- Legal and homologation confirmation of regulatory references (EU AI Act, UN R171, UN R157)


Footnotes
=========

.. [#s1] "ONNX Runtime repo", GitHub Microsoft, https://github.com/microsoft/onnxruntime.
.. [#d1] D(D) + QM(D) only where the D(D) path alone enforces the safety goal.

Standards referenced: ISO 26262:2018, ISO 21448:2022, ISO/PAS 8800:2024,
ISO/SAE 21434:2021, ISO 34503, ASAM OpenODD, UN R155 / R156 / R157 / R171,
EU GSR 2019/2144, EU AI Act 2024/1689, ASPICE 4.0 (incl. MLE). Clause references must be
verified against licensed copies.
