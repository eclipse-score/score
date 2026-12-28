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

AI Platform Assumption of Use Requirements
##########################################

.. document:: AI Platform Assumption of Use Requirements
   :id: doc__ai_platform_aou_requirements
   :status: draft
   :version: 1
   :security: YES
   :safety: ASIL_B
   :realizes: wp__requirements_feat_aou[version==1]
   :tags: ai-platform

The AI Platform is developed as a Safety Element out of Context (SEooC). The following assumptions have to be fulfilled by
the system integrator, the application or the model supplier.


.. aou_req:: Timing Budget from HARA
   :id: aou_req__ai_platform__timing_budget
   :reqtype: Non-Functional
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1

   The system integrator shall derive FTTI, EOTTI and safe states of each vehicle function that uses inference results from
   the HARA and confirm that the sum of platform fault detection time, platform fault reaction time and function reaction
   time is below the FTTI.

.. aou_req:: Evaluation of the Health State
   :id: aou_req__ai_platform__health_state_use
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1

   The application shall evaluate health state, data age and model identity of each inference result before use and shall not
   use a result that is INVALID or LOST.

.. aou_req:: Decomposition above ASIL B
   :id: aou_req__ai_platform__decomposition
   :reqtype: Non-Functional
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1

   The system integrator shall allocate safety goals above ASIL B to a decomposition with an independent element outside the
   HPC and confirm the independence by a dependent failure analysis.

   Note: Hardware metrics are evaluated at the original ASIL of the safety goal.

.. aou_req:: Independent Supervisor
   :id: aou_req__ai_platform__supervisor
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1

   The system integrator shall provide a supervisor that is independent of the AI execution path, evaluates the job records of
   the platform and initiates the safe state within the fault reaction time.

   Note: The supervisor is a safety island or an external safety MCU, depending on the capability stated in its safety manual.

.. aou_req:: Hypervisor and Partitioning
   :id: aou_req__ai_platform__partitioning
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1

   The system integrator shall use a hypervisor qualified for the highest allocated integrity and configure it to isolate
   memory, DMA, interrupts and memory bandwidth of the safety partition from the QM partitions.

.. aou_req:: Accelerator Safety Capabilities
   :id: aou_req__ai_platform__accelerator_caps
   :reqtype: Non-Functional
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1

   The system integrator shall confirm with the safety manual of the SoC that error correction, partitioning or time-window
   operation, context reset and diagnostic coverage of the accelerator meet the allocated integrity.

.. aou_req:: Validation of the Deployed Model
   :id: aou_req__ai_platform__model_validation
   :reqtype: Non-Functional
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1

   The model supplier shall provide ODD, dataset, KPI and target-validation evidence for the exact deployed model artifact and
   repeat the target validation after each change of compiler, quantizer, runtime, driver, firmware or backend.

.. aou_req:: Authorization in the Receiving ECU
   :id: aou_req__ai_platform__target_ecu_auth
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1

   The ECU that receives an AI-proposed vehicle action shall authorize the action based on its own signals before execution.

.. aou_req:: Protected Vehicle Links
   :id: aou_req__ai_platform__protected_links
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1

   The system integrator shall protect the authenticity and integrity of the time base and of vehicle signals that AI
   workloads can trigger.

.. aou_req:: Release Keys and Update Chain
   :id: aou_req__ai_platform__release_keys
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1

   The system integrator shall operate the signing keys for model packages and deliver model updates and revert commands only
   through the software update management system of the vehicle.

.. aou_req:: Required CAL from TARA
   :id: aou_req__ai_platform__required_cal
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall determine the required CAL of each cybersecurity goal in the TARA and use an AI platform
   component only for goals whose required CAL does not exceed the CAL declared for this component.
