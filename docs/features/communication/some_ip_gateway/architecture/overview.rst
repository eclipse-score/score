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

.. _some_ip_communication_architecture:

SOME/IP Communication Architecture
##################################

.. toctree::
   :titlesonly:

   index

The feature supports two ways to connect S-CORE applications to SOME/IP participants.
Both use the binding-agnostic communication API and the SOME/IP functionality integrated into S-CORE.
Deployment configuration determines the services and communication path used.

Binding
========

An application uses the SOME/IP binding to provide or consume services on the network through the communication API.
The binding adapts application data to and from the SOME/IP representation and participates in service discovery.
No separate gateway application is needed.
The `SOME/IP element documentation <https://github.com/eclipse-score/communication/blob/main/score/someip/doc/index.rst>`_
describes the current implementation and its limitations.

Gateway
========

A gateway connects local IPC services to SOME/IP services on the network.
It participates in both communication contexts, adapts data between them and makes configured services available across the boundary.
The S-CORE reference gateway covers simple bridging; an OEM-specific gateway is implemented and integrated by the user
and may apply additional processing.
:ref:`Gateway design considerations <some_ip_gateway_architecture>` describe an earlier gateway-specific design.
Its diagrams and stack references may not reflect the current implementation.

Shared considerations
=====================

Both approaches use service discovery to make configured services available and report changes in availability.
They must support the feature's deployment, access-control and safety requirements.
The SOME/IP protocol implementation uses the lg-someip stack integrated into S-CORE.

For safety-related communication, E2E protection and checking must be performed in an appropriate safety context,
even when the SOME/IP stack or network is not safety qualified.
Applications need sufficient E2E status information to assess received data.
The placement of protection, checks and application responsibilities depends on the communication path and safety concept;
gateway-specific allocations do not prescribe those of the binding.
