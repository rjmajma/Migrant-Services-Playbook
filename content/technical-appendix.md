# Technical Appendix

This appendix is for the people who build, configure, secure, and operate the service. Use it with [Module 9](playbook.md#module-9), which sets out the decisions service leaders need to make. The practices below are a starting point for implementation and review, not a certification or a universal compliance standard.

The former Module 9's engineering guidance is consolidated here, alongside the technical data-sharing material from Module 4. The original draft remains available in the source package for comparison.

## Contents

- [A1 Records and exchange between systems](#a1)
- [A2 Version control and review](#a2)
- [A3 Testing and release](#a3)
- [A4 Performance and monitoring](#a4)
- [A5 Incident response and recovery](#a5)
- [A6 Authentication and access](#a6)
- [A7 Sensitive data and secrets](#a7)
- [A8 Vulnerabilities and dependencies](#a8)
- [Controls checklist](#controls-checklist)

<a id="a1"></a>

## A1 Records and Exchange Between Systems

Document the distinction between a person, a household, a service episode, and a legal or administrative case. Specify how records relate, which system maintains each field, and how corrections reach other systems.

Record matching needs a procedure for uncertain matches and errors. Similar names or dates of birth do not establish that two records refer to the same person. Review possible matches before taking consequential action, and provide a route for correcting wrongly linked records. Local identifiers need clear scope and ownership. Biometrics introduce additional protection and exclusion questions and should not be a default answer to missing identity documents.

| Exchange method | Use and tradeoff | Questions to resolve |
|---|---|---|
| Periodic file exchange | Useful for scheduled updates; information can become outdated between transfers | How are files encrypted, transferred, checked, retained, and deleted? Who resolves failed or duplicate imports? |
| API | A defined interface for requests and responses; can support frequent updates but creates dependencies | Who authenticates requests? What access is allowed? What happens if the other system is unavailable or changes its interface? |
| Shared database access | Can connect systems closely but couples access and changes to the same data structures | How are permissions separated? Can one team's changes break another service? Who approves and audits access? |

No method is inherently low-risk. Assess the information exposed, access controls, transfer process, and consequences of failure. Agree on definitions, permitted uses, correction, and retention before implementing an exchange. Minimize the information returned by each request.

## A2 Version Control and Review
<a id="a2"></a>

Store application code and non-secret infrastructure configuration in a shared repository. Keep a record of what changed, why, and who reviewed it. Protect the main branch and require a second person to review routine changes before they are merged.

Include environment-variable names and safe configuration templates when useful; keep secret values out of the repository and its history. Do not make undocumented changes directly to the live service. Define a controlled emergency procedure with approval, a record of the change, and follow-up review.

A reviewer should ask whether the change meets the requirement, handles unusual inputs, could break related work, exposes sensitive data, or makes the service harder to use. Automate routine checks so review can focus on behavior and risk.

**Optional code example:** the [Plataforma frontend API client](https://github.com/gutsiak-tech/plataforma/blob/5e518969643450355377807dfaf9d367dab5acf3/services/web-frontend/src/lib/api/client.ts) offers a concrete place to examine requests and response validation. Trace one measure from the requested fields to its display, including missing-data handling. The [example page](plataforma.md#assess-the-source-code) explains the data-access and reuse questions; this reference is not a security assessment of the project.

## A3 Testing and Release
<a id="a3"></a>

Use several types of tests:

- **Unit tests** check a small function, such as validation of a required field.
- **Integration tests** check connected components, such as saving an application and issuing a confirmation.
- **End-to-end tests** check a complete task, such as submitting an application and finding it in the staff view.
- **Usability and accessibility testing** examine whether people can understand and complete tasks with the devices and assistance they use.

Automated and manual checks serve different purposes. Automate repeatable checks of important behavior; use human judgment for usability, accessibility, and exploration of unexpected situations. Tests reduce risk but cannot prove that a system has no defects.

Continuous integration, or CI, automatically builds and tests proposed changes. Continuous delivery prepares tested changes for release, which may still require approval. Continuous deployment releases changes automatically after the configured checks. Failed tests block merging or release only when those rules have been configured. [GitHub Actions documentation](https://docs.github.com/en/actions/get-started/understand-github-actions) illustrates these mechanisms.

Use a separate staging environment to test changes under conditions that resemble production. Prefer synthetic or appropriately protected test data. Release in small increments and monitor the important workflows afterward.

Before release, define how the service will recover. Restoring old application code may not undo database changes or external actions. Check compatibility and plan a rollback, a forward correction, or data restoration as appropriate. Rehearse the chosen procedure. [AWS guidance on deployment risks](https://docs.aws.amazon.com/wellarchitected/latest/framework/ops04.html) provides implementation examples; its products are not required to apply the principles.

## A4 Performance and Monitoring
<a id="a4"></a>

Test expected demand and plausible peaks before launch or expansion, including document uploads and partner-system delays. Measure response time, error rates, and successful completion of critical tasks. A service being reachable does not mean people can submit an application.

Monitor partner dependencies and decide how the service should behave when they are slow or unavailable. Define thresholds that reflect user impact. Separate urgent alerts needing an immediate response from issues that can be reviewed during normal working hours. Assign coverage and escalation according to the service's needs.

Logs should record enough to investigate an incident: the action, time and time zone, outcome, and a limited correlation reference. Do not record passwords, access tokens, raw session tokens, identity documents, or unnecessary personal information. A user identifier may still identify a person; pseudonymization does not automatically make data anonymous. Restrict log access and retention. See the [OWASP logging guidance](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html).

## A5 Incident Response and Recovery
<a id="a5"></a>

Keep an incident runbook: instructions for declaring an incident, assigning roles, protecting evidence, restoring service, and communicating with staff and affected users. Agree with legal and data protection staff on applicable reporting duties and deadlines.

For an outage, confirm the affected tasks, assess recent changes, and use the recovery procedure appropriate to the failure. Verify that the service works for users before closing the incident. For suspected unauthorized access, containment and investigation may be needed alongside service restoration. A rollback alone does not address stolen credentials or exposed data.

**Illustrative example.** After a change to document validation, application submissions fail. Monitoring alerts the response owner. The team confirms the failing task, checks whether restoring the previous version is safe, restores service, verifies submissions, and informs support staff. It then investigates the defect in a test environment and records follow-up work. This is a teaching scenario, not a reported incident or a guaranteed recovery time.

After significant incidents, review what happened and what would reduce the chance or impact of recurrence. Assign owners and dates to follow-up work. Choose review and exercise intervals according to the service's risk and responsibilities; [AUTHOR Q08](open-questions.md#q08) remains open.

Agree on the **recovery time objective (RTO)**, the target time to restore service, and **recovery point objective (RPO)**, the amount of recent data loss the service can tolerate, expressed as time. Test the complete recovery process against these targets.

Keep protected backups separate from the risks affecting the live system. The 3-2-1 approach—three copies, two storage types, one off-site—is a useful planning pattern, not proof of recoverability. Another region alone does not protect against an attacker with credentials that can delete all copies. CISA recommends offline, encrypted backups and regular recovery testing. [CISA StopRansomware Guide](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf).

## A6 Authentication and Access
<a id="a6"></a>

Require multi-factor authentication for ordinary staff and administrator access, and prefer phishing-resistant methods where supported. Document and protect any emergency access arrangement. Separate the sign-in design for applicants from that for staff, taking account of shared devices, lost phones, recovery needs, and the sensitivity of the service.

Email verification does not establish strong authentication. NIST SP 800-63B-4 disallows email as an out-of-band authentication method within its framework and treats telephone-network methods as restricted. Select an appropriate method and recovery process rather than presenting email as a general MFA substitute. NIST also advises against routine forced changes to personal passwords unless there is evidence of compromise. These are reference requirements, not a statement that NIST applies to every jurisdiction. [NIST digital authentication guidance](https://pages.nist.gov/800-63-4/sp800-63b.html).

Assign permissions according to work responsibilities. Role-based access control groups permissions into roles such as caseworker, supervisor, or administrator. Keep routine access limited; separate and monitor elevated administrative access.

Review access when a person joins, changes responsibilities, or leaves. Disable the departing person's accounts and revoke sessions, tokens, and delegated access as appropriate. Do not disable an integration merely because its former owner has left: transfer ownership, remove that person's access, and rotate exposed or shared credentials through a controlled process.

Give each service account a named owner, limited permissions, and a documented purpose. Prefer managed or short-lived credentials where supported. Time-limit supplier access and review it when an engagement ends. Review human and non-human accounts at a frequency appropriate to the service, as well as after relevant changes.

## A7 Sensitive Data and Secrets
<a id="a7"></a>

Protect information in transit and in storage. Use HTTPS for browser access and secure authenticated connections between components. Encryption at rest helps protect stored data but does not prevent access through a compromised account with permission to read it. Check permissions as well as encryption settings.

Keep secrets—such as API keys, database credentials, and encryption keys—out of source code, build artifacts, and logs. Use a managed secret store or protected runtime mechanism. Environment variables can leak through diagnostics or child processes; do not describe them as secure storage by themselves. Document creation, use, expiry, revocation, and rotation of machine credentials. Personal password policy is a separate issue. [OWASP secrets management guidance](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).

Collect only fields needed for a defined purpose. Specify retention by category and account for applicable records duties, legal holds, and deletion from connected systems and backups. Agree on the lawful process with the responsible staff; no single retention period fits all services.

**Illustrative example.** A review finds that uploaded documents are publicly accessible because a test configuration remained enabled. Restrict access, preserve evidence, determine the potential exposure, involve incident and data protection leads, assess notification duties, and fix the configuration and release checks. Missing access logs can limit what can be established; they do not establish that no access occurred.

## A8 Vulnerabilities and Dependencies
<a id="a8"></a>

Maintain an inventory of software and third-party services. A software bill of materials, or SBOM, identifies software components and versions. Check whether it covers the deployed service and indirect dependencies; an inventory alone does not establish exploitability or protection.

Run dependency checks when code changes and on a schedule between releases. Assign an owner to assess findings. Prioritize by exposure, exploitation, impact, available mitigations, and applicable obligations. Use an emergency path where needed rather than waiting for a routine maintenance window. Record deadlines and exceptions. [NIST patch-management guidance](https://csrc.nist.gov/pubs/sp/800/40/r4/final) describes patching as ongoing risk management. The original 24–72-hour and two-week periods are not retained as universal standards; resolve [AUTHOR Q08](open-questions.md#q08).

Use current advice for the affected product and version. The earlier Log4Shell-style example suggested generic Java flags and environment changes; those are removed because mitigations differ by vulnerability and version. Consult the maintainer's advisory, such as [Apache's security advisories](https://logging.apache.org/security.html), and verify the deployed fix. If compromise is suspected, investigate it separately from patching.

Publish a monitored reporting contact. Where using `security.txt`, serve it over HTTPS at `/.well-known/security.txt`, include the required Contact and Expires fields, and maintain it. Publishing the file does not itself create a response process. [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116.html).

Assess suppliers' handling of data, access, subcontractors, incidents, and exit. An audit report or certification is one input: examine its scope, date, findings, and relevance to the service. Do not treat SOC 2 reporting and ISO 27001 certification as interchangeable guarantees. See [AICPA’s SOC overview](https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services) and [ISO’s description of ISO 27001](https://www.iso.org/standard/27001).

<a id="controls-checklist"></a>

## Controls Checklist

For each row, record **In place**, **Partial**, **Not addressed**, or **Not applicable with reason**. Include evidence, an owner, and an action date. Review on an agreed schedule and after material changes. The service owner and technical lead should agree which unresolved items prevent launch; this checklist does not supply an automatic approval rule.

| Area | Check | Status | Evidence, owner, and action date |
|---|---|---|---|
| Records | Person, household, and case records are defined; correction and uncertain matching are handled | | |
| Data exchange | Purpose, fields, access, error handling, retention, and partner responsibilities are agreed | | |
| Version control | Code and non-secret configuration have a shared history; secret values are excluded | | |
| Review | Routine changes receive peer review and required checks; emergency changes are controlled and recorded | | |
| Testing | Important tasks, integrations, accessibility, and unusual cases are tested appropriately | | |
| Test data | Staging uses safe data and has suitable access controls | | |
| Release | Releases are repeatable and monitored; merging and release rules are configured as intended | | |
| Recovery from changes | A rehearsed rollback or forward-recovery plan accounts for database and external effects | | |
| Performance | Expected demand and peaks have been tested, including important partner dependencies | | |
| Monitoring | Alerts reflect user impact; response coverage and escalation are assigned | | |
| Logging | Logs exclude credentials and unnecessary sensitive data; access and retention are controlled | | |
| Incident response | Roles, communications, evidence handling, and applicable notification duties are documented | | |
| Follow-up | Significant incidents produce tracked corrective actions and appropriate exercises | | |
| Staff access | Sign-ins use appropriate MFA; privileged and emergency access are limited and monitored | | |
| Applicant access | Sign-in, recovery, and assisted routes have been tested with intended users | | |
| Account lifecycle | Role changes and departures trigger access review and revocation | | |
| Service accounts | Integrations have owners and limited permissions; credentials have a managed lifecycle | | |
| Suppliers | Supplier access, data practices, incident duties, support, and exit arrangements are agreed | | |
| Encryption | Relevant connections and stored data are protected; permissions are reviewed separately | | |
| Secrets | Secret values are managed outside repositories and artifacts; exposure and revocation are addressed | | |
| Retention | Collection and retention are justified and deletion is implemented under applicable duties | | |
| Backups | Protected copies are separated from live-system failure and compromise risks | | |
| Restoration | Recovery has been exercised against agreed downtime and data-loss targets | | |
| Dependencies | Deployed components are inventoried and checked for vulnerabilities and maintenance status | | |
| Patching | Findings are assessed, prioritized, assigned, and verified after treatment | | |
| Disclosure | A monitored reporting channel exists; security.txt, if used, is valid and current | | |
| Documentation | Architecture, operating instructions, responsibilities, and partner dependencies are maintained | | |
| Continuity | More than one person can perform critical work; handover and support are funded | | |

Tool categories and selected references are maintained in [Resources](resources.md), rather than repeated in each section.
