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

.. document:: Project Management Plan
   :id: doc__project_mgt_plan
   :status: valid
   :version: 1
   :safety: ASIL_B
   :security: YES
   :realizes: wp__project_mgt[version==1]
   :tags: platform_management

.. _pmp_pm_plan:

Project Management Plan
-----------------------

Purpose
+++++++
The purpose of the Project Management Plan is to define

- how to manage, analyse and control changes of the work products during the project life cycle.
- the project stakeholder and how to communicate with them.
- how and where to create and maintain the project schedule.
- how to track planned work.
- how and where to escalate.

Objectives and Scope
++++++++++++++++++++

Project Management Goals and Definition of Done
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

*  The stakeholders/stakeholder groups and organization are defined:
    - :ref:`Org Chart and structure description <pmp_pm_organization>` is available and up to date.
* Communication and reporting paths are described:
    - Team Overview with meeting structure is available & Slack channels are established and maintained.
    - Meetings are scheduled in the Eclipse SDV calendar.
* The scope of the work is defined.
    - S-CORE Handbook (:need:`doc__platform_handbook`) is available and up to date.
    - :ref:`Features <features>` are described.
* Project Plan is planned and followed:
    - Roadmap with :ref:`Milestones <pmp_pm_milestone>` and :ref:`Releases <pmp_pm_release>` are available and up to date.
    - :ref:`Features <features>` are described.
* Escalation paths are described.
* All Reviews are performed according to their definitions, the respective templates are used.

.. _pmp_pm_organization:

Project Organization
++++++++++++++++++++


Org Chart and Main Platform Management Plan Responsibilities
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. image:: _assets/project_organization.drawio.svg
   :width: 75%
   :alt: S-CORE project organization: Project Lead Circle, Communities and Feature Teams
   :align: center

.. _pmp_pm_steering_committees:

Steering Committees
^^^^^^^^^^^^^^^^^^^
Steering of the project is done with the help of *Lead Circles*.
The combined :term:`Project Lead Circle (PLC/TLC)` coordinates strategic
project and technical decisions.

.. _PLCTLCMBRS: https://github.com/eclipse-score/score/blob/main/.github/CODEOWNERS
.. _PLCTLCSPK: https://github.com/eclipse-score/score/blob/main/.github/CODEOWNERS
.. _PLCTLCMM: https://github.com/eclipse-score/score/wiki/TLCM
.. _PLCTLCSLC: https://sdvworkinggroup.slack.com/archives/C085F44D2CS
.. _PLCTLCBKL: https://github.com/orgs/eclipse-score/projects/3

.. list-table:: Steering
   :header-rows: 1
   :widths: 22,7,7,7,7,7,24

   * - Purpose
     - Members
     - Speaker
     - Meeting Minutes
     - Slack Channel
     - Backlog
     - Owned Repository

   * - .. _pmp_pm_plctlc:

       **PLC/TLC**
     - **Project/Technical**
     - **Lead**
     - **Circle**
     - **-----------**
     - **-----------**
     - **-----------------------**
   * - - Decisions about strategical topics
       - Triage of incoming Feature Requests, routing platform-level and cross-Feature-Team requests to the FEP Track
       - Project Management
       - High-level project control and coordination between multiple software modules.
       - Deciding of adding / removing Repositories
       - Planning and Approval of Releases
       - Escalation instance

     - `PLCTLCMBRS`_
     - `PLCTLCSPK`_
     - `PLCTLCMM`_
     - `PLCTLCSLC`_
     - `PLCTLCBKL`_
     - - https://github.com/eclipse-score/score

.. _pmp_pm_communities:

Communities
^^^^^^^^^^^
*Communities* are installed to work on cross functional topics, such as program level architectural decisions,
commonly used development & testing infrastructure, processes or final integration & release.
Each *Community* has a :term:`Community Lead` to organize the community`s work.

.. _ARCMBRS: https://github.com/eclipse-score/score/blob/main/.github/CODEOWNERS
.. _ARCLD: https://github.com/eclipse-score/score/blob/main/.github/CODEOWNERS
.. _ARCMM: https://github.com/eclipse-score/score/wiki/ARCM
.. _ARCSLC: https://sdvworkinggroup.slack.com/archives/C08C1HG5AKY
.. _ARCBKL: https://github.com/orgs/eclipse-score/projects/3

.. _INFMBRS: https://github.com/eclipse-score/score/blob/main/.github/CODEOWNERS
.. _INFLD: https://github.com/eclipse-score/score/blob/main/.github/CODEOWNERS
.. _INFMM: https://github.com/eclipse-score/score/wiki/INFM
.. _INFSLC: https://sdvworkinggroup.slack.com/archives/C0894QGRZDM
.. _INFBKL: https://github.com/orgs/eclipse-score/projects/6

.. _PRCMBRS: https://github.com/eclipse-score/process_description/blob/main/.github/CODEOWNERS
.. _PRCLD: https://github.com/eclipse-score/process_description/blob/main/.github/CODEOWNERS
.. _PRCMM: https://github.com/eclipse-score/score/wiki/PRCM
.. _PRCSLC: https://sdvworkinggroup.slack.com/archives/C0864L05332
.. _PRCBKL: https://github.com/orgs/eclipse-score/projects/21
.. _PIMBKL: https://github.com/orgs/eclipse-score/projects/7

.. _TSTMBRS: https://github.com/eclipse-score/itf/blob/main/.github/CODEOWNERS
.. _TSTLD: https://github.com/eclipse-score/itf/blob/main/.github/CODEOWNERS
.. _TSTMM: https://github.com/eclipse-score/score/wiki/TSTM
.. _TSTSLC: https://sdvworkinggroup.slack.com/archives/TSTC08B6C78EF3
.. _TSTBKL: https://github.com/orgs/eclipse-score/projects/5

.. _INTMBRS: https://github.com/eclipse-score/reference_integration/blob/main/.github/CODEOWNERS
.. _INTLD: https://github.com/eclipse-score/reference_integration/blob/main/.github/CODEOWNERS
.. _INTMM: https://github.com/eclipse-score/score/wiki/INTM
.. _INTSLC: https://sdvworkinggroup.slack.com/archives/INT
.. _INTBKL: https://github.com/orgs/eclipse-score/projects/INT

.. _MCMMBRS: https://github.com/orgs/eclipse-score/teams/automotive-score-MCM-team
.. _MCMLD: https://github.com/orgs/eclipse-score/teams/automotive-score-MCM-lead
.. _MCMMM: https://github.com/eclipse-score/score/wiki/MCMM
.. _MCMSLC: https://sdvworkinggroup.slack.com/archives/C032X75QGTT
.. _MCMBKL: https://github.com/orgs/eclipse-score/projects/11


.. list-table:: Community
   :header-rows: 1
   :widths: 22,7,7,7,7,7,24

   * - Purpose
     - Members
     - Lead
     - Meeting Minutes
     - Slack Channel
     - Backlog
     - Owned Repository
   * - .. _pmp_pm_arc:

       **ARC**
     - **Architecture**
     - **Community**
     - **-----------**
     - **-----------**
     - **-----------**
     - **-----------------------**
   * - - clarification of software architecture topics, e.g. discussion of new features or coding guidelines
     - `ARCMBRS`_
     - `ARCLD`_
     - `ARCMM`_
     - `ARCSLC`_
     - `ARCBKL`_
     - https://github.com/eclipse-score/score
   * - .. _pmp_pm_prc:

       **PRC**
     - **Process**
     - **Community**
     - **-----------**
     - **-----------**
     - **-----------**
     - **-----------------------**
   * - - defining and maintaining the software development process (incl. safety, security and quality)
       - defining and maintaining the process implementation (PIM)
     - `PRCMBRS`_
     - `PRCLD`_
     - `PRCMM`_
     - `PRCSLC`_
     - `PRCBKL`_
       `PIMBKL`_
     - | https://github.com/eclipse-score/process_description
       | https://github.com/eclipse-score/score
   * - .. _pmp_pm_inf:

       **INF**
     - **Infrastructure**
     - **Community**
     - **-----------**
     - **-----------**
     - **-----------**
     - **-----------------------**
   * - - providing and maintaining the development infrastructure: Compiler, IDE, build toolchains
     - `INFMBRS`_
     - `INFLD`_
     - `INFMM`_
     - `INFSLC`_
     - `INFBKL`_
     - | Toolchain Repositories:

          | https://github.com/eclipse-score/bazel_platforms
          | https://github.com/eclipse-score/toolchains_gcc
          | https://github.com/eclipse-score/toolchains_gcc_packages
          | https://github.com/eclipse-score/toolchains_qnx
          | https://github.com/eclipse-score/toolchains_rust

       | Tooling Repositories:

          | https://github.com/eclipse-score/devcontainer
          | https://github.com/eclipse-score/docs-as-code
          | https://github.com/eclipse-score/tooling

       | other Repositories:

          | https://github.com/eclipse-score/apt-install
          | https://github.com/eclipse-score/cicd-workflows
          | https://github.com/eclipse-score/bazel_registry
          | https://github.com/eclipse-score/bazel_registry_ui
          | https://github.com/eclipse-score/.eclipsefdn
          | https://github.com/eclipse-score/examples

   * - .. _pmp_pm_tst:

       **TST**
     - **Testing**
     - **Community**
     - **-----------**
     - **-----------**
     - **-----------**
     - **-----------------------**
   * - defining and maintaining testing strategy and infrastructure
     - `TSTMBRS`_
     - `TSTLD`_
     - `TSTMM`_
     - `TSTSLC`_
     - `TSTBKL`_
     - | https://github.com/eclipse-score/itf
       | https://github.com/eclipse-score/testing_tools
   * - .. _pmp_pm_int:

       **INT**
     - **Integration &**
     - **Release**
     - **Community**
     - **-----------**
     - **-----------**
     - **-----------------------**
   * - - integration of available modules to one or several reference integrations
       - releasing

     - `INTMBRS`_
     - `INTLD`_
     - `INTMM`_
     - `INTSLC`_
     - `INTBKL`_
     - | https://github.com/eclipse-score/reference_integration
   * - .. _pmp_pm_mcm:

       **MCM**
     - **Marketing &**
     - **Communication**
     - **Community**
     - **-----------**
     - **-----------**
     - **-----------------------**
   * - - coordination of public relations, e.g. the maintenance of the website & organization of general events
     - `MCMMBRS`_
     - `MCMLD`_
     - `MCMMM`_
     - `MCMSLC`_
     - `MCMBKL`_
     - | https://github.com/eclipse-score/eclipse-score.github.io
       | https://github.com/eclipse-score/eclipse-score-website
       | https://github.com/eclipse-score/eclipse-score-website-preview
       | https://github.com/eclipse-score/eclipse-score-website-published

.. _pmp_pm_feature_teams:

Feature Teams
^^^^^^^^^^^^^
*Feature Teams*  have end-to-end responsibility for providing specific functionalities. This includes all
development aspects beginning with the architecture definition to the integration test.
One *Team* may work independently of other *Teams* on the team-assigned *GitHub Issues*,
and needs at least one :need:`Committer <rl__committer>` who can approve & merge the Pull Requests.
Each *Feature Team* has one *Lead* to organize the Team`s work.

.. _BASMBRS: https://github.com/eclipse-score/baselibs/blob/main/.github/CODEOWNERS
.. _BASLD: https://github.com/eclipse-score/baselibs/blob/main/.github/CODEOWNERS
.. _BASMM: https://github.com/eclipse-score/score/wiki/BASM
.. _BASSLC: https://sdvworkinggroup.slack.com/archives/C090UKSL5L2
.. _BASBKL: https://github.com/orgs/eclipse-score/projects/24

.. _COMMBRS: https://github.com/eclipse-score/communication/blob/main/.github/CODEOWNERS
.. _COMLD: https://github.com/eclipse-score/communication/blob/main/.github/CODEOWNERS
.. _COMMM: https://github.com/eclipse-score/score/wiki/COMM
.. _COMSLC: https://sdvworkinggroup.slack.com/archives/C08C0JATADP
.. _COMBKL: https://github.com/orgs/eclipse-score/projects/19

.. _CFGMBRS: https://github.com/eclipse-score/inc_config_management/blob/main/.github/CODEOWNERS
.. _CFGLD: https://github.com/eclipse-score/inc_config_management/blob/main/.github/CODEOWNERS
.. _CFGMM: https://github.com/eclipse-score/score/wiki/CFGM
.. _CFGSLC: https://sdvworkinggroup.slack.com/archives/CFG
.. _CFGBKL: https://github.com/orgs/eclipse-score/projects/CFG

.. _FEOMBRS: https://github.com/eclipse-score/feo/blob/main/.github/CODEOWNERS
.. _FEOLD: https://github.com/eclipse-score/feo/blob/main/.github/CODEOWNERS
.. _FEOMM: https://github.com/eclipse-score/score/wiki/FEOM
.. _FEOSLC: https://sdvworkinggroup.slack.com/archives/FEO
.. _FEOBKL: https://github.com/orgs/eclipse-score/projects/9

.. _KYRMBRS: https://github.com/eclipse-score/kyron/blob/main/.github/CODEOWNERS
.. _KYRLD: https://github.com/eclipse-score/kyron/blob/main/.github/CODEOWNERS
.. _KYRMM: https://github.com/eclipse-score/score/wiki/KYRM
.. _KYRSLC: https://sdvworkinggroup.slack.com/archives/KYR
.. _KYRBKL: https://github.com/orgs/eclipse-score/projects/38

.. _LCMMBRS: https://github.com/eclipse-score/lifecycle/blob/main/.github/CODEOWNERS
.. _LCMLD: https://github.com/eclipse-score/lifecycle/blob/main/.github/CODEOWNERS
.. _LCMMM: https://github.com/eclipse-score/score/wiki/LCMM
.. _LCMSLC: https://sdvworkinggroup.slack.com/archives/C094Z3BN1K4
.. _LCMBKL: https://github.com/orgs/eclipse-score/projects/33

.. _LOGMBRS: https://github.com/eclipse-score/logging/blob/main/.github/CODEOWNERS
.. _LOGLD: https://github.com/eclipse-score/logging/blob/main/.github/CODEOWNERS
.. _LOGMM: https://github.com/eclipse-score/score/wiki/LOGM
.. _LOGSLC: https://sdvworkinggroup.slack.com/archives/C089XP2PGQZ
.. _LOGBKL: https://github.com/orgs/eclipse-score/projects/31

.. _ORCMBRS: https://github.com/eclipse-score/orchestrator/blob/main/.github/CODEOWNERS
.. _ORCLD: https://github.com/eclipse-score/orchestrator/blob/main/.github/CODEOWNERS
.. _ORCMM: https://github.com/eclipse-score/score/wiki/ORCM
.. _ORCSLC: https://sdvworkinggroup.slack.com/archives/C099W80FU2C
.. _ORCBKL: https://github.com/orgs/eclipse-score/projects/29

.. _PERMBRS: https://github.com/eclipse-score/persistency/blob/main/.github/CODEOWNERS
.. _PERLD: https://github.com/eclipse-score/persistency/blob/main/.github/CODEOWNERS
.. _PERMM: https://github.com/eclipse-score/score/wiki/PERM
.. _PERSLC: https://sdvworkinggroup.slack.com/archives/C08B339ETQU
.. _PERBKL: https://github.com/orgs/eclipse-score/projects/20

.. list-table:: Feature Teams
   :header-rows: 1
   :widths: 22,7,7,7,7,7,24

   * - Purpose
     - Members
     - Lead
     - Meeting Minutes
     - Slack Channel
     - Backlog
     - Owned Repository
   * - .. _pmp_pm_bas:

       **BAS**
     - **Baselibs**
     - **Feature**
     - **Team**
     - **-----------**
     - **-----------**
     - **-----------------------**
   * - - development of the base libraries
     - `BASMBRS`_
     - `BASLD`_
     - `BASMM`_
     - `BASSLC`_
     - `BASBKL`_
     - | https://github.com/eclipse-score/baselibs
       | https://github.com/eclipse-score/baselibs_rust
   * - .. _pmp_pm_com:

       **COM**
     - **Communication**
     - **Feature**
     - **Team**
     - **-----------**
     - **-----------**
     - **-----------------------**
   * - - development of the communication and protocols
     - `COMMBRS`_
     - `COMLD`_
     - `COMMM`_
     - `COMSLC`_
     - `COMBKL`_
     - | https://github.com/eclipse-score/communication
       | https://github.com/eclipse-score/inc_mw_com
       | https://github.com/eclipse-score/inc_someip_gateway
   * - .. _pmp_pm_cfg:

       **CFG**
     - **Configuration**
     - **Management**
     - **Feature**
     - **Team**
     - **-----------**
     - **-----------------------**
   * - - development of configuration management
     - `CFGMBRS`_
     - `CFGLD`_
     - `CFGMM`_
     - `CFGSLC`_
     - `CFGBKL`_
     - | https://github.com/eclipse-score/config_management
       | https://github.com/eclipse-score/inc_config_management
   * - .. _pmp_pm_feo:

       **FEO**
     - **Fixed**
     - **Execution**
     - **Order**
     - **Feature**
     - **Team**
     - **-----------------------**
   * - - development of fixed execution order
     - `FEOMBRS`_
     - `FEOLD`_
     - `FEOMM`_
     - `FEOSLC`_
     - `FEOBKL`_
     - | https://github.com/eclipse-score/feo
       | https://github.com/eclipse-score/inc_feo
   * - .. _pmp_pm_kyr:

       **KYR**
     - **Kyron**
     - **Feature**
     - **Team**
     - **-----------**
     - **-----------**
     - **-----------------------**
   * - - development of Kyron
     - `KYRMBRS`_
     - `KYRLD`_
     - `KYRMM`_
     - `KYRSLC`_
     - `KYRBKL`_
     - | https://github.com/eclipse-score/kyron
   * - .. _pmp_pm_log:

       **LOG**
     - **Logging**
     - **Feature**
     - **Team**
     - **-----------**
     - **-----------**
     - **-----------------------**
   * - - development of Logging
     - `LOGMBRS`_
     - `LOGLD`_
     - `LOGMM`_
     - `LOGSLC`_
     - `LOGBKL`_
     - | https://github.com/eclipse-score/logging
       | https://github.com/eclipse-score/inc_mw_log

   * - .. _pmp_pm_lcm:

       **LCM**
     - **Lifecycle**
     - **Management &**
     - **Health Monitoring**
     - **Feature**
     - **Team**
     - **-----------------------**
   * - - development of Lifecycle Management and Health Monitoring
     - `LCMMBRS`_
     - `LCMLD`_
     - `LCMMM`_
     - `LCMSLC`_
     - `LCMBKL`_
     - | https://github.com/eclipse-score/lifecycle

   * - .. _pmp_pm_ocr:

       **OCR**
     - **Orchestrator**
     - **Feature**
     - **Team**
     - **-----------**
     - **-----------**
     - **-----------------------**
   * - - development of Orchestrator
     - `ORCMBRS`_
     - `ORCLD`_
     - `ORCMM`_
     - `ORCSLC`_
     - `ORCBKL`_
     - | https://github.com/eclipse-score/orchestrator
   * - .. _pmp_pm_per:

       **PER**
     - **Persistency**
     - **Feature**
     - **Team**
     - **-----------**
     - **-----------**
     - **-----------------------**
   * - - development of Persistency
     - `PERMBRS`_
     - `PERLD`_
     - `PERMM`_
     - `PERSLC`_
     - `PERBKL`_
     - | https://github.com/eclipse-score/persistency

Organization Management
^^^^^^^^^^^^^^^^^^^^^^^
Decision to adapt the *Project Organization* is done in the *Technical Lead Circle* / *Project Management Circle*, documented in the meeting minutes and planned with a *Task*:

- creating of a new Team (*Community* or *Feature Team*)
- setting an existing Team (*Community* or *Feature Team*) on hold
- deleting an existing Team (*Community* or *Feature Team*)

Creation of a new Feature Team
""""""""""""""""""""""""""""""
In case a new Feature Team creation is necessary, the following steps have to be done:

- `Adding a new Team to GitHub Teams <https://github.com/orgs/eclipse-score/teams>`_ and adding the Core Members by editing
  `orgs.newTeam <https://github.com/eclipse-score/.eclipsefdn/blob/main/otterdog/eclipse-score.jsonnet>`_.
- Adding a new Repository to GitHub by editing
  `orgs.newRepo <https://github.com/eclipse-score/.eclipsefdn/blob/main/otterdog/eclipse-score.jsonnet>`_.
- Definition of Repository specific :ref:`CODEOWNERS <pmp_pm_codeowners>`.
- `Creation of a Team GitHub Project <https://github.com/orgs/eclipse-score/projects>`_ with a Kanban View and a Task View.
- `Creation of a Team Meeting Wiki <https://github.com/eclipse-score/score/wiki>`_ for the meeting minutes
- Creation of a Team Label

.. code::

    committee:<Name of Committee>,
    community:<Name of Community> or
    ft:<Name of Feature Team>

- Creation of a Slack Channel: https://sdvworkinggroup.slack.com
- Adapting the PMP

External Communication
**********************
The external communication is done via GitHub, LinkedIn, etc. Publications by :ref:`Marketing and Communication Community <pmp_pm_mcm>`.


Internal Communication
++++++++++++++++++++++
The project internal communication is ensured with help of:

- virtual and face-to-face meetings and their minutes
- *GitHub issues* and *GitHub pull requests*
- online communication using Slack

.. _pmp_pm_meetings:

Meetings
^^^^^^^^
All meetings are scheduled in the `Eclipse S-CORE Calendar <https://calendar.google.com/calendar/u/0/embed?src=c_2ampi2bmoka3qter4dceap1d5g@group.calendar.google.com&ctz=Europe/Berlin>`_ , are open for everyone
but mentioned team members are mandatory. The *General Information* discussion of each team and community (*info*)
names its members, meeting, Slack channel and backlog; the meeting minutes are public and posted in the
`GitHub Discussions <https://github.com/orgs/eclipse-score/discussions>`_.

.. list-table::
   :header-rows: 1
   :widths: 28 54 18

   * - Meeting
     - What happens
     - Links
   * - **Project Lead Circle (PLC)**
     - Status of milestones, bugs and open feature requests; review of product increments, epics and tasks;
       decisions on releases, versioning, scope and escalations.
     - `info <https://github.com/orgs/eclipse-score/discussions/104>`__ · `minutes <https://github.com/orgs/eclipse-score/discussions/516>`__
   * - **Leads Alignment** (Project Leads, Community Leads, Feature Team Leads)
     - All leads sync: cross-team dependencies, blockers, information from the PLC to the teams and
       escalations from the teams to the PLC.
     - `minutes <https://github.com/orgs/eclipse-score/discussions/434>`__
   * - **Architecture Community**
     - Architecture questions, contribution pitches and FEP reviews; cancelled when there are no agenda items.
     - `info <https://github.com/orgs/eclipse-score/discussions/110>`__ · `minutes <https://github.com/orgs/eclipse-score/discussions/2457>`__
   * - **SW Development Process Community**
     - Process development (news, updates, improvements), safety, security and quality management, process
       implementation in the tooling.
     - `info <https://github.com/orgs/eclipse-score/discussions/108>`__ · `minutes <https://github.com/orgs/eclipse-score/discussions/407>`__
   * - **Safety Topics / Safety Management**
     - Safety management and safety analyses across modules.
     - `minutes <https://github.com/orgs/eclipse-score/discussions/2234>`__
   * - **Security Topics / Security Management**
     - Security management, threat analyses and security topics across modules.
     - `minutes <https://github.com/orgs/eclipse-score/discussions/2226>`__
   * - **Infrastructure Community**
     - Toolchains (C++, Rust, Python), CI/CD, devcontainer, docs-as-code, repository standards.
     - `info <https://github.com/orgs/eclipse-score/discussions/107>`__ · `minutes <https://github.com/orgs/eclipse-score/discussions/236>`__
   * - **Testing Community**
     - Test strategy, ITF and test tooling.
     - `info <https://github.com/orgs/eclipse-score/discussions/109>`__ · `minutes <https://github.com/orgs/eclipse-score/discussions/2391>`__
   * - **Integration & Release** (reference_integration)
     - Integration status, results of the weekly pre-release check, release preparation (release branches,
       release notes, known issues).
     - `info <https://github.com/orgs/eclipse-score/discussions/2884>`__ · `minutes <https://github.com/orgs/eclipse-score/discussions/1595>`__
   * - **Feature Team meetings**
     - Progress, issue and PR triage, planning of the module:
       Baselibs (`info <https://github.com/orgs/eclipse-score/discussions/1223>`__, `minutes <https://github.com/orgs/eclipse-score/discussions/2390>`__),
       Communication/IPC (`info <https://github.com/orgs/eclipse-score/discussions/112>`__, `minutes <https://github.com/orgs/eclipse-score/discussions/categories/communication-ft>`__),
       Lifecycle (`info <https://github.com/orgs/eclipse-score/discussions/1798>`__, `minutes <https://github.com/orgs/eclipse-score/discussions/2386>`__),
       Logging (`info <https://github.com/orgs/eclipse-score/discussions/114>`__, `minutes <https://github.com/orgs/eclipse-score/discussions/categories/logging-ft>`__),
       Persistency (`info <https://github.com/orgs/eclipse-score/discussions/116>`__, `minutes <https://github.com/orgs/eclipse-score/discussions/2518>`__),
       Config Management (`info <https://github.com/orgs/eclipse-score/discussions/2283>`__, `minutes <https://github.com/orgs/eclipse-score/discussions/2311>`__),
       Time (`info <https://github.com/orgs/eclipse-score/discussions/2890>`__, `minutes <https://github.com/orgs/eclipse-score/discussions/2645>`__).
     - see each team

.. _pmp_pm_meetings_interaction:

How the meetings work together
""""""""""""""""""""""""""""""

.. image:: _assets/project_meetings.drawio.svg
   :alt: S-CORE meetings and the main processes between them
   :align: center
   :width: 75%

|

#. **Feature request:** a Feature Team (or any contributor) brings a FEP to the **Architecture Community**;
   it is reviewed there, goes through the Final Comment Period and ends as a Decision Record, which the
   **PLC** sees for its roadmap.
#. **Integration & release:** Feature Teams release their modules; the **reference_integration** meeting
   checks them every week in the pre-release check and prepares the platform release, which the **PLC**
   approves.
#. **Status & escalation:** Feature Teams report status and blockers to the **Leads Alignment**; what cannot
   be solved there goes to the **PLC**, and decisions flow back the same way.
#. **Rules & tooling:** the **Process, Safety and Security** meetings define the rules, **Infrastructure and
   Testing** provide toolchains, CI and test frameworks that all Feature Teams use.


.. _pmp_pm_repository_structure:

Repository structure
++++++++++++++++++++
The Platform follows a multiple repositories approach. The root repository is

.. _pmp_pm_root_repository:

https://github.com/eclipse-score.

It contains among others:

- :ref:`stakeholder requirements <Stakeholder_Requirements>`
- documentation of all :ref:`platform features <features>`, features flags,
  feature requirements and architecture
- build system including *S-CORE* specific *macros* and *rules*
- integration rules for software modules.

which are stored in the :ref:`Folder Structure of Platform Repository <platform_folder_structure>`.


Every software module has its own repository, that contains among others:

- multiple components
- their requirements
- architecture
- implementation
- tests

within the following :ref:`Module Folder Structure <module_folder_structure>`.


.. _pmp_pm_codeowners:

Codeowners
^^^^^^^^^^
While creating a new repository, :ref:`Project / Technical Leads <pmp_pm_plctlc>` nominate initial `CODEOWNERS <https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners#codeowners-and-branch-protection>`_,
whose review is mandatory for merging PRs to the repository and who are at the end allowed to merge PRs to the repository as well as maintaining it.

Possible members are software developers , who

- understand how the particular feature works or should work
- are the initial authors of the software
- and are :need:`Committers <rl__committer>`

The Codeownership has to be regularly updated and changes have to be documented.

Planning & Tracking
+++++++++++++++++++

Cadence
^^^^^^^

Iteration
"""""""""
The Project calendar is divided into iterations. Each iteration is two weeks long.

Release Frequency
"""""""""""""""""
After every 3rd iteration, the work is baselined into a Release.


Planning & Tracking Infrastructure
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
The planning and tracking of the work is done inside **GitHub**.
GitHub **Issues** are used to document all necessary work packages.

Issues
^^^^^^
To organize the work :ref:`Github Types <pmp_pm_issue_types>`,  :ref:`GitHub Labels <pmp_pm_gh_labels>` and
:ref:`GitHub Projects <pmp_pm_gh_projects>` are used.
The Progress of the work is documented with help of the :ref:`Status of an Issue <pmp_pm_issue_status_flow>`.


.. _pmp_pm_issue_types:

Issues Types
""""""""""""

.. image:: _assets/score_project_management_issue_types.drawio.svg
   :width: 900
   :alt: Issue Types
   :align: center

|

Architectural Issues
""""""""""""""""""""

.. _pmp_pm_feature_request:

**Feature Request**

A *Feature Request* represents an independent work package used to describe and
track a high-level request for the project. *Feature Request* work packages can be linked to
other work packages, including as a parent to child Task issues used for implementation tracking once a FEP is accepted. *Feature Request* covers new Features as well as significant modifications of existing Features.

Feature Requests are governed by the FEP Track (see the :ref:`Feature & Enhancement Proposal (FEP) <feature_request_guideline>`): the :ref:`Architecture Community <pmp_pm_arc>` owns the review via a Shepherd and Final Comment Period. The :ref:`Project / Technical Lead Circle <pmp_pm_plctlc>` triages incoming requests and is notified once a FEP enters its Final Comment Period, for roadmap awareness. Feature Requests are part of the :ref:`Root Repository <pmp_pm_root_repository>`.

`About Features <https://eclipse-score.github.io/score/main/features/index.html>`_

`Feature Request issue template <https://github.com/eclipse-score/.github/.github/ISSUE_TEMPLATE/1a_FeatureRequest.yml>`_

.. _pmp_pm_component_request:

**Component Request**

A *Component Request* represents an independent work package used to describe modifications inside a *Feature*, either adding new components or modifying existing ones.
*Component Request* work packages can be linked to other work packages, but they must not be treated as parent work packages. They shall be discussed with
:ref:`Architecture Community <pmp_pm_arc>` and the issues are owned by a Team and are part of the Team`s main repository..

`About Components <https://eclipse-score.github.io/score/main/modules/index.html>`_

`Component Request issue template <https://github.com/eclipse-score/.github/.github/ISSUE_TEMPLATE/1b_ComponentRequest.yml>`_


Planning Issues
"""""""""""""""

.. _pmp_pm_product_increment:

**Product Increment**

A *Product Increment* represents the highest level in the work package hierarchy and
cannot be linked as a child of another issue. If you need to group multiple *Product Increment* work packages,
labels have to be used. One *Product Increment* is the planning element for a version of a :ref:`Module <modules>`.
A *Product Increment* can have multiple *Epic* work packages as children. *Product Increments* are owned by
:ref:`Project / Technical Lead Circle <pmp_pm_plctlc>` and are part of the :ref:`Root Repository <pmp_pm_root_repository>`.

`Product Increment issue template <https://github.com/eclipse-score/.github/.github/ISSUE_TEMPLATE/2_ProductIncrement.yml>`_

.. _pmp_pm_epic:

**Epic**

An *Epic* is the primary planning work package for development teams.
*Epic* work packages should be scoped in a way that allows them to be completed within
a release cycle of the S-CORE project.
While an *Epic* can be implemented by multiple team members, it is recommended
that one developer takes main responsibility for its completion. Quality assurance activities,
such as code reviews, can be performed by other team members.
*Epics* are typically grouped under an *Product Increment*. However, an *Epic* work package can also exist
as a standalone work package if its outcome represents a complete functional improvement,
making a related *Product Increment* work package unnecessary.
Sometimes support of other teams might be necessary for the completion of the work, therefore an
*Epic* can have team-internal and team-external *Task* child issues. *Epics* are owned by a Team and are part
of the Team`s main repository.

`Epic issue template <https://github.com/eclipse-score/.github/.github/ISSUE_TEMPLATE/3_ProductIncrement.yml>`_

.. _pmp_pm_task:

**Task**

A *Task GitHub Issue* represents the smallest unit of planning and typically corresponds
to a concrete piece of work to be completed, such as by a developer. *Task* work packages are usually
grouped under an *Epic* work package.
In certain cases, a *Task* may exist as a standalone *GitHub Issue*.
However, standalone *Task* work packages must not be grouped using labels.
If multiple *Task* work packages are related, a *Epic* work package should be created instead,
with all associated *Task* work packages added as child work packages under that *Epic*. *Tasks* are owned by a Team and are part
of any Team`s repository.

`Task issue template <https://github.com/eclipse-score/.github/.github/ISSUE_TEMPLATE/4_Task.yml>`_

.. _pmp_pm_bug:

**Bug**

A *Bug GitHub Issue* is used to report any kind of problem or malfunction. It is considered
a special type of work package and follows the same rules as regular *Epic* work packages,
with the key difference that it focuses on fixing defects in existing functionality
rather than creating or extending functionality. *^Bugs* are owned by a Team and are part
of any Team`s repository.

`Bug issue template <https://github.com/eclipse-score/.github/.github/ISSUE_TEMPLATE/5_Bug.yml>`_

.. _pmp_pm_issue_status_flow:

Issue Status
""""""""""""
Each *GitHub issue* has a **Status** depending on the :ref:`GitHub Project <pmp_pm_gh_projects>`,
we use the following Standard Flow for all :ref:`Issue Types <pmp_pm_issue_types>`:

.. image:: _assets/score_project_management_issue_status_flow.drawio.svg
    :width: 900
    :alt: Issue Status
    :align: center

Issue Attributes
""""""""""""""""
- Standard Attributes
    - Assignees
    - :ref:`Labels <pmp_pm_gh_labels>`
    - :ref:`Type <pmp_pm_issue_types>`
- Common Project Attributes
    - :ref:`Status <pmp_pm_issue_status_flow>`
    - Priority (1 - High, 2 - Middle, 3 - Low)
    - Size (S - Day, M - Week, L - Month, XL - Quarter)
    - (planned finishing) Iteration



Issue Templates
"""""""""""""""
Templates defined in *GitHub* ensure the availability of the type relevant information for all issues.

Hierarchies
"""""""""""
Hierarchies are realized as parent-child relations with the `GitHub Sub-Issue Feature <https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues>`_.

Dependencies
""""""""""""
Dependencies are realized with blocked by or blocking relations described in the `GitHub Issue Dependency Feature <https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies>`_.

.. _pmp_pm_milestone:

Milestone
^^^^^^^^^
A milestone is indicating an important dedicated point in the schedule like
a Release or a Process Audit, etc.
`GitHub Milestones <https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones>`_ offer to connect *Issues* and *Pull Requests* to the `S-CORE-defined Milestones <https://github.com/eclipse-score/score/milestones>`_

.. _pmp_pm_release:

Releases
^^^^^^^^
*Releases* are special milestones and used for baselining of the development activities.

.. _pmp_pm_gh_labels:


Labels
^^^^^^
`GitHub Labels <https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels>`_ are used to organize Issues, Pull Requests etc. having same context. Although
Labels are powerful, the definition of new Labels shall be wisely done and organization wide used.
Therefore their management is limited to Organization owners.

The following `Labels <https://github.com/eclipse-score/score/labels>`_ are defined.

.. _pmp_pm_gh_projects:

GitHub Projects
^^^^^^^^^^^^^^^
The `GitHub Project Feature <https://docs.github.com/en/issues/planning-and-tracking-with-projects>`_
helps to plan the work and monitor its progress.

Multiple *GitHub Projects* are defined at https://github.com/orgs/eclipse-score/projects/.

Beside one for each (committee, community, feature) Team, there is one for `Feature / Component Requests <https://github.com/orgs/eclipse-score/projects/4>`_
and one for the complete `Roadmap <https://github.com/orgs/eclipse-score/projects/17>`_. Inside a GitHub Project, there is the possibility to generate different views
for Table, Board and Roadmap supporting Backlogs, Open Point or Task Lists and other useful perspectives.

.. image:: _assets/score_project_management_planning_overview.drawio.svg
    :width: 900
    :alt: Planning Overview
    :align: center



Kanban View
"""""""""""
The `GitHub Board <https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-board-layout>`_ is supporting the Kanban View, enabling to set the Work In Progress Limits.

.. image:: _assets/score_project_management_kanban.drawio.svg
    :width: 900
    :alt: Kanban View
    :align: center


Task List View
""""""""""""""
The `GitHub Table <https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-table-layout>`_ is supporting the List View, enabling to adapt the priority by reordering the rows.

Roadmap View
""""""""""""
The `GitHub Roadmap <https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-roadmap-layout>`_ is supporting the Road View, provididing a high-level visualization of your project across a configurable timespan.

Traceability
^^^^^^^^^^^^
To achieve traceability all *Pull Requests* have to be `linked <https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue>`_
to the corresponding *GitHub Issues*.

Planning of Work
^^^^^^^^^^^^^^^^

Generally, every team is responsible for planning its work within its own plan with the help of its :ref:`GitHub Project <pmp_pm_gh_projects>` filled with :ref:`Epics <pmp_pm_epic>`, :ref:`Tasks <pmp_pm_task>` and :ref:`Bugs <pmp_pm_bug>`.

The planning of :ref:`Feature Requests <pmp_pm_feature_request>` and :ref:`Component Requests <pmp_pm_component_request>` is in the responsibility of the :ref:`Architects <pmp_pm_arc>`,
whereas the overall top-down plan is in the responsibility of the :ref:`Project / Technical Lead Circle <pmp_pm_plctlc>` with the help of :ref:`Product Increments <pmp_pm_product_increment>`,
:ref:`Milestones <pmp_pm_milestone>` and :ref:`Releases <pmp_pm_release>`.

.. image:: _assets/score_project_management_process_issue_overview.drawio.svg
    :width: 600
    :alt: Planning Overview
    :align: center




Tracking Progress
^^^^^^^^^^^^^^^^^
The :ref:`Project / Technical Lead Circle <pmp_pm_plctlc>` regularly monitors the status of the work for upcoming Milestones and Releases in https://github.com/orgs/eclipse-score/projects/17/ based on
:ref:`Product Increments <pmp_pm_product_increment>`.


Dashboards
""""""""""

GitHub offers mechanism in form of charts to track issues:

- `Product Increments Open last 3 months <https://github.com/orgs/eclipse-score/projects/17/insights/4>`_
