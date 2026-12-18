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

   # #914 Feature Request for SOME/IP Gateway

.. _some_ip_gateway_feature:

SOME/IP Communication
###########################

.. document:: SOME_IP-Gateway
   :id: doc__some_ip_gateway
   :status: valid
   :version: 1
   :safety: ASIL_B
   :tags: contribution_request, feature_request
   :security: YES
   :realizes: wp__feat_request[version==1]


.. toctree::
   :hidden:

   architecture/index.rst
   requirements/index.rst
   service_discovery/index.rst


Feature flag
============

To activate the gateway feature, use the following feature flag:

``experimental_some-ip-gateway``

The SOME/IP binding is enabled separately; see the `communication middleware feature flags
<https://github.com/eclipse-score/communication/blob/main/score/mw/com/README.md#feature-flags>`_.

Abstract
========

This feature describes SOME/IP communication between S-CORE applications and external devices or counterparts.
It supports direct communication through a SOME/IP binding as well as gateway-based communication.

This feature request includes:
  - A SOME/IP binding for applications using the communication API
  - Support for user-implemented and integrated OEM-specific gateways with application-specific processing
  - An S-CORE reference gateway for simple use cases and as an example for gateway implementations
  - Integration of service discovery and End-to-End protection

Use cases
---------

SOME/IP binding
^^^^^^^^^^^^^^^

An application uses the communication API to exchange data with SOME/IP counterparts through a SOME/IP binding.
It can provide services to the network and consume services offered by remote participants without a separate gateway application.
The binding handles the adaptation between application data and the SOME/IP representation.
Deployment configuration selects the binding and identifies the services used or provided by the application.
This allows application developers to use the same communication API as for IPC.

OEM-specific gateway
^^^^^^^^^^^^^^^^^^^^

An OEM-specific gateway exchanges data between S-CORE applications using IPC and SOME/IP counterparts.
It can expose local services to the network and make remote services available locally, according to deployment configuration.
In addition to bridging communication, it can perform OEM-specific processing, such as transforming data, retiming messages or setting diagnostic trouble codes (DTCs).
The user implements and integrates the OEM-specific gateway; it is not supplied by S-CORE.
The OEM defines the gateway's additional behavior to suit its system.

S-CORE reference gateway
^^^^^^^^^^^^^^^^^^^^^^^^

S-CORE provides a reference gateway that bridges IPC and SOME/IP in both directions for simple gateway use cases out of the box.
It uses deployment configuration to determine which services are exposed and provides the data adaptation needed for bridging.
It also demonstrates how a gateway can be implemented using S-CORE, serving as a starting point for OEM-specific solutions.
It is not intended to prescribe or replace OEM-specific gateway logic.

.. _Motivation:

Motivation
==========

S-CORE is targeting high-performance automotive systems with safety impact. Applications integrated on S-CORE will be distributed across multiple processes and frameworks (like FEO)
that schedule software components (i.e. activities) with the need to exchange data.
For data-exchange between applications the IPC feature is providing high-speed communication capabilities.
Communication with the rest of the vehicle or sensors may instead require the SOME/IP protocol.
Depending on the use case, applications need either direct SOME/IP access or a gateway that bridges communication and can apply additional processing.

For software component developers it should be unrecognized that data is originated from a SOME/IP communication channel, the data should be provided with the same API as in IPC.
Nonetheless integrators and architects will have to configure the system to receive or send data over SOME/IP.


.. _Rationale:

Rationale
==========

SOME/IP and IPC use different communication mechanisms and data representations.
The SOME/IP binding makes SOME/IP communication available through the communication API.
For gateway use cases, a gateway participates in both IPC and SOME/IP and bridges the two contexts.
Depending on the use case, it may also map or transform data, filter traffic or apply other processing.
The reference gateway covers simple bridging needs, while an OEM-specific gateway can provide behavior tailored to an OEM.


This module shall fulfill the following requirements:
 - Multi-Binding support - :need:`feat_req__com__multi_binding_support`
 - binding agnostic API - :need:`feat_req__com__binding_agnostic_api`
 - deployment configuration - :need:`feat_req__com__multi_binding_depl`


.. _Specification:

Specification
=============

The requirements from Communication generally apply to SOME/IP communication.
The existing :ref:`gateway architecture <some_ip_gateway_architecture>` describes a gateway-based approach;
it does not prescribe the architecture of the SOME/IP binding or the additional behavior of an OEM-specific gateway.


SOME/IP protocol implementation
-------------------------------



The SOME/IP implementation uses the lg-someip stack integrated into S-CORE and shall comply with the SOME/IP specification from
`Open SOME/IP <https://github.com/some-ip-com/open-someip-spec>`_ (:need:`feat_req__some_ip_gateway__someip_protocol`)

Protocol implementations shall be wrapped in an abstraction API, that stays stable and allows implementations may be exchanged, potentially even by binary only libraries.

Communication and deployment
----------------------------

The feature shall support SOME/IP Events, Fields and Methods for both the binding and gateway use cases.
The binding adapts application data to and from the SOME/IP representation; gateways adapt data between IPC and SOME/IP.
Deployment configuration identifies the services and communication settings needed for each use case.

The feature shall support SOME/IP Service Discovery for services provided and consumed through either use case.
This includes making service availability known to the relevant local applications and network participants.
The :ref:`gateway service discovery page <some_ip_gateway_service_discovery>` discusses the gateway use case in more detail.

..
   # fix #1424 SOME/IP Gateway in lifecycle-management

Processes and life cycle management
-----------------------------------

Processes needed for either use case are subject to S-CORE lifecycle management and health monitoring (see feature Lifecycle).
A gateway must not start its own processes; their launch and monitoring must be configured through lifecycle management.



SOME/IP Security Goals
---------------------

The security approach for SOME/IP communication shall achieve the following security goals:

- access control (:need:`feat_req__com__acl_per_service_instance`)
- :need:`ACL Placement <feat_req__com__acl_placement>`

These goals apply to both binding and gateway use cases.
The relevant service instances shall be defined in the deployment configuration.


Backwards Compatibility
=======================

As there is currently no previous solution for gateways in S-CORE, no backwards compatibility is required for the gateway.
Subsequent changes to the SOME/IP communication feature shall keep the API stable where possible and introduce breaking APIs only with approval from tech lead circle.
Applications shall stay stable on API layer, need to recompile is acceptable.

Security Impact
===============

Be aware, communication with SOME/IP generally is considered to be not secure. Integrators may apply measures that are outside the
scope of this feature to secure the communication (IPsec, MACsec, ...).

.. note::
   it is expected that a feature request for crypto and security will cover the necessary measures.
   `Feature Request for Security & Crypto <https://github.com/eclipse-score/score/issues/905>`_


Access Control List (ACL)
-------------------------

Access control limits communication according to the deployed security policy.
For the binding, access control applies to the services used or provided by applications.
For gateways, the ACL shall only allow forwarding of selected service instances from IP addresses in an allow-list.
The deployment configuration shall support service versioning and switching ACL checks or individual parameters on or off.
Disallowed traffic shall be silently dropped when the ACL is active, and ACL drop actions shall be persistently loggable.

IP addresses alone do not prevent forgery; additional protection may be needed outside this feature.
Checking SOME/IP Service Discovery messages against the ACL is optional; they do not carry functional data and are not protected as per the specification.


Safety Impact
=============

For both use cases, the SOME/IP stack and underlying OS network stacks are typically QM only.
Freedom from interference needs to be respected between safety classified communication components and the SOME/IP stack.
SOME/IP communication needs appropriate End-to-End (E2E) protection to maintain safe communication over the network.

End-to-End (E2E) protection with CRC and counters
-------------------------------------------------

E2E protection and checking shall be supported for SOME/IP Events, Methods and Fields in both use cases.
The feature shall support the applicable E2E profiles, including their integrity and sequence checks.
Protection and checking for ASIL-B communication must take place in an ASIL-B context, even when the SOME/IP stack is QM.
Where a gateway provides E2E checks as a central service, channels to that service must be qualified for ASIL-B and protected against data loss / loss of samples.
The :ref:`gateway architecture <some_ip_gateway_architecture>` discusses E2E considerations for the gateway use case.


License Impact
==============

[How could the copyright impacted by the license of the new contribution?]

SOME/IP is a protocol, including applied E2E protection and the according profile (polynom, etc.),
which is defined by multiple organizations. The feature uses the lg-someip stack and refers to the
`Open SOME/IP <https://github.com/some-ip-com/open-someip-spec>`_ protocol specification.
The feature shall carefully distinguish between the SOME/IP communication stack,
the E2E protection of data, and the integration into S-CORE mw::com.

Anybody requiring specific SOME/IP versions needs to make sure to follow the license conditions and rules of the underlying standards or specifications.

How to Teach This
=================

TBD

