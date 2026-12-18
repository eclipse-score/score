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

To activate this feature, use the following feature flag:

``experimental_some-ip-gateway``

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
The application does not need a separate gateway to access SOME/IP services.
The binding allows applications to use the same communication API with different bindings, as determined by deployment configuration.

OEM-specific gateway
^^^^^^^^^^^^^^^^^^^^

An OEM-specific gateway exchanges data between S-CORE applications using IPC and SOME/IP counterparts.
In addition to bridging communication, it can perform OEM-specific processing, such as transforming data, retiming messages or setting diagnostic trouble codes (DTCs).
The user implements and integrates the OEM-specific gateway; it is not supplied by S-CORE.
The OEM defines the gateway's additional behavior to suit its system.

S-CORE reference gateway
^^^^^^^^^^^^^^^^^^^^^^^^

S-CORE provides a reference gateway that bridges IPC and SOME/IP for simple gateway use cases out of the box.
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



For reference purpose, the reference implementation shall use the `vsomeip <https://github.com/COVESA/vsomeip>`_ protocol
implementation that is compatible and complying with the SOME/IP specification from `Open SOME/IP <https://github.com/some-ip-com/open-someip-spec>`_ (:need:`feat_req__some_ip_gateway__someip_protocol`)

Protocol implementations shall be wrapped in an abstraction API, that stays stable and allows implementations may be exchanged, potentially even by binary only libraries.

The feature shall support SOME/IP Events, Fields and Methods.
Gateways shall map these between SOME/IP and IPC as appropriate.

The feature shall support SOME/IP Service Discovery. Please refer to the Service Discovery page for detailed discussions of the gateway use case with IPC-Clients.

..
   # fix #1424 SOME/IP Gateway in lifecycle-management

Processes and life cycle management
-----------------------------------

Processes needed for SOME/IP communication, including those used by a gateway or binding, are subject to S-CORE lifecycle management and health monitoring (see feature Lifecycle).
The gateway must not start its own processes; their launch and monitoring must be configured through lifecycle management.



SOME/IP Security Goals
---------------------

The security approach for SOME/IP communication shall achieve the following security goals:

- access control (:need:`feat_req__com__acl_per_service_instance`)

The relevant service instances shall be defined in the deployment configuration.

- :need:`ACL Placement <feat_req__com__acl_placement>`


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

The gateway shall only forward selective service instances originating from IP addresses configured in an allow-list.
The logic required for this is protocol specific and therefore part of this feature request.

Be aware that an additional security mechanism may be necessary that ensures that IP addresses are not forged. This mechanism is out of scope of this feature.

An access control mechanism is part of a firewall solution, which states that only the traffic defined in the security policy is allowed onto the network and all other traffic must be silently dropped.
Access Control acts on OSI Layer 5-7. It shall fulfill the following:

- What SOME/IP service instances to forward
- What IP address is allowed to offer a SOME/IP service instance
- Configuration of ACL is done at deployment
- Versioning of services
- ACL, or single parameters of it, shall be able to be switched on/off
- It shall be possible to persistently log ACL drop actions

.. note::
  - Checking SOME/IP-SD messages with the ACL is optional because no functional data is transported.
  - SOME/IP-SD messages are not protected as per specification.


.. uml::
   :name: doc__acl_activity_diagram
   :scale: 80
   :align: center
   :caption: Simplified Access Control Activity Diagram

   !include assets/puml-theme-score.puml

   start

   :Ingress SOME/IP;
   :ACL Check;

   if (Packet matches ACL entry?) then (Yes)
      :Process Packet;
   else (No)
      :Log Event;
      if (ACL is active?) then (Yes)
         :Drop Packet;
      else (No)
         :Process Packet;
      endif
   endif

   stop


Safety Impact
=============

SOME/IP stack and underlying OS network stacks are typically QM only. Freedom from interference needs to be respected between
safety classified communication components and the SOME/IP stack. The SOME/IP communication itself needs
to be properly protected by E2E to maintain a safe communication via the grey SOME/IP channel.

End-to-End (E2E) protection with CRC and counters
-------------------------------------------------

Applications communicating over the network may have to protect data with end-to-end protection (E2E), which may involve
CRC-protection and checks, and message counters.

There are several E2E (= End-to-End) profiles, which utilize various CRC routines as part of E2E Protocol Specification, that shall be supported for SOME/IP communication.

Though the implementation of the SOME/IP protocol itself is likely not going to be ASIL-B compliant and have a safety consideration of QM rather,
E2E-checks and protection need to happen in an ASIL-B context. Where a gateway performs these checks as a central service,
the communication channels to that service must be qualified for ASIL-B and protected against data loss / loss of samples.

SOME/IP Events, Methods, and Fields need to be supported with E2E protection.

Please refer to the SOME/IP Gateway architecture for further details.


License Impact
==============

[How could the copyright impacted by the license of the new contribution?]

SOME/IP is a protocol, including applied E2E protection and the according profile (polynom, etc.),
which is defined by multiple organizations, here we refer to the use of `vsomeip <https://github.com/COVESA/vsomeip>`_ implementation that refers to `some-ip.com <https://some-ip.com/>`_ and
the associated protocol specification of `Open SOME/IP <https://github.com/some-ip-com/open-someip-spec>`_.
The feature shall carefully distinguish between the SOME/IP communication stack,
the E2E protection of data, and the integration into S-CORE mw::com.

Anybody requiring specific SOME/IP versions needs to make sure to follow the license conditions and rules of the underlying standards or specifications.

How to Teach This
=================

TBD

