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

The following protocol, service discovery and E2E requirements apply to SOME/IP communication in both the binding
and gateway use cases. The plug-in interface requirements below are specific to the gateway.
Existing Communication requirements also cover the :need:`binding-agnostic API <feat_req__com__binding_agnostic_api>`,
:need:`multi-binding support <feat_req__com__multi_binding_support>`,
:need:`deployment configuration <feat_req__com__multi_binding_depl>` and
:need:`service discovery <feat_req__com__service_discovery>`.

Functional Requirements
=======================

.. feat_req:: Plug-In-IFC for SOME/IP protocol stacks
   :id: feat_req__some_ip_gateway__stack_plugin_ifc
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__communication__extensible_external[version==1], stkh_req__communication__technologies[version==1], stkh_req__communication__someip[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The SOME/IP Gateway shall support an interface to plug-in a SOME/IP stack implementation.

.. feat_req:: Plug-In-IFC for End-to-End protection modules
   :id: feat_req__some_ip_gateway__e2e_plugin_ifc
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__communication__safe[version==1]
   :satisfied_by: feat__com_communication[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The SOME/IP Gateway shall support an interface to plug-in a E2E protection service implementation.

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

   The SOME/IP protocol implementation shall be fully compatible and complying with the SOME/IP protocol specification from `Open SOME/IP <https://github.com/some-ip-com/open-someip-spec>`_.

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

   The E2E protection implementation shall be fully compatible and complying with the E2E protocol specification from `some-ip.com <https://some-ip.com/>`_.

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

   The Service Discovery implementation shall be fully compatible and complying with the SOME/IP service discovery specification from `Open SOME/IP <https://github.com/some-ip-com/open-someip-spec>`_.
