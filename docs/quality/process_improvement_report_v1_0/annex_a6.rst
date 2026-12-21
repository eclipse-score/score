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

Annex A6 – Responsible and approving roles of the sampled pull requests
=======================================================================

Read on 2026-12-15 (GitHub API, reviews read with pagination).

**Sample:** all 14 pull requests merged into score ``main`` since release v0.10.0 (2026-11-05) that change
``docs/platform_management_plan/``, ``docs/quality/``, ``docs/safety/``, ``docs/security/`` or ``docs/score_tools/``.

**Roles required:** ``:responsible:`` and ``:approved_by:`` of the workflow that produces the changed work product
(process_description 2d56850). The plan documents without their own workflow (configuration, change, project,
tool, problem resolution, documentation management, role assignments) are parts of :need:`wp__platform_mgmt`
(:need:`wf__platform_cr_mt_platform_mgmt_plan`: responsible Project Lead, approved by Process Community).

**Role holders:**

- Project Lead: GitHub team ``automotive-score-project-leads`` (antonkri, anmittag, FScholPer, qor-lb); the project
  management plan names no holders (see I-14).
- Process Community: team ``community-process`` (ltekieli, pahmann, antonkri, PhilipPartsch, masc2023, FScholPer,
  qor-lb, johannes-esr, markert-r, aschemmel-tech, PandaeDo).
- Quality Manager: masc2023, PandaeDo, pahmann. Safety Manager: aschemmel-tech, masc2023, PandaeDo. Safety
  Engineer: PandaeDo, masc2023. Security Manager: masc2023, PandaeDo (role assignment records, annex A3).

**Rule:** PPA_01_01 is met when the responsible role is the author or an approver; PPA_01_02 when an approver holds
the approving role.

**CODEOWNERS** (score ``main``): ``docs/platform_management_plan/`` → pahmann, masc2023, aschemmel-tech, PandaeDo;
``docs/quality/`` → masc2023, pahmann, PandaeDo; ``docs/safety/`` → aschemmel-tech, masc2023, PandaeDo;
``docs/score_tools/`` → masc2023, aschemmel-tech, PandaeDo. The ruleset requires one approval and a code owner
review. No Project Lead is code owner of any of these paths.

.. list-table::
   :header-rows: 1

   * - PR

     - Merged
     - Changed work product
     - Author
     - Approved by
     - Responsible role involved (01_01)
     - Approving role approved (01_02)
     - Closes issue
   * - #3137
     - 2026-11-05
     - verification plan; tool evaluation list
     - RolandJentschETAS
     - AlexanderLanin, PandaeDo, anmittag
     - yes (committer)
     - yes (PL anmittag)
     - no
   * - #3437
     - 2026-11-06
     - change management plan
     - masc2023
     - PandaeDo
     - no (PL)
     - yes (Process Community)
     - no
   * - #3443
     - 2026-12-03
     - configuration management plan; release management plan
     - PandaeDo
     - AlexanderLanin, masc2023
     - no (PL)
     - config: yes (Process Community); release: **no** (PL)
     - no
   * - #3451
     - 2026-11-10
     - tool verification report docs-as-code
     - aschemmel-tech
     - masc2023
     - yes (contributor)
     - yes (committer)
     - no
   * - #3453
     - 2026-11-11
     - safety plan
     - aschemmel-tech
     - anmittag, masc2023
     - yes (SM)
     - yes (PL anmittag)
     - no
   * - #3516
     - 2026-11-23
     - software development plan
     - PandaeDo
     - RolandJentschETAS, masc2023
     - yes (committer)
     - **no** (PL)
     - no
   * - #3521
     - 2026-11-30
     - software development plan
     - PandaeDo
     - FScholPer, masc2023
     - yes (committer)
     - yes (PL FScholPer)
     - #2240
   * - #3525
     - 2026-12-01
     - quality plan, QMS report, development plan, safety documents
     - anmittag
     - 4og, antonkri, aschemmel-tech, masc2023, michaelsaborov
     - yes (QM masc2023 approved)
     - yes (PL antonkri)
     - #3483
   * - #3533
     - 2026-11-27
     - project management plan, release management plan
     - antonkri
     - anmittag, masc2023
     - yes (PL)
     - yes (Process Community; PL anmittag)
     - no
   * - #3545
     - 2026-12-15
     - platform DFA
     - aschemmel-tech
     - PandaeDo, anmittag, masc2023
     - yes (Safety Engineer PandaeDo approved)
     - yes (SM)
     - #2655
   * - #3546
     - 2026-11-27
     - configuration management plan (status valid)
     - aschemmel-tech
     - masc2023
     - no (PL)
     - yes (Process Community)
     - no
   * - #3547
     - 2026-11-27
     - tool verification report GitHub
     - aschemmel-tech
     - masc2023
     - yes (contributor)
     - yes (committer, SM, SecM masc2023)
     - no
   * - #3559
     - 2026-12-01
     - role assignment records
     - masc2023
     - FScholPer, aschemmel-tech
     - yes (PL FScholPer approved)
     - yes (Process Community)
     - no
   * - #3580
     - 2026-12-11
     - release management plan, glossary
     - PandaeDo
     - masc2023
     - no (PL)
     - release: **no** (PL); glossary: yes
     - #3579

**Results:**

- 01_02: 3 of 14 pull requests were merged without the approving role: the release management plan in #3443 and
  #3580, and the software development plan in #3516. In all three, the code owner review was given by a Quality
  Manager, as CODEOWNERS requires; CODEOWNERS does not name the Project Lead for any plan whose workflow requires
  the Project Lead's approval (quality, safety, security, verification, development, release plans, tool
  verification report approval).
- 01_01: in 4 of 14 the responsible role (Project Lead) took no part: #3437, #3443, #3546, #3580.
- 10 of 14 close no issue (I-15).
- Independence: #3443, #3516 and #3580 were authored by the auditing Quality Manager; these rows are part of the
  counter-check.
- No pull request in the period changed the security, vulnerability, problem resolution, tool management or
  documentation management plan.
