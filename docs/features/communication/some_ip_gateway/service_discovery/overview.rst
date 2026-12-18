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

.. _some_ip_service_discovery:

SOME/IP Service Discovery
#########################

.. toctree::
   :titlesonly:

   index

Service discovery makes configured services available to local applications and SOME/IP network participants.
It must comply with the `Open SOME/IP Service Discovery specification <https://github.com/some-ip-com/open-someip-spec>`_.
For both the binding and gateway use cases, deployment identifies the services provided and required and their
communication settings.
Availability changes, including withdrawal or loss of a service, must be reflected for the affected consumers.

Binding
========

An application provides or searches for services through the binding-agnostic communication API.
The SOME/IP binding makes configured local services discoverable on the network and exposes matching remote services
to the application.
Applications receive service availability through the communication API without a separate gateway application.
The `SOME/IP element documentation <https://github.com/eclipse-score/communication/blob/main/score/someip/doc/index.rst>`_
describes the current implementation and its limitations.

Gateway
========

A gateway discovers configured local IPC services and makes them discoverable to network participants.
It also makes matching remote SOME/IP services available to local IPC applications.
The reference and OEM-specific gateways follow this role, while the user is responsible for implementing and integrating
an OEM-specific gateway.
:ref:`Gateway service discovery design considerations <some_ip_gateway_service_discovery>` provide an earlier
gateway-specific example without prescribing the binding's design.
The diagrams and implementation choices may not reflect the current implementation.
