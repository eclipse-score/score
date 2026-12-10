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

Module Documents Orchestrator
#############################


.. toctree::
   :maxdepth: 1
   :glob:

   manual/index.rst
   safety_mgt/index.rst
   verification/module_verification_report.rst
   release/release_note.rst

.. mod:: Orchestrator
   :id: mod__orchestrator
   :includes: comp__orchestrator
   :status: valid
   :maturity: experimental
   :version: 1
   :safety: ASIL_B
   :security: YES

The executor of the orchestration feature is not part of this module. It is implemented by
Kyron and documented there as the module ``mod__kyron``, see the
`Kyron documentation <https://eclipse-score.github.io/kyron/main/>`_. Its safety
classification is recorded in the Kyron module safety plan. Its requirements derive from the
executor feature requirements of :need:`feat__orchestration`.

.. mod_view_sta:: Orchestrator
   :id: mod_view_sta__orch__orchestrator
   :version: 1
   :includes: comp__orchestrator

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_module(need(), needs) }}
