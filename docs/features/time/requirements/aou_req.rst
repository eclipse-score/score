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

Time Feature Assumption of Use Requirements
###########################################

.. document:: Time Assumption of Use Requirements
   :id: doc__feature_time_aou_reqs
   :status: draft
   :version: 1
   :security: NO
   :safety: ASIL_B
   :realizes: wp__requirements_feat_aou[version==1]

Assumptions of Use
==================

.. aou_req:: Vehicle Time gPTP domain configuration
   :id: aou_req__feature_time__veh_domain_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the gPTP domain of the :term:`Vehicle Time` according to the
   project-specific requirements (see :need:`feat_req__time__veh_domain_config`).

   .. note::

      The domain selects the gPTP synchronization domain used for the :term:`Vehicle Time`.

.. aou_req:: Vehicle Time slave port configuration
   :id: aou_req__feature_time__veh_port_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the network interface of the gPTP slave port according to the
   project-specific requirements (see :need:`feat_req__time__veh_gptp_slave`).

   .. note::

      The network interface selects the slave port used to exchange gPTP messages.

.. aou_req:: Local hardware clock configuration
   :id: aou_req__feature_time__veh_hw_clock_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the local hardware clocks that are synchronized to the
   :term:`Vehicle Time` according to the project-specific requirements
   (see :need:`feat_req__time__hw_clock_sync`).

   .. note::

      This selection identifies the local hardware clocks that are synchronized to the :term:`Vehicle Time`.

.. aou_req:: Follow_Up receipt timeout configuration
   :id: aou_req__feature_time__veh_fup_tmo_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the Follow_Up receipt timeout according to the project-specific
   requirements (see :need:`feat_req__time__veh_fup_timeout`).

   .. note::

      The timeout controls how long after the reception of a Sync message its Follow_Up message is awaited.

.. aou_req:: Peer delay request interval configuration
   :id: aou_req__feature_time__veh_pdelay_int_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the Pdelay_Req interval according to the project-specific requirements
   (see :need:`feat_req__time__veh_pdelay_interval`).

   .. note::

      The interval controls the time between consecutive Pdelay_Req messages.

.. aou_req:: Peer delay discard threshold configuration
   :id: aou_req__feature_time__veh_pdelay_disc_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the peer delay discard threshold according to the project-specific
   requirements (see :need:`feat_req__time__veh_pdelay_discard`).

   .. note::

      The threshold controls the calculated peer delay above which a peer delay measurement is discarded.

.. aou_req:: Vehicle Time asCapable evaluation configuration
   :id: aou_req__feature_time__veh_ascapable_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   Where the project requires the gPTP slave port to remain eligible for gPTP communication regardless of the
   peer-delay-based ``asCapable`` result, the system integrator shall disable the ``asCapable`` evaluation.
   Otherwise, the integrator shall leave it enabled (see :need:`feat_req__time__veh_ascapable_config`).

.. aou_req:: Rate correction configuration
   :id: aou_req__feature_time__veh_rate_comp_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall enable or disable rate correction according to the project-specific requirements
   (see :need:`feat_req__time__veh_rate_comp`).

   .. note::

      Rate correction is enabled by default. The system integrator shall disable it only when the
      required synchronization accuracy is met without rate correction
      (see :need:`feat_req__time__veh_sync_accuracy`).

.. aou_req:: Vehicle Time synchronization timeout configuration
   :id: aou_req__feature_time__veh_timeout_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the synchronization timeout period according to the project-specific
   requirements (see :need:`feat_req__time__veh_status_timeout`).

   .. note::

      The period controls how long after the last reception of time synchronization information a timeout is
      indicated if no further information is received.

.. aou_req:: Vehicle Time startup timeout configuration
   :id: aou_req__feature_time__veh_start_tmo_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the startup timeout period according to the project-specific
   requirements (see :need:`feat_req__time__veh_startup_timeout`).

   .. note::

      The period controls how long after the feature starts a timeout is indicated if no time synchronization
      information has been received.

.. aou_req:: Vehicle Time leap to the future threshold configuration
   :id: aou_req__feature_time__veh_leap_fut_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the time leap to the future threshold according to the project-specific
   requirements (see :need:`feat_req__time__veh_status_leap_fut`).

   .. note::

      The threshold controls how far the updated Vehicle Time may be ahead of the time predicted for the Sync
      ingress instant before a time leap to the future is indicated, when leap evaluation is enabled.

.. aou_req:: Vehicle Time leap to the past threshold configuration
   :id: aou_req__feature_time__veh_leap_past_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the time leap to the past threshold according to the project-specific
   requirements (see :need:`feat_req__time__veh_status_leap_past`).

   .. note::

      The threshold controls how far the updated Vehicle Time may be behind the time predicted for the Sync
      ingress instant before a time leap to the past is indicated, when leap evaluation is enabled.

.. aou_req:: Time leap debounce period configuration
   :id: aou_req__feature_time__veh_debounce_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the time leap debounce period after the first synchronization according to
   the project-specific requirements (see :need:`feat_req__time__veh_leap_debounce`).

   .. note::

      The period controls how long leap evaluation is skipped after the first synchronization. With a period
      of zero, only the first synchronization is excluded.

.. aou_req:: Time leap indication healing count configuration
   :id: aou_req__feature_time__veh_heal_count_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the common number of consecutive time synchronization updates required
   to clear each time leap indication according to the project-specific requirements
   (see :need:`feat_req__time__veh_leap_heal` and :need:`feat_req__time__veh_leap_past_heal`).

   .. note::

      The count controls how many consecutive updates without a leap in a given direction clear that direction's
      indication. Both directions use the same configured count, but their progress is counted independently.

.. aou_req:: Time leap evaluation after timeout configuration
   :id: aou_req__feature_time__veh_leap_tmo_config
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure whether the first time synchronization update received after a timeout
   is evaluated for a time leap according to the project-specific requirements
   (see :need:`feat_req__time__veh_leap_after_timeout`).

   .. note::

      This choice controls whether leap evaluation is skipped or performed for the first synchronization update
      received after a timeout.

Vehicle Time Usage
------------------

A Vehicle Time :term:`Snapshot` carries the :term:`Vehicle Time status`, which tells whether its :term:`TimePoint`
is meaningful. The following assumptions describe how the user evaluates it.

.. aou_req:: Elapsed time measurement
   :id: aou_req__feature_time__elapsed_time_clock
   :reqtype: Non-Functional
   :security: NO
   :safety: ASIL_B
   :status: valid
   :version: 1

   The user shall measure elapsed time within one ECU with the :term:`Steady Clock` or the
   :term:`High-Resolution Steady Clock`.

   .. note::

      The :term:`Vehicle Time`, the :term:`Absolute Time` and the :term:`System Clock` are not :term:`monotonic`;
      a time synchronization update or a setting of the clock may decrease them.

.. aou_req:: Vehicle Time status evaluation
   :id: aou_req__feature_time__veh_status_eval
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :status: valid
   :version: 1

   The user shall use a :term:`TimePoint` only if the :term:`Vehicle Time status` of the same :term:`Snapshot`
   fulfils the requirements of the user's use case.

Absolute Time Integration
-------------------------

.. aou_req:: Absolute Time sample scale
   :id: aou_req__feature_time__abs_sample_scale
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall ensure that each :term:`Absolute Time sample` provided to :term:`score::time` is
   expressed as :term:`Unix time`. If a source uses another time scale, the integration shall convert it to Unix
   time before delivery according to a defined conversion policy, including its leap-second handling.

.. aou_req:: Absolute Time qualifier evaluation
   :id: aou_req__feature_time__abs_qual_eval
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid
   :version: 1

   The user shall use an :term:`Absolute Time` :term:`TimePoint` only if the :term:`accuracy qualifier` and the
   :term:`security qualifier` of the same :term:`Snapshot` fulfil the requirements of the user's use case.

   .. note::

      The security qualifier depends on external conditions, e.g. the connectivity to a secure time source.

.. aou_req:: Absolute Time accuracy validity period configuration
   :id: aou_req__feature_time__abs_acc_period_config
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the period after which the accuracy qualifier of the Absolute Time
   indicates "Inaccuracy not available" according to the project-specific requirements
   (see :need:`feat_req__time__abs_acc_degrade`).

   .. note::

      The period controls how long after the last Absolute Time sample was processed the accuracy qualifier
      changes to "Inaccuracy not available".

.. aou_req:: Absolute Time security degradation period configuration
   :id: aou_req__feature_time__abs_sec_period_config
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the period after which the security qualifier "Time very trustworthy"
   degrades to "Time trustworthy" according to the project-specific requirements
   (see :need:`feat_req__time__abs_sec_degrade`).

   .. note::

      The period controls how long after the last sample with "Time very trustworthy" was processed the security
      qualifier degrades to "Time trustworthy".

.. aou_req:: Single System Clock writer
   :id: aou_req__feature_time__sys_single_writer
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid
   :version: 1

   After :term:`score::time` has started System Clock synchronization (unless disabled, see
   :need:`feat_req__time__sys_clock_sync_disable`), the system integrator shall ensure that no other software sets or
   adjusts the :term:`System Clock`.

.. aou_req:: Initial time configuration
   :id: aou_req__feature_time__sys_default_config
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall configure the project-specific initial time used by the :term:`score::time` feature
   to initialize :term:`Absolute Time` and, when System Clock synchronization is not disabled
   (see :need:`feat_req__time__sys_clock_sync_disable`) and no Absolute Time of the previous :term:`ECU lifecycle`
   is available, the :term:`System Clock` during startup
   (see :need:`feat_req__time__abs_initial_value`, :need:`feat_req__time__sys_clock_set_startup`).

.. aou_req:: System Clock setting threshold configuration
   :id: aou_req__feature_time__sys_threshold_config
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid
   :version: 1

   When System Clock synchronization is not disabled (see :need:`feat_req__time__sys_clock_sync_disable`), the system
   integrator shall configure, according to the project-specific requirements, the maximum absolute difference between
   the :term:`System Clock` and the :term:`Absolute Time` that is left unchanged (see
   :need:`feat_req__time__sys_clock_set`).

.. aou_req:: System Clock maximum inaccuracy configuration
   :id: aou_req__feature_time__sys_min_acc_config
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid
   :version: 1

   When System Clock synchronization is not disabled (see :need:`feat_req__time__sys_clock_sync_disable`), the system
   integrator shall configure the maximum inaccuracy of the Absolute Time for setting the System Clock according to the
   project-specific requirements (see :need:`feat_req__time__sys_clock_set`).

.. aou_req:: System Clock minimum security level configuration
   :id: aou_req__feature_time__sys_min_sec_config
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid
   :version: 1

   When System Clock synchronization is not disabled (see :need:`feat_req__time__sys_clock_sync_disable`), the system
   integrator shall configure the minimum security level of the Absolute Time for setting the System Clock according to
   the project-specific requirements (see :need:`feat_req__time__sys_clock_set`).

Persistent Storage
------------------

.. aou_req:: Storage of retained data
   :id: aou_req__feature_time__retained_data_storage
   :reqtype: Non-Functional
   :security: YES
   :safety: QM
   :status: valid
   :version: 1

   The system integrator shall provide persistent storage for the data retained by :term:`score::time` that keeps
   the data from one :term:`ECU lifecycle` to the next and protects it against unauthorized modification
   (see :need:`feat_req__time__veh_pdelay_retain`, :need:`feat_req__time__abs_retain`).

   .. note::

      A modified retained Absolute Time can move the :term:`System Clock` at startup.
