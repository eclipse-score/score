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
.. _os_architecture:

OS Architecture
###############

.. document:: OS Architecture
   :id: doc__os_architecture
   :status: draft
   :version: 1
   :safety: ASIL_B
   :security: YES
   :realizes: wp__feature_arch[version==1]

OS Feature
-----------

.. feat:: OS
   :id: feat__os
   :security: YES
   :safety: ASIL_B
   :status: valid
   :version: 1

Logical Interfaces
------------------

libc
^^^^

.. logic_arc_int:: fcntl
   :id: logic_arc_int__os__fcntl
   :included_by: feat__os
   :security: YES
   :safety:  ASIL_B
   :status: invalid
   :version: 1

   File Control

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_interface(need(), needs) }}

.. logic_arc_int_op:: Open
   :id: logic_arc_int_op__os__open
   :security: YES
   :safety:  ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__fcntl

.. logic_arc_int_op:: POSIX fallocate
   :id: logic_arc_int_op__os__fallocate
   :security: YES
   :safety:  ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__fcntl

.. logic_arc_int_op:: Flock
   :id: logic_arc_int_op__os__flock
   :security: YES
   :safety:  ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__fcntl

.. logic_arc_int:: mman
   :id: logic_arc_int__os__mman
   :included_by: feat__os
   :security: YES
   :safety:  ASIL_B
   :status: invalid
   :version: 1

   Memory Mapping

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_interface(need(), needs) }}

.. logic_arc_int_op:: SHM Open
   :id: logic_arc_int_op__os__shm_open
   :security: YES
   :safety:  ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__mman

.. logic_arc_int_op:: SHM Unlink
   :id: logic_arc_int_op__os__shm_unlink
   :security: YES
   :safety:  ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__mman

.. logic_arc_int:: stat
   :id: logic_arc_int__os__stat
   :included_by: feat__os
   :security: YES
   :safety: ASIL_B
   :status: invalid
   :version: 1

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_interface(need(), needs) }}

.. logic_arc_int_op:: fstat
   :id: logic_arc_int_op__os__fstat
   :security: YES
   :safety:  ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__stat

.. logic_arc_int_op:: mkdir
   :id: logic_arc_int_op__os__mkdir
   :security: YES
   :safety:  ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__stat

.. logic_arc_int_op:: chmod
   :id: logic_arc_int_op__os__chmod
   :security: YES
   :safety:  ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__stat

.. logic_arc_int_op:: fchmod
   :id: logic_arc_int_op__os__fchmod
   :security: YES
   :safety:  ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__stat

.. logic_arc_int_op:: umask
   :id: logic_arc_int_op__os__umask
   :security: YES
   :safety:  ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__stat

.. logic_arc_int_op:: fcomask
   :id: logic_arc_int_op__os__fcomask
   :security: YES
   :safety:  ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__stat

.. logic_arc_int:: unistd
   :id: logic_arc_int__os__unistd
   :included_by: feat__os
   :security: YES
   :safety: ASIL_B
   :status: invalid
   :version: 1

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_interface(need(), needs) }}

.. logic_arc_int_op:: fork
   :id: logic_arc_int_op__os__fork
   :security: YES
   :safety:  ASIL_B
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__unistd


libcpp
^^^^^^

.. logic_arc_int:: Library headers
   :id: logic_arc_int__os__libcpp
   :included_by: feat__os
   :security: YES
   :safety: ASIL_B
   :status: invalid
   :version: 1

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_interface(need(), needs) }}

message_passing
^^^^^^^^^^^^^^^

.. logic_arc_int:: OS::Message Passing
   :id: logic_arc_int__os__message_passing
   :security: YES
   :safety: ASIL_B
   :status: invalid
   :version: 1
   :included_by: feat__os

   .. needarch::
      :scale: 50
      :align: center

      {{ draw_interface(need(), needs) }}

.. logic_arc_int_op:: Reply
   :id: logic_arc_int_op__os__reply
   :security: YES
   :safety: QM
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__message_passing

.. logic_arc_int_op:: Notify
   :id: logic_arc_int_op__os__notify
   :security: YES
   :safety: QM
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__message_passing

.. logic_arc_int_op:: RequestDisconnect
   :id: logic_arc_int_op__os__requestdisconnect
   :security: YES
   :safety: QM
   :status: valid
   :version: 1
   :included_by: logic_arc_int__os__message_passing
