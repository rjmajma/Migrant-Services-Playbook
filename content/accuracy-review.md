# Accuracy Review

Completed 2 December 2026 against the supplied Master Draft. The review addressed consequential factual and technical claims, internal contradictions, numerical examples, and the sources retained in the revision. It did not verify unpublished project results or the missing Bogotá interview. Those are explicitly assigned to the author.

## Corrections Applied

| Original issue | Change in the revised draft | Basis |
|---|---|---|
| Fixed-price contracts described as incompatible with agile | Replaced with a choice of pricing arrangements appropriate to scope, risk, and local rules | [UK guidance](https://assets.publishing.service.gov.uk/media/648c3c98103ca6001303a097/Contracting_for_Agile_Guidance_Note.pdf), section 3, explicitly includes fixed-price agile contracts |
| “90-day pilot sprint” and Scrum shorthand | Pilot now contains shorter work cycles; clarified that Scrum sprints are one month or less | [Scrum Guide](https://scrumguides.org/scrum-guide.html) |
| Routine changes to personal passwords mixed with rotation of software credentials | Separated personal password policy from machine-credential management | [NIST authentication guidance](https://pages.nist.gov/800-63-4/sp800-63b.html) and [OWASP secrets guidance](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) |
| Email presented as a general compromise for authentication | Removed that recommendation and identified the NIST framework's restriction | [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) |
| User/session identifiers described as non-personal information | Removed that assurance; clarified logging risks and exclusion of session tokens | [OWASP logging guidance](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) |
| Environment variables presented as sufficient protection; checklist could imply committing their values | Secret values excluded; runtime delivery and exposure risks clarified | [OWASP secrets guidance](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) |
| CI/CD described as automatically blocking all failed changes | Distinguished delivery from deployment and made enforcement conditional on configuration | [GitHub Actions documentation](https://docs.github.com/en/actions/get-started/understand-github-actions) |
| Every deployment assumed reversible within 30 minutes | Recovery now accounts for database and external effects; timing is service-specific | [AWS deployment guidance](https://docs.aws.amazon.com/wellarchitected/latest/framework/ops04.html) and [rollback discussion](https://aws.amazon.com/blogs/database/part-4-build-resilient-applications-with-amazon-dynamodb-global-tables/) |
| Separate cloud region treated as sufficient backup separation | Added protection from shared failure and compromise; emphasized recovery exercises | [CISA guide](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf), official indexed excerpt; full direct retrieval unavailable |
| Universal patching deadlines and review intervals | Replaced with risk-based prioritization and explicit author decision on service targets | [NIST patch-management guidance](https://csrc.nist.gov/pubs/sp/800/40/r4/final) |
| Generic Log4Shell mitigation steps | Removed specific flags and environment changes; use the current advisory for the affected version | [Apache advisories](https://logging.apache.org/security.html) |
| Incomplete security.txt description | Added required Contact and Expires fields, HTTPS, and maintained reporting process | [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116.html) |
| SOC 2 and ISO 27001 treated as equivalent certifications | Distinguished reports from certification and required review of scope and relevance | [AICPA](https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services), [ISO](https://www.iso.org/standard/27001) |
| Opsgenie listed as a tool for new adoption | Removed the product catalog from the main text and did not carry this recommendation into resources | [Atlassian](https://www.atlassian.com/licensing/opsgenie): new sales ended 4 June 2025; support ends 5 April 2027 |
| Case-management options presented as mutually exclusive categories | Explained that license, hosting, and support arrangements overlap; narrowed examples | [Primero](https://www.primero.org/), [DHIS2 Tracker](https://dhis2.org/tracker/) |
| File exchange described as low-risk | Removed the blanket claim; compare access, exposure, transfer, and retention controls | Technical review of the stated design assumptions; no exchange method alone establishes safety |
| Data-sharing approval and policy interpretation assigned universally to a coalition | Marked example responsibilities and asked the author to confirm actual authority | Jurisdiction-dependent; Q06 remains open rather than asserting legal advice |
| Majority readiness treated as a sufficient decision rule | Removed the implied approval; marked the decision rule for the author | Internal reasoning gap; Q01 remains open |
| Before-and-after metrics implied causation | Added consideration of staffing, demand, policy, and case mix | Measurement clarification; no causal evidence supplied for the examples |
| Precise case-study results without sources | Marked the cases and figures pending verification; did not invent citations or relabel them as fictional | Q02–Q04 |
| Committees dismissed while offered later as a governance model | Reframed around authority, responsibilities, and follow-through | Internal contradiction corrected |
| Open-source status could be inferred from a public repository | Plataforma described as a public repository, with licensing left to confirm | Repository metadata and the [Open Source Definition](https://opensource.org/osd) |

## Plataforma Check

The [repository](https://github.com/gutsiak-tech/plataforma) was reviewed through its README, file listing, and GitHub metadata. It describes a prototype focused on municipal labor-market data and notes that the full processed dataset is separate. No homepage or license was identified in the checked metadata. The platform was not installed or run; no claim about production readiness, security, migration outcomes, or demonstrated program impact has been added.

## Remaining Limits

- Figures and field results in Q02–Q04 require the author's evidence.
- The Bogotá case needs the later version and source reconciliation before a substantive accuracy review can be completed. The older case has not been merged.
- Country-specific procurement and privacy obligations remain with Q06.
- Product pricing, free tiers, and long vendor lists were removed rather than carried forward as verified recommendations.
- Selected public links were inspected, but access failures are distinguished from broken links. The CISA direct retrieval limitation is recorded in Resources; the old generic UNHCR link was replaced with an accessible, specifically labeled privacy-notice example.

The [open-question list](open-questions.md) separates these unresolved matters from corrections already applied.


## Added Software Examples — Checked 2 December 2026

Module 4 now compares three established open-source projects by their documented purposes, rather than ranking their suitability for migrant services. The descriptions were checked against [Primero's product page](https://www.primero.org/), [its open-source information](https://www.primero.org/technology), [DHIS2's Tracker overview](https://dhis2.org/tracker/), [CiviCRM's project information](https://civicrm.org/about), and [the CiviCase guide](https://docs.civicrm.org/user/en/latest/case-management/what-is-civicase/). These are capability examples, not deployment assessments. Primero's [support information](https://www.primero.org/about-us) distinguishes code availability from access arrangements for specialist configurations. No adoption counts or comparative popularity ranking are asserted.
