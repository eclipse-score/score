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

Glossary
========

Time Feature
------------

.. glossary::
    score::time
      The Time feature. It provides applications with access to several time bases — local,
      vehicle and absolute — through a uniform :term:`Clock` interface, and owns the
      synchronization of the platform-external time bases.

Core Time Model
---------------

.. glossary::
    Clock
      A source of time. A clock produces a progressing sequence of
      :term:`TimePoint` values for a given :term:`clock domain`. All clocks are read
      through a uniform interface, independent of the underlying time base.

    Clock domain
      The kind of time a :term:`Clock` represents (e.g. :term:`Vehicle Time` or the
      :term:`Local Clock` variants). The domain is selected explicitly by the application;
      each domain has its own :term:`TimePoint` type and status concept, so time values of
      different domains are incompatible and cannot be mixed unintentionally.

    Time base
      The synonym to :term:`clock domain`. It represents the kind of time a clock measures, such as local, vehicle, or absolute time.

    TimePoint
      A specific point in time issued by a :term:`Clock`. TimePoints of one
      :term:`time base` are ordered (the relations *equal* and *less than* are defined),
      so two TimePoints of the same domain can be subtracted to yield a :term:`TimeSpan`.

    TimeSpan
      A signed duration, i.e. the difference between two :term:`TimePoint` values of the same
      :term:`time base`. Supported operations include ``TimePoint - TimePoint``,
      ``TimePoint + TimeSpan``, ``TimeSpan + TimeSpan``, scaling by a factor, equality and
      comparison. ``TimePoint - TimePoint`` is negative when the first operand is the earlier TimePoint.

    Snapshot
      The value returned when reading a :term:`Clock`. It bundles a :term:`TimePoint` with
      the domain-specific status concept (e.g. :term:`Vehicle Time status`, or no status for
      the local clocks), allowing a caller to read the time and judge its quality in a single
      call.

    Epoch
      The reference TimePoint at which a :term:`Clock` starts counting. The semantics of the
      epoch are a documented property of the clock (e.g. the Unix system clock epoch is
      ``1970-01-01 00:00:00`` :term:`UTC`).

    Resolution
      The smallest time difference an individual :term:`TimePoint` can represent. For an
      ideal clock the resolution equals the reciprocal of the :term:`frequency`, but in
      practice it may be coarser.

    Frequency
      The rate at which a :term:`Clock` updates the :term:`TimePoint` values it issues.

    Monotonic
      Property of a :term:`Clock` whose successive TimePoints never decrease
      (``TP[n+1] >= TP[n]``). A *strictly monotonic* clock never repeats a value. The
      :term:`System Clock` is not monotonic (it may jump backward).

    Steady
      Property of a :term:`Clock` whose TimePoints are monotonic and are not set or rate-adjusted by synchronization
      or another time base. The clock's actual rate may still vary due to physical oscillator tolerance.

    Delay Tag
      A timestamp of an event — a datagram, frame, message, or any produced value — expressed in
      the :term:`Vehicle Time` base. Comparing a Delay Tag against a later :term:`Vehicle Time`
      yields the time elapsed since the event, for example to compensate a transmission delay.

Clocks and Clock Domains
------------------------

Naming convention: a **"… Time"** term names a :term:`clock domain` — a *time base*, i.e. the
kind of time and its properties (epoch, monotony, status concept, synchronization source). A
**"… Clock"** term names the :term:`Clock` interface that *provides* that time base to
applications (the ``now`` operation, plus initialization, availability and subscription where the
time base requires it). The local time bases keep their conventional names
(:term:`Steady Clock`, :term:`System Clock`, :term:`High-Resolution Steady Clock`) even though they are
all provided by the single :term:`Local Clock` interface.

.. glossary::
    Vehicle Time
      The :term:`clock domain` (time base) representing the vehicle-wide synchronized time,
      driven by the external :term:`Grand Master` via the :term:`gPTP`.
      Reading it yields a :term:`Snapshot` carrying a :term:`Vehicle Time status`. It is exposed
      to applications through the :term:`Vehicle Clock`.

    Vehicle Clock
      The :term:`Clock` interface that provides :term:`Vehicle Time`. Because that time base
      depends on external synchronization, the interface additionally offers initialization,
      availability checks and subscription to synchronization events, on top of reading the time.

    Local Clock
      The :term:`Clock` interface that provides the local time bases —
      :term:`Steady Clock`, :term:`System Clock` and :term:`High-Resolution Steady Clock`. They need no
      initialization and are always available.

    Steady Clock
      A :term:`steady` local time base that is changed only by the passage of time: no interface, no time
      synchronization and no other time base sets it or adjusts its rate. This makes it the standard choice for
      measuring elapsed time and computing timeouts.

    System Clock
      A wall-clock (:term:`UTC`-based) local time base — the OS ``CLOCK_REALTIME``, also reachable through
      standard POSIX (``clock_gettime``) and C++ (``std::chrono::system_clock``) APIs. It may jump
      or be adjusted, so it is used for calendar timestamps, not for measuring elapsed time. Its
      value may be set from :term:`Absolute Time` by :term:`score::time` when enabled by the project.
      The System Clock does not carry the :term:`accuracy qualifier` or :term:`security qualifier`;
      its alignment with Absolute Time is not guaranteed.

    High-Resolution Steady Clock
      A :term:`Steady Clock` with nanosecond resolution, optimized for low-overhead timing.
      Used for tight timing loops and deadline checks.

    Local Reference Time
      A local time base used as the reference to supervise the :term:`Vehicle Time`. It is
      :term:`monotonic` and is not adjusted by the synchronization. Which local clock it is mapped to
      (e.g. the :term:`Steady Clock`) depends on the system design.

    Absolute Time
      The :term:`clock domain` (time base) representing an external absolute time source
      (e.g. :term:`UTC` from GPS). Reading it yields a :term:`Snapshot` carrying an
      :term:`Absolute Time status`. It is exposed to applications through the
      :term:`Absolute Clock`. It is synchronized by processing each :term:`Absolute Time sample` of the
      time source.

    Absolute Clock
      The :term:`Clock` interface that provides :term:`Absolute Time`.

    UTC
      Coordinated Universal Time — the primary global civil time standard. It is the reference
      time scale for :term:`Absolute Time` and for the :term:`System Clock` wall-clock time.

    Absolute Time sample
      A time value of an external time source that :term:`score::time` receives to synchronize the
      :term:`Absolute Time`, together with its :term:`Delay Tag`, its :term:`accuracy qualifier` and its
      :term:`security qualifier`.

    Unix time
      The time elapsed since the :term:`Epoch` ``1970-01-01 00:00:00`` :term:`UTC`, counted as defined by POSIX
      ("Seconds Since the Epoch") with exactly 86400 seconds per day. Leap seconds are not counted, so a leap second
      (second 60) cannot be represented.

Time Quality and Status
-----------------------

.. glossary::
    Vehicle Time status
      The status concept attached to a :term:`Vehicle Time` :term:`Snapshot`. It indicates
      the reliability of the time value — for example whether it is synchronized, whether a
      timeout occurred, and whether the time leaped to the future or the past — together with
      a rate-deviation measurement. It also carries the :term:`Time point qualifier`. Together they
      let a caller decide both whether the time value is reliable and whether it may be treated as
      ASIL-B data.

    Accuracy qualifier
      An indication of how accurate a :term:`TimePoint` is, i.e. how close it is to the
      corresponding point in the reference time base. The accuracy qualifier is a property of
      the :term:`clock domain` and is reflected in the :term:`Snapshot` returned by the :term:`Clock` interface.

    Security qualifier
      An indication of the security level of a :term:`TimePoint`, i.e. whether it may be
      treated as trustworthy data or not.

    Time point qualifier
      An indication of the integrity level of a :term:`TimePoint`, i.e. whether it may be
      treated as ASIL-B data or only as QM data.

    Safe Vehicle Time
      Property of the :term:`Vehicle Time` provided with ASIL-B integrity: a Vehicle Time that has not
      been synchronized, has timed out or has leaped is indicated as such in the :term:`Vehicle Time status`
      within a bounded time, and a :term:`TimePoint` is indicated as ASIL-B data by the
      :term:`time point qualifier` only after an integrity check has confirmed it. Safe does not mean that
      the Vehicle Time is always correct.

    Absolute Time status
      The status concept attached to an :term:`Absolute Time` :term:`Snapshot`. It indicates the :term:`accuracy qualifier` and
      the :term:`security qualifier` of the time value, letting a caller decide whether the value is reliable enough for its use case.

Synchronization Infrastructure
------------------------------

.. glossary::
    PTP
      Precision Time Protocol - a protocol (IEEE 1588) used to synchronize clocks in a
      network.

    gPTP
      Generalized Precision Time Protocol, the IEEE 802.1AS profile of the
      :term:`PTP` used for in-vehicle Ethernet time synchronization.

    Syntonization
      Alignment of clock *frequency* (rate) between nodes, as opposed to :term:`Synchronization`
      which aligns the absolute :term:`TimePoint`. Both are required for long-term timing
      consistency.

    Synchronization
      Alignment of clock *phase* (absolute time value) between nodes, as opposed to :term:`Syntonization`
      which aligns the clock frequency. Both are required for long-term timing consistency.

    Grand Master
      The external, network-wide time source (the PTP Grand Master) that the system
      synchronizes to using the :term:`gPTP`.

    Synchronized
      The latched indication in the :term:`Vehicle Time status` that the :term:`Vehicle Time` has been synchronized
      to the :term:`Grand Master` at least once during the :term:`score::time` feature lifecycle. It remains set
      after a loss of synchronization; the timeout indication reports that loss.
