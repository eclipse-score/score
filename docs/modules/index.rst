..
   # *******************************************************************************
   # Copyright (c) 2024 Contributors to the Eclipse Foundation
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

.. _modules:

Modules
=======

A **Module** is an independently developed and released architectural building
block consisting of one or more components that contribute to the realization
of one or more :ref:`features <features>` of the platform.

A module is developed, built, verified, versioned, and released from its
corresponding module repository.

For further explanation of the relationship between features, modules, and
components, see the `Building Blocks Concept
<https://eclipse-score.github.io/process_description/main/general_concepts/score_building_blocks_concept.html>`_.


Module Ownership
----------------

The entries on this page provide an overview of the software modules
developed as part of S-CORE and links to their current development
documentation.

The authoritative specification of a module, including its requirements,
architecture, design, implementation, and verification evidence, is
maintained in the respective module repository.

Module Traceability
-------------------

Module repositories depend on the S-CORE platform repository to establish
traceability to platform requirements and architecture.

The S-CORE platform repository does not depend on module repositories.
References from the platform documentation to module documentation are
therefore provided as links to the published documentation.

Module Documentation
--------------------

The following modules are currently part of the S-CORE development
architecture. The links below refer to the development documentation generated
from the respective ``main`` branch.

.. Create an automatism to reference Modules and their status in score_platform: https://github.com/eclipse-score/score/issues/3561


.. list-table:: S-CORE Modules
   :header-rows: 1

   * - Module
     - Status

   * - AI Platform
     - tbd

   * - `Baselibs <https://eclipse-score.github.io/baselibs/main/module/index.html>`_
     - tbd

   * - `Communication <https://eclipse-score.github.io/score/modules/temp_communication/index.html>`_
     - tbd

   * - Config Management
     - tbd

   * - `Crypto <https://eclipse-score.github.io/crypto/main/docs/module/index.html>`_
     - tbd

   * - Daal
     - tbd

   * - `Diagnostics <https://eclipse-score.github.io/diagnostics/main/module/index.html>`_
     - tbd

   * - Feo
     - tbd

   * - Kyron
     - tbd

   * - `Lifecycle <https://eclipse-score.github.io/lifecycle/main/module/index.html>`_
     - tbd

   * - `Logging <https://eclipse-score.github.io/logging/main/module/index.html>`_
     - tbd

   * - Orchestrator
     - tbd

   * - `Persistency <https://eclipse-score.github.io/persistency/main/module/index.html>`_
     - tbd

   * - `Time <https://eclipse-score.github.io/time/main/module/index.html>`_
     - tbd

   * - `External OS <https://eclipse-score.github.io/score/main/modules/external_os/index.html>`_
     - tbd



.. Future Automated
  .. needtable::
     :style: table
     :types: mod
     :columns: id;status
     :filter: id != "mod__example_feature_archex_module_1"


.. toctree::
   :maxdepth: 1
   :glob:
   :hidden:

   ./*/index
