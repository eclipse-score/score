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

OS Requirements
###############

.. document:: OS Requirements
   :id: doc__os_requirements
   :status: draft
   :version: 1
   :safety: ASIL_B
   :security: YES
   :realizes: wp__requirements_feat[version==1]

Generally the OS (as an external SW element) is expected by the S-CORE project to fulfill the following requirements,
defined in the SW-platform assumptions (and partly even in the Stakeholder requirements).

.. feat_req:: POSIX Operating System Compatibility
   :id: feat_req__os__posix_compatibility
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: invalid
   :version: 1
   :covers: aou_req__platform__posix_operating_system[version==1]
   :satisfied_by: feat__os[version==1]

   The operating system used for S-CORE shall comply with
   IEEE Std 1003.1 (2004 Edition or newer).

.. feat_req:: Non-Privileged Process Execution
   :id: feat_req__os__nonroot
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :satisfied_by: feat__os[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0
   :covers: aou_req__os__nonroot[version==1]

   The Operating System shall support the execution of software components
   without root privileges.

.. feat_req:: Safety-Related OS Functions
   :id: feat_req__os__safe_functions
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :satisfied_by: feat__os[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0
   :covers: aou_req__platform__os_safety_functions[version==1]

   The Operating System shall provide an identifiable set of OS functions
   suitable for use by safety-relevant software components.

.. feat_req:: Public OS API
   :id: feat_req__os__public_api
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :satisfied_by: feat__os[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0
   :covers: aou_req__os__public_api[version==1]

   The Operating System shall provide a defined public API for use by
   software components.

.. feat_req:: C++ Standard Library
   :id: feat_req__os__libc
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :derived_from: stkh_req__dev__programming_languages[version==1]
   :satisfied_by: feat__os[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The Operating System shall provide a C++ standard library compatible
   with the C++ language version supported by S-CORE.

..
   - the functional requirements below are matching the OS used - see also :need:`aou_req__platform__safety_matching`
   - the non-functional (integration) requirements below are fulfilled by the OS supplier - see also :ref:`integration_assumptions`

   Integration Requirements
   ========================

   Community Level
   ---------------

   - :need:`aou_req__platform__integration_assistance`
   - :need:`aou_req__platform__os_integration_manual`
   - :need:`aou_req__platform__bug_interface`

   Functional Level
   ----------------

   - :need:`aou_req__platform__bazel_tooling`
   - :need:`aou_req__platform__bug_fixing`

   Certifiable Level
   -----------------

   - :need:`aou_req__platform__levels`
   - :need:`aou_req__platform__safety_aou`
   - :need:`aou_req__platform__safety_functions`
   - :need:`aou_req__platform__safety_anomaly`


   OS Specific Functional Requirements
   ===================================

   - :need:`aou_req__platform__process_isolation`
   - :need:`aou_req__platform__os_safety_functions`
   - :need:`aou_req__platform__posix_operating_system`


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

..
   Generic Assumptions of Use
   ##########################

   .. document:: Operating System Assumptions of Use
      :id: doc__os_aou
      :status: draft
      :version: 1
      :safety: ASIL_B
      :security: YES
      :realizes: wp__requirements_comp[version==1]

   .. aou_req:: No Root Privileges
      :id: aou_req__os__nonroot
      :reqtype: Functional
      :security: YES
      :safety: ASIL_B
      :status: valid
      :version: 1

      No process running on the SW-platform shall request root privileges.

      Note: The root privilege is dangerous for security and safety as it destroys process isolation.

   .. aou_req:: Safe OS Function Use
      :id: aou_req__os__safe_fctn_use
      :reqtype: Functional
      :security: YES
      :safety: ASIL_B
      :status: valid
      :version: 1

      If an application or SW-platform component is safety relevant and uses OS functions, it shall only use the safe functions.

      Note: For checking the "to be expected" safe functions the developer can consider the safe function list
      published by the OS supplier. For QNX this can be found for example in `appendices here <https://fs-products.tuvasi.com/certificates?keywords=Blackberry&productcategory_id=1#prodid_9842>`_ (for one version).

   .. aou_req:: OS Public API Use
      :id: aou_req__os__public_api
      :reqtype: Functional
      :security: YES
      :safety: ASIL_B
      :status: valid
      :version: 1

      All components shall only use the public API of the OS components.

   .. aou_req:: C++ Library Preference
      :id: aou_req__os__cxx_preference
      :reqtype: Functional
      :security: YES
      :safety: ASIL_B
      :status: valid
      :version: 1

      All components should prefer the use of C++ standard lib over the C lib to call a functionality.
      If C lib must be used, it shall not be mixed with C++ lib for the same functionality.

   .. aou_req:: Minimal Process Privileges
      :id: aou_req__os__minimal_privileges
      :reqtype: Functional
      :security: YES
      :safety: ASIL_B
      :status: valid
      :version: 1

      All components shall only use the privileges that are indispensable for their function.

      Note1: OS safety manuals provide lists of allowed and not allowed privileges.

      Note2: One example is the "channel connect" - only IPC connections are allowed which are specified in the architecture.

      Note3: Another example is mmap_peer which would allow accessing other processes memory if wrongly used.

   .. needextend:: c.this_doc() and is_external == False and "__os_" in id
      :+tags: operating_system
