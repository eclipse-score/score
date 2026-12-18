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

SOME/IP Communication Requirements
##################################

The shared requirements apply to the SOME/IP binding and the S-CORE gateway.
The gateway requirements distinguish the S-CORE gateway from gateways implemented and integrated by users.
Existing Communication requirements also cover the :need:`binding-agnostic API <feat_req__com__binding_agnostic_api>`,
:need:`multi-binding support <feat_req__com__multi_binding_support>`,
:need:`deployment configuration <feat_req__com__multi_binding_depl>` and
:need:`service discovery <feat_req__com__service_discovery>`, as well as
:need:`access control per service instance <feat_req__com__acl_per_service_instance>`.

Functional Requirements
=======================

Binding
-------

.. feat_req:: Providing SOME/IP services through the binding
   :id: feat_req__someip__binding_provide
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The SOME/IP binding shall enable applications to provide configured services to SOME/IP network participants
   through the binding-agnostic communication API.

.. feat_req:: Consuming SOME/IP services through the binding
   :id: feat_req__someip__binding_consume
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The SOME/IP binding shall enable applications to consume configured services offered by SOME/IP network participants
   through the binding-agnostic communication API.

Gateway
-------

.. feat_req:: Exposing local services through the S-CORE gateway
   :id: feat_req__someip__gateway_expose_local
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The S-CORE gateway shall bridge communication between configured local IPC services and their SOME/IP consumers.

.. feat_req:: Exposing remote services through the S-CORE gateway
   :id: feat_req__someip__gateway_expose_remote
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The S-CORE gateway shall bridge communication between configured remote SOME/IP services and their local IPC consumers.

.. feat_req:: Support for user-implemented gateways
   :id: feat_req__someip__user_gateway
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__communication__extensible_external[version==1], stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The communication framework shall allow a user-implemented gateway to provide and consume services using
   IPC and SOME/IP through the binding-agnostic communication API.

.. feat_req:: SOME/IP protocol stack plug-in interface
   :id: feat_req__some_ip_gateway__stack_plugin_ifc
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__communication__extensible_external[version==1], stkh_req__communication__technologies[version==1], stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The S-CORE gateway shall provide an interface through which a SOME/IP stack implementation can be plugged in.

.. feat_req:: E2E protection service plug-in interface
   :id: feat_req__some_ip_gateway__e2e_plugin_ifc
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__safe[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The S-CORE gateway shall provide an interface through which an E2E protection service implementation can be plugged in.

Shared communication
--------------------

.. feat_req:: SOME/IP communication elements
   :id: feat_req__someip__communication_elements
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The SOME/IP binding and the S-CORE gateway shall support communication using SOME/IP events, fields and methods.

.. feat_req:: SOME/IP service availability
   :id: feat_req__someip__service_availability
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The SOME/IP binding and the S-CORE gateway shall make changes in the availability of configured remote SOME/IP
   services known to the affected local consumers.

.. feat_req:: E2E protection for SOME/IP communication
   :id: feat_req__someip__e2e_protection
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__safe[version==1], stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The SOME/IP binding and the S-CORE gateway shall support E2E protection for SOME/IP events, fields and methods.

.. feat_req:: E2E checking for SOME/IP communication
   :id: feat_req__someip__e2e_checking
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__safe[version==1], stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The SOME/IP binding and the S-CORE gateway shall support E2E checking for SOME/IP events, fields and methods.

.. feat_req:: E2E safety context
   :id: feat_req__someip__e2e_safety_context
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__safe[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   For ASIL-B SOME/IP communication, E2E protection and checking shall be performed in an ASIL-B context.

.. feat_req:: Compatibility with Open SOME/IP Protocol Specification
   :id: feat_req__some_ip_gateway__someip_protocol
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__technologies[version==1], stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The SOME/IP protocol implementation used by the binding and gateway shall comply with the SOME/IP protocol
   specification from `Open SOME/IP <https://github.com/some-ip-com/open-someip-spec>`_.

.. feat_req:: Compatibility with some-ip.com E2E Protocol Specification
   :id: feat_req__some_ip_gateway__e2e_specs
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__technologies[version==1], stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The E2E protection implementation used for the binding and gateway shall comply with the E2E protocol specification
   from `some-ip.com <https://some-ip.com/>`_.

.. feat_req:: Compatibility with Open SOME/IP Service Discovery Protocol Specification
   :id: feat_req__some_ip_gateway__someip_sd_protocol
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__technologies[version==1], stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The service discovery implementation used by the binding and gateway shall comply with the SOME/IP service discovery
   specification from `Open SOME/IP <https://github.com/some-ip-com/open-someip-spec>`_.
