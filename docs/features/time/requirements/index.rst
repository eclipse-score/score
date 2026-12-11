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

Requirements
############

.. document:: Time Requirements
   :id: doc__feature_time_requirements
   :status: draft
   :version: 1
   :safety: ASIL_B
   :security: NO
   :realizes: wp__requirements_feat[version==1]

Vehicle Time
============

Synchronization
---------------

.. feat_req:: Vehicle Time synchronization
   :id: feat_req__time__vehicle_time_sync
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 2
   :valid_from: v1.0.0

   The :term:`score::time` feature shall synchronize the :term:`Vehicle Time` to the :term:`Grand Master` using :term:`gPTP` (:term:`IEEE 802.1AS-2011`).

gPTP Protocol
^^^^^^^^^^^^^

.. feat_req:: gPTP slave operation
   :id: feat_req__time__veh_gptp_slave
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall synchronize the :term:`Vehicle Time` as a :term:`gPTP` time-aware end
   station according to :term:`IEEE 802.1AS-2011`, except for the deviations specified in the following section.

Deviations
~~~~~~~~~~

.. feat_req:: Static slave port
   :id: feat_req__time__veh_static_slave
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall operate its :term:`gPTP` port in the slave role, determined by
   configuration, without executing the best master clock algorithm.

   .. note::

      Deviation from :term:`IEEE 802.1AS-2011`, which selects the port roles with the best master clock algorithm
      from received Announce messages (Clause 10.3).

.. feat_req:: Follow_Up receipt timeout
   :id: feat_req__time__veh_fup_timeout
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall discard a received Sync message when its Follow_Up message is not received
   within a configured Follow_Up receipt timeout after the reception of the Sync message.

   .. note::

      Deviation from :term:`IEEE 802.1AS-2011`: the Follow_Up receipt timeout is configured separately rather than being
      derived from the standard synchronization interval behavior.

.. feat_req:: Time synchronization information out of range
   :id: feat_req__time__veh_drop_out_of_range
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall discard received time synchronization information whose
   ``preciseOriginTimestamp`` is outside the :term:`Vehicle Time` range (see :need:`feat_req__time__veh_tp_format`).

   .. note::

      Deviation from :term:`IEEE 802.1AS-2011`, which allows seconds values up to 2^48 - 1 s. Messages with
      values from 2^32 s up to that maximum are valid per :term:`IEEE 802.1AS-2011` but are discarded by :term:`score::time`.

.. feat_req:: Signaling messages
   :id: feat_req__time__veh_signaling_ignore
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall ignore :term:`gPTP` Signaling messages received on its slave port.

   .. note::

      Deviation from :term:`IEEE 802.1AS-2011`, which defines Signaling messages and message interval request TLVs.

.. feat_req:: Configurable gPTP domain
   :id: feat_req__time__veh_domain_config
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall allow configuration of the gPTP domain used for
   :term:`Vehicle Time` synchronization.

   .. note::

      Deviation from :term:`IEEE 802.1AS-2011`, which specifies domain number 0 (Clause 8.1).

.. feat_req:: Peer delay after restart
   :id: feat_req__time__veh_pdelay_persist
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   At startup, the :term:`score::time` feature shall use the most recent valid peer delay of the previous
   :term:`ECU lifecycle` as the valid peer delay, including for the ``asCapable`` evaluation, until a new valid peer
   delay measurement is available.

   .. note::

      Deviation from :term:`IEEE 802.1AS-2011`, where ``asCapable`` becomes ``TRUE`` only after a completed peer delay
      exchange (Figure 11-9).

.. feat_req:: Retaining the peer delay
   :id: feat_req__time__veh_pdelay_retain
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall retain the most recent valid peer delay in persistent storage, so that it
   is available after a restart (see :need:`feat_req__time__veh_pdelay_persist`).

.. feat_req:: Configurable asCapable evaluation
   :id: feat_req__time__veh_ascapable_config
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall allow the ``asCapable`` evaluation of its :term:`gPTP` slave port to be
   disabled by configuration so that the port remains eligible for gPTP communication even when peer-delay
   criteria would otherwise make ``asCapable`` ``FALSE``.

   .. note::

      Deviation from :term:`IEEE 802.1AS-2011`, which always evaluates ``asCapable`` (Clause 10.2.4.1).
      By default, the evaluation is enabled and follows :term:`IEEE 802.1AS-2011`.

Synchronization Behavior
^^^^^^^^^^^^^^^^^^^^^^^^

.. feat_req:: Sequence identifier jumps
   :id: feat_req__time__veh_no_seq_jump_check
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall process received time synchronization messages independent of the
   difference between their ``sequenceId`` and the ``sequenceId`` of the previously received message.

.. feat_req:: Peer delay request interval
   :id: feat_req__time__veh_pdelay_interval
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall transmit Pdelay_Req messages at a configured interval. Each time between two
   consecutive Pdelay_Req messages shall be within ±25 % of the configured interval, measured with its local clock.

.. feat_req:: Peer delay discard threshold
   :id: feat_req__time__veh_pdelay_discard
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall not use a peer delay measurement whose calculated value exceeds a configured
   discard threshold.

.. feat_req:: No synchronization without peer delay
   :id: feat_req__time__veh_sync_no_pdelay
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall not indicate the :term:`Vehicle Time` as synchronized while no valid peer
   delay is available.

.. feat_req:: Rate correction
   :id: feat_req__time__veh_rate_comp
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall adjust the rate of the local clock that advances the :term:`Vehicle Time`
   to the rate of the :term:`Grand Master`, based on the measured rate ratio. The feature shall allow this rate
   adjustment to be disabled by configuration.

   .. note::

      The local clock that advances the Vehicle Time can be a local hardware clock, e.g. the PTP hardware clock
      (see :need:`feat_req__time__hw_clock_sync`). Rate correction is enabled by default. While it is disabled, that
      clock keeps its own rate between two time synchronization updates; the Vehicle Time is still set at each update
      (see :need:`feat_req__time__veh_apply_update`).

.. feat_req:: Synchronization correction target
   :id: feat_req__time__veh_corr_target
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   With each valid time synchronization update, the :term:`score::time` feature shall correct the :term:`Vehicle Time`
   to represent the :term:`Grand Master` time at the instant of correction, accounting for the applicable peer delay.

   .. note::

      The correction target is derived according to :term:`IEEE 802.1AS-2011` from the received synchronization information,
      the applicable peer delay and the time elapsed since the Sync message was received. The elapsed time is measured
      with the local clock and scaled by the rate ratio.

.. feat_req:: Application of synchronization updates
   :id: feat_req__time__veh_apply_update
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   With each valid time synchronization update, the :term:`score::time` feature shall set the :term:`Vehicle Time` to
   the correction target (see :need:`feat_req__time__veh_corr_target`) in one step, without gradually slewing the
   correction. The feature shall apply this step independent of the time leap thresholds.

   .. note::

      A correction can decrease the Vehicle Time, including by a small amount at each update; the Vehicle Time is
      not :term:`monotonic`.
      Measure elapsed time within one ECU with the :term:`Steady Clock`
      (see :need:`aou_req__feature_time__elapsed_time_clock`).

.. feat_req:: HW clock synchronization to Vehicle Time
   :id: feat_req__time__hw_clock_sync
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall keep each configured local hardware clock synchronized to the
   :term:`Vehicle Time`.

   .. note::

      A local hardware clock is e.g. the PTP hardware clock (PHC) of a network interface. The synchronized clock
      may also supply the timestamps of time synchronization and peer delay messages.
      The configuration of the synchronized hardware clocks is an integration point
      (see :need:`aou_req__feature_time__veh_hw_clock_config`).

Synchronization Performance
^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. feat_req:: Vehicle Time synchronization accuracy
   :id: feat_req__time__veh_sync_accuracy
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 2
   :valid_from: v1.0.0

   The :term:`score::time` feature shall synchronize the :term:`Vehicle Time` to the :term:`Grand Master` time
   within a defined accuracy, based on the system setup.

   .. note::

      The achievable accuracy depends on the system setup, e.g. hardware timestamping, the number of time-aware
      bridges and the synchronization interval. Informative reference values:

      * AVB nodes: at most 1 µs between any two time-aware systems, including the :term:`Grand Master`, that are
        up to 7 hops apart (see :term:`IEEE 802.1AS-2011`, Annex B.3).
      * non-AVB nodes: around 200-500 µs.

.. feat_req:: Readiness for time synchronization
   :id: feat_req__time__veh_startup_ready
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__performance__startup[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall be ready to process received Sync and Follow_Up messages within one
   synchronization interval specified for the network after the network interface used for the time synchronization
   has started communication, provided that the feature has been started before.

.. feat_req:: First peer delay request after start
   :id: feat_req__time__veh_startup_pdelay
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__performance__startup[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall transmit its first Pdelay_Req message within one synchronization interval
   specified for the network after the network interface used for the time synchronization has started
   communication, provided that the feature has been started before.

.. feat_req:: Synchronization latency
   :id: feat_req__time__veh_sync_latency
   :reqtype: Non-Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__performance__startup[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall provide the :term:`Vehicle Time` synchronized to the :term:`Grand Master`,
   with the :term:`synchronized` indication in the :term:`Vehicle Time status`, to its users less than one
   synchronization interval specified for the network after the reception of the first valid time synchronization
   information.

Vehicle Time Status
-------------------

.. feat_req:: Initial Vehicle Time status
   :id: feat_req__time__veh_status_init
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall start with a :term:`Vehicle Time status` that indicates neither
   :term:`synchronized`, nor a timeout, nor a time leap to the future, nor a time leap to the past.

.. feat_req:: Vehicle Time synchronized indication
   :id: feat_req__time__veh_status_sync
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall indicate in the :term:`Vehicle Time status` that the :term:`Vehicle Time`
   has been synchronized to the :term:`Grand Master`, from the first synchronization until the end of the
   :term:`ECU lifecycle`.

   .. note::

      A later loss of synchronization does not reset this indication; it is indicated by the timeout
      (see :need:`feat_req__time__veh_status_timeout`).

.. feat_req:: Vehicle Time timeout indication
   :id: feat_req__time__veh_status_timeout
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall indicate a timeout in the :term:`Vehicle Time status` when no time
   synchronization information from the :term:`Grand Master` has been received for longer than a configured timeout
   period since the last reception, measured by the :term:`Local Reference Time`.

.. feat_req:: Vehicle Time startup timeout indication
   :id: feat_req__time__veh_startup_timeout
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall indicate a timeout in the :term:`Vehicle Time status` when no time
   synchronization information from the :term:`Grand Master` has been received within a configured startup timeout
   period after the start of the feature.

   .. note::

      As the :term:`synchronized` indication is not set yet, users can distinguish this timeout from a timeout
      after a synchronization.

.. feat_req:: Timeout indication healing
   :id: feat_req__time__veh_timeout_heal
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall clear the timeout indication in the :term:`Vehicle Time status` with the
   first valid time synchronization update received after the timeout.

.. feat_req:: Vehicle Time leap to the future indication
   :id: feat_req__time__veh_status_leap_fut
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall indicate a time leap to the future in the :term:`Vehicle Time status` when
   the :term:`Vehicle Time` after a time synchronization update is ahead of the Vehicle Time predicted for the Sync
   ingress instant before the update (see :need:`feat_req__time__veh_sync_data`) by more than a configured
   threshold, unless the time leap evaluation of the update is skipped (see :need:`feat_req__time__veh_leap_debounce`
   and :need:`feat_req__time__veh_leap_after_timeout`).

.. feat_req:: Vehicle Time leap to the past indication
   :id: feat_req__time__veh_status_leap_past
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall indicate a time leap to the past in the :term:`Vehicle Time status` when
   the :term:`Vehicle Time` after a time synchronization update is behind the Vehicle Time predicted for the Sync
   ingress instant before the update (see :need:`feat_req__time__veh_sync_data`) by more than a configured
   threshold, unless the time leap evaluation of the update is skipped (see :need:`feat_req__time__veh_leap_debounce`
   and :need:`feat_req__time__veh_leap_after_timeout`).

.. feat_req:: Time leap debounce after the first synchronization
   :id: feat_req__time__veh_leap_debounce
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall skip the time leap evaluation of the time synchronization updates received
   from the first synchronization until a configured debounce period after it.

   .. note::

      With a debounce period of zero, only the first synchronization is not evaluated.

.. feat_req:: Time leap evaluation after a timeout
   :id: feat_req__time__veh_leap_after_timeout
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall skip the time leap evaluation of the first time synchronization update
   received after a timeout, unless configured otherwise.

   .. note::

      The timeout indication already marks the discontinuity after a timeout.

.. feat_req:: Time leap to the future indication healing
   :id: feat_req__time__veh_leap_heal
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall clear the time leap to the future indication in the
   :term:`Vehicle Time status` after a configured number of consecutive time synchronization updates without a time
   leap to the future.

   .. note::

      The time leap to the past indication is cleared independently
      (see :need:`feat_req__time__veh_leap_past_heal`); both indications can be active at the same time. A repeated
      delivery of the same update does not count.

.. feat_req:: Time leap to the past indication healing
   :id: feat_req__time__veh_leap_past_heal
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall clear the time leap to the past indication in the
   :term:`Vehicle Time status` after the same configured number of consecutive time synchronization updates
   without a time leap to the past as used for healing the time leap to the future indication
   (see :need:`feat_req__time__veh_leap_heal`).

   .. note::

      The time leap to the future indication is cleared independently
      (see :need:`feat_req__time__veh_leap_heal`). A repeated delivery of the same update does not count.

.. feat_req:: Rate deviation indication
   :id: feat_req__time__veh_rate_dev
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall indicate in the :term:`Vehicle Time status` the measured rate deviation
   between the :term:`Local Reference Time` and the :term:`Grand Master`.

.. feat_req:: Rate deviation before the first measurement
   :id: feat_req__time__veh_rate_dev_init
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall indicate in the :term:`Vehicle Time status` that no rate deviation has been
   measured, from its start until it has measured the first rate deviation.

.. feat_req:: Notification of Vehicle Time status changes
   :id: feat_req__time__veh_status_notify
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall notify subscribed users of every change of the
   :term:`Vehicle Time status`.

   .. note::

      Diagnostic trouble codes of a project (e.g. "time base not in sync") can be derived from these
      notifications.

Vehicle Time Access
-------------------

.. feat_req:: Vehicle Time base API
   :id: feat_req__time__vehicle_time_time_api
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__safety__asil_b_support[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 2
   :valid_from: v1.0.0

   The :term:`score::time` feature shall provide an API to access the :term:`Vehicle Time`.

   .. note::

      ASIL_B applies to the API, so that ASIL-B applications can use it; the Vehicle Time and its status are QM
      data.

.. feat_req:: Vehicle Time value range
   :id: feat_req__time__veh_tp_format
   :reqtype: Interface
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall provide the :term:`Vehicle Time` in the time scale of the
   :term:`Grand Master`, in the range from 0 s to less than 2^32 s with a resolution of 1 ns.

   .. note::

      :term:`score::time` does not interpret the epoch of the Grand Master time scale; it can be arbitrary, e.g.
      the start of a free-running counter of the Grand Master. The range of more than 136 years corresponds to the 4
      least significant bytes of the seconds field of the :term:`IEEE 802.1AS-2011` Timestamp.

.. feat_req:: Vehicle Time Snapshot consistency
   :id: feat_req__time__veh_snapshot_cons
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v1.0.0

   The :term:`score::time` feature shall deliver each Vehicle Time :term:`Snapshot` with a :term:`TimePoint` and a
   :term:`Vehicle Time status` determined from the same synchronization state.

.. feat_req:: Non-blocking Vehicle Time read
   :id: feat_req__time__vehicle_time_ctrl_flow
   :reqtype: Non-Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__safety__asil_b_support[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 2
   :valid_from: v1.0.0

   The :term:`score::time` feature shall return a Vehicle Time :term:`Snapshot` to a reading application without
   blocking the application on another process.

   .. note::

      Blocking means that the application waits until another process, e.g. the process that synchronizes the
      :term:`Vehicle Time`, releases a lock or replies. A limited number of read retries is accepted and not rated
      as blocking (API: :need:`feat_req__time__vehicle_time_time_api`).

   *Use case:* frequent access to the current synchronized time and its metadata by multiple clients within one ECU.

Time Synchronization Data
-------------------------

The following requirements provide the information that project-specific diagnostics (e.g. diagnostic jobs and
trouble codes) need.

.. feat_req:: Time synchronization data
   :id: feat_req__time__veh_sync_data
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__vehicle_time_sync_data[version==1], stkh_req__time__vehicle_time_status[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall provide the following data for each received time synchronization update,
   with all local timestamps in nanoseconds:

   * ``sequenceId``
   * ``sourcePortIdentity``
   * ``preciseOriginTimestamp``
   * ``correctionField``
   * the local Sync ingress timestamp
   * the :term:`Vehicle Time` predicted for the Sync ingress instant before the update
   * the applied peer delay and its validity
   * the :term:`Vehicle Time` after the update
   * the local time after the update
   * the :term:`Vehicle Time status` after the update

   .. note::

      As the local timestamps are provided in nanoseconds, no frequency or scaling factor of the timestamp clock
      is needed to convert them.

.. feat_req:: Peer delay measurement data
   :id: feat_req__time__veh_pdelay_data
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__vehicle_time_sync_data[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall provide the following data for each completed peer delay measurement, with
   all local timestamps in nanoseconds:

   * ``sequenceId``
   * the requester port identity
   * the responder port identity
   * the local Pdelay_Req transmission timestamp
   * ``requestReceiptTimestamp``
   * ``responseOriginTimestamp``
   * the local Pdelay_Resp reception timestamp
   * the resulting peer delay
   * the :term:`Vehicle Time` at the Pdelay_Req transmission
   * the :term:`Vehicle Time` at the Pdelay_Resp reception

.. feat_req:: Notification of time synchronization updates
   :id: feat_req__time__veh_data_notify
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__vehicle_time_sync_data[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall notify subscribed users of every time synchronization update.

   .. note::

      Every update is delivered exactly once, so that users can keep a history of the updates.

.. feat_req:: Notification of peer delay measurements
   :id: feat_req__time__veh_pdelay_notify
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__vehicle_time_sync_data[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall notify subscribed users of every completed peer delay measurement.

   .. note::

      Every measurement is delivered exactly once.

Absolute Time
=============

Synchronization to External Time Sources
----------------------------------------

.. feat_req:: Absolute Time synchronization
   :id: feat_req__time__abs_sync
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 2
   :valid_from: v2.0.0

   The :term:`score::time` feature shall synchronize the :term:`Absolute Time` to every received
   :term:`Absolute Time sample`.

   .. note::

      The time source follows an external reference, e.g. :term:`UTC` from GNSS. A sample can move the Absolute
      Time forward or backward, e.g. after the time source has resynchronized to its reference.

.. feat_req:: Transmission delay compensation
   :id: feat_req__time__abs_delay_comp
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall provide as :term:`TimePoint` of an Absolute Time :term:`Snapshot` the
   time value of the last processed :term:`Absolute Time sample` plus the :term:`Vehicle Time` elapsed since the
   :term:`Delay Tag` of that sample, when both of the following conditions are met:

   * the Delay Tag of that sample is not marked as invalid, and
   * when the Absolute Time is read, the :term:`Vehicle Time status` indicates :term:`synchronized` and neither a
     timeout nor a time leap.

   .. note::

      The compensation is calculated at each read with the Vehicle Time and its status at that moment.

.. feat_req:: Advancing the Absolute Time without delay compensation
   :id: feat_req__time__abs_advance
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall provide as :term:`TimePoint` of an Absolute Time :term:`Snapshot` the
   time value of the last processed :term:`Absolute Time sample` plus the :term:`Steady Clock` time elapsed since
   the processing of that sample, when at least one of the following conditions is met:

   * the :term:`Delay Tag` of that sample is marked as invalid, or
   * when the Absolute Time is read, the :term:`Vehicle Time status` indicates not :term:`synchronized`, a timeout
     or a time leap.

   .. note::

      This is the complementary case of :need:`feat_req__time__abs_delay_comp`; the transmission delay of the
      sample is not compensated.

.. feat_req:: Accuracy qualifier without delay compensation
   :id: feat_req__time__abs_no_delay_comp
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2], stkh_req__time__absolute_time_accuracy[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall indicate the :term:`accuracy qualifier` "Inaccuracy not available" in an
   Absolute Time :term:`Snapshot` whose :term:`TimePoint` it provides without delay compensation
   (see :need:`feat_req__time__abs_advance`).

.. feat_req:: Initial Absolute Time value
   :id: feat_req__time__abs_initial_value
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   At startup, the :term:`score::time` feature shall initialize the :term:`Absolute Time` to:

   * the last known Absolute Time of the previous :term:`ECU lifecycle`, if it is available, or
   * the project-specific initial time, otherwise.

   .. note::

      The first processed :term:`Absolute Time sample` replaces this initial value. Until then, the progression of
      the :term:`TimePoint` is not specified; the qualifiers indicate that no time is available
      (see :need:`feat_req__time__abs_initial_qual`, :need:`feat_req__time__abs_initial_sec_qual`).

.. feat_req:: Retaining the Absolute Time
   :id: feat_req__time__abs_retain
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall retain the :term:`Absolute Time` in persistent storage, so that it is
   available as the last known Absolute Time in the next :term:`ECU lifecycle`
   (see :need:`feat_req__time__abs_initial_value`).

   .. note::

      The retained value is not older than the Absolute Time of the most recently processed
      :term:`Absolute Time sample`. How often the value is written beyond that is an implementation choice.

Absolute Time Status
--------------------

.. feat_req:: Absolute Time base accuracy qualifier
   :id: feat_req__time__abs_acc_qual
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2], stkh_req__time__absolute_time_accuracy[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 2
   :valid_from: v2.0.0

   The :term:`score::time` feature shall indicate the inaccuracy of the :term:`TimePoint` of each
   :term:`Absolute Time` :term:`Snapshot` with one of the following steps of the :term:`accuracy qualifier`:

   * Inaccuracy higher than 24 h
   * Inaccuracy less than 24 h
   * Inaccuracy less than 1 h
   * Inaccuracy less than 15 min
   * Inaccuracy less than 60 s
   * Inaccuracy less than 10 s
   * Inaccuracy less than 1 s
   * Inaccuracy less than 500 ms
   * Inaccuracy less than 100 ms
   * Inaccuracy less than 50 ms
   * Inaccuracy less than 10 ms
   * Inaccuracy not available

   .. note::

      The steps "Inaccuracy higher than 24 h" and "Inaccuracy not available" give no upper bound of the inaccuracy.

.. feat_req:: Absolute Time base security qualifier
   :id: feat_req__time__abs_sec_qual
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2], stkh_req__time__absolute_time_trust[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 2
   :valid_from: v2.0.0

   The :term:`score::time` feature shall indicate the :term:`security qualifier` of each :term:`Absolute Time`
   :term:`Snapshot` as one of the following steps, listed in ascending order of the security level:

   * No time available
   * Time not trustworthy
   * Time trustworthy
   * Time very trustworthy

   .. note::

      The component that provides the Absolute Time samples determines the step of each sample
      (see :need:`feat_req__time__abs_sec_from_sample`).

.. feat_req:: Initial Absolute Time accuracy qualifier
   :id: feat_req__time__abs_initial_qual
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2], stkh_req__time__absolute_time_accuracy[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   Until it has processed the first :term:`Absolute Time sample`, the :term:`score::time` feature shall indicate
   the :term:`accuracy qualifier` "Inaccuracy not available".

   .. note::

      See :need:`feat_req__time__abs_initial_value`.

.. feat_req:: Accuracy qualifier of the time source
   :id: feat_req__time__abs_acc_from_sample
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2], stkh_req__time__absolute_time_accuracy[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall indicate the :term:`accuracy qualifier` of the last processed
   :term:`Absolute Time sample`, unless another step applies (see :need:`feat_req__time__abs_no_delay_comp` and
   :need:`feat_req__time__abs_acc_degrade`).

.. feat_req:: Accuracy qualifier of an outdated sample
   :id: feat_req__time__abs_acc_degrade
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2], stkh_req__time__absolute_time_accuracy[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall indicate the :term:`accuracy qualifier` "Inaccuracy not available" in an
   Absolute Time :term:`Snapshot` when the last :term:`Absolute Time sample` was processed longer ago than a
   configured period.

   .. note::

      E.g. when the time source no longer delivers samples. The project chooses the period so that the accuracy
      of the last sample still holds, taking the rate deviation of the Vehicle Time into account.

.. feat_req:: Initial Absolute Time security qualifier
   :id: feat_req__time__abs_initial_sec_qual
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2], stkh_req__time__absolute_time_trust[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   Until it has processed the first :term:`Absolute Time sample`, the :term:`score::time` feature shall indicate
   the :term:`security qualifier` "No time available".

   .. note::

      See :need:`feat_req__time__abs_initial_value`.

.. feat_req:: Security qualifier of the Absolute Time sample
   :id: feat_req__time__abs_sec_from_sample
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2], stkh_req__time__absolute_time_trust[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall indicate the :term:`security qualifier` of the last processed
   :term:`Absolute Time sample`, unless it is degraded (see :need:`feat_req__time__abs_sec_degrade`).

.. feat_req:: Degradation of the security qualifier
   :id: feat_req__time__abs_sec_degrade
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2], stkh_req__time__absolute_time_trust[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall degrade the :term:`security qualifier` "Time very trustworthy" to
   "Time trustworthy" when the last :term:`Absolute Time sample` with "Time very trustworthy" was processed longer
   ago than a configured period.

Absolute Time Access
--------------------

.. feat_req:: Absolute Time base API
   :id: feat_req__time__abs_base_api
   :reqtype: Functional
   :security: YES
   :safety: ASIL_B
   :derived_from: stkh_req__time__absolute_time_sync[version==2], stkh_req__safety__asil_b_support[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 2
   :valid_from: v2.0.0

   The :term:`score::time` feature shall provide an API to read the :term:`Absolute Time`.

   .. note::

      ASIL_B applies to the API, so that ASIL-B applications can use it; the Absolute Time it delivers is QM
      data.

.. feat_req:: Non-blocking Absolute Time read
   :id: feat_req__time__abs_ctrl_flow
   :reqtype: Non-Functional
   :security: YES
   :safety: ASIL_B
   :derived_from: stkh_req__time__absolute_time_sync[version==2], stkh_req__safety__asil_b_support[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall return an Absolute Time :term:`Snapshot` to a reading application without
   blocking the application on another process.

   .. note::

      Blocking means that the application waits until another process, e.g. the process that processes the
      :term:`Absolute Time sample`, releases a lock or replies. A bounded number of read retries does not block
      (API: :need:`feat_req__time__abs_base_api`). This requirement does not specify a read latency bound or upgrade
      the Absolute Time data from QM to ASIL_B.

.. feat_req:: Absolute Time value range
   :id: feat_req__time__abs_tp_format
   :reqtype: Interface
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall provide the :term:`Absolute Time` as :term:`Unix time` with a resolution of
   1 ns, covering at least the years 1970 to 2199.

   .. note::

      Standard calendar functions convert Unix time into the date and time format (year, month, day, hour,
      minute, second, nanosecond).

System Clock Synchronization
----------------------------

.. feat_req:: Disabling System Clock synchronization
   :id: feat_req__time__sys_clock_sync_disable
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall allow the system integrator to disable the synchronization of the
   :term:`System Clock` to the :term:`Absolute Time`.

   .. note::

      The means are not prescribed, for example a configuration parameter or not deploying the part of
      :term:`score::time` that sets the System Clock. Unless disabled, System Clock synchronization is enabled.

.. feat_req:: Setting the System Clock
   :id: feat_req__time__sys_clock_set
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2], stkh_req__time__absolute_time_accuracy[version==1],
                  stkh_req__time__absolute_time_trust[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   After processing an :term:`Absolute Time sample`, the :term:`score::time` feature shall set the
   :term:`System Clock` to the :term:`Absolute Time` if all of the following conditions are met:

   * System Clock synchronization is not disabled (see :need:`feat_req__time__sys_clock_sync_disable`).
   * The difference between the System Clock and the Absolute Time exceeds a configured threshold.
   * The :term:`accuracy qualifier` indicates an inaccuracy less than or equal to a configured maximum.
   * The :term:`security qualifier` indicates at least a configured minimum security level.

   .. note::

      "Inaccuracy not available" and "Inaccuracy higher than
      24 h" do not indicate a finite upper bound (see :need:`feat_req__time__abs_acc_qual`).

.. feat_req:: Setting the System Clock on startup
   :id: feat_req__time__sys_clock_set_startup
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__absolute_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   If System Clock synchronization is not disabled (see :need:`feat_req__time__sys_clock_sync_disable`), the
   :term:`score::time` feature shall, at startup, set the :term:`System Clock` to the initial :term:`Absolute Time`
   (see :need:`feat_req__time__abs_initial_value`) if the System Clock is earlier than the initial Absolute Time.

   .. note::

      The System Clock is never set backwards at startup, so a System Clock value that is already later than the
      initial Absolute Time is kept.

Local Time
==========

.. feat_req:: High resolution clock API
   :id: feat_req__time__high_res_clock_api
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__time__high_res_time[version==1], stkh_req__time__steady_time[version==1],
      stkh_req__safety__asil_b_support[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 2
   :valid_from: v1.0.0

   The :term:`score::time` feature shall provide an API to read the :term:`High-Resolution Steady Clock` in nanoseconds resolution.

   .. note::

      The underlying clock mapping depends on the system design but shall preserve the required resolution and
      steadiness.

   *Use case:* such clocks might be used for time-critical applications, such as audio/video streaming, event logging, and diagnostics.

.. feat_req:: Monotonic clock API
   :id: feat_req__time__monotonic_clock_api
   :reqtype: Functional
   :security: NO
   :safety: ASIL_B
   :derived_from: stkh_req__time__steady_time[version==1], stkh_req__safety__asil_b_support[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 2
   :valid_from: v1.0.0

   The :term:`score::time` feature shall provide an API to read the :term:`Steady Clock`.

   .. note::

      To which clock the Steady Clock is mapped depends on the system design.

Configuration
=============

.. feat_req:: Project-specific configuration
   :id: feat_req__time__config_params
   :reqtype: Functional
   :security: YES
   :safety: QM
   :derived_from: stkh_req__time__vehicle_time_sync[version==2], stkh_req__time__absolute_time_sync[version==2]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 1
   :valid_from: v2.0.0

   The :term:`score::time` feature shall allow the system integrator to set the value of every parameter that its
   requirements call configured without modifying the source code of :term:`score::time`.

   .. note::

      The values can e.g. be read from a configuration file at start-up or be set at build time. The integrator
      parts are the configuration AoUs (aou_req__feature_time__*_config).

Testability
===========

.. feat_req:: score::time mocking APIs implementation
   :id: feat_req__time__mocking_apis
   :reqtype: Functional
   :security: NO
   :safety: QM
   :derived_from: stkh_req__test__mockable_interfaces[version==1]
   :satisfied_by: feat__time[version==1]
   :status: valid
   :version: 2
   :valid_from: v1.0.0

   The :term:`score::time` feature shall provide a mock for each of its public interfaces.

   .. note::

      With a mock, a test of an application defines the time values, status and notifications that the
      application receives, e.g. in unit, component and integration tests.
