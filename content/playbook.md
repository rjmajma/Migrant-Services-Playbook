# Migrant Digital Service Playbook

**Working draft — revised 2 December 2026.** Author questions are marked where they arise and collected in [Open questions](open-questions.md). Resolve those notes before publication.

## Overview

People seeking migrant services may have to provide the same information to several agencies, follow conflicting instructions, and make repeated visits to complete an application. Staff spend time checking records and coordinating referrals, often without a clear view of what happens next.

This playbook helps government teams and partner organizations improve those services. Use it to define a problem, decide whether a digital change would help, plan a pilot, and assess whether to expand it. Adapt the guidance to local responsibilities, resources, and legal requirements.

## Who This Is For

The main playbook is for service directors, program managers, policy advisers, government leaders, and project teams. It focuses on decisions and working practices. Technical teams can use the [engineering appendix](technical-appendix.md) for implementation and operational checks. The [glossary](glossary.md) explains terms used in both.

## How to Use It

- **Considering a change:** start with Modules 1 and 2, then examine the relevant service area.
- **Planning a pilot:** use Modules 3–7 to define the work, team, and responsibilities.
- **Running or expanding a service:** use Modules 8 and 9 to review results, funding, reliability, and protection of personal information.

## Contents

1. [Understand where services break down](#module-1)
2. [Assess readiness and decide what comes first](#module-2)
3. [Improve intake](#module-3)
4. [Choose and sustain a case management system](#module-4)
5. [Run a pilot and learn from it](#module-5)
6. [Design with the people who use the service](#module-6)
7. [Coordinate across agencies](#module-7)
8. [Decide whether and how to expand](#module-8)
9. [Keep the service safe and reliable](#module-9)

Supporting material: [Technical appendix](technical-appendix.md) · [Glossary](glossary.md) · [Resources and links to add](resources.md) · [Version history](version-history.md)

# PART I: THE FOUNDATIONS FOR DIGITAL REFORM


---

<a id="module-1"></a>

## Module 1. Understand Where Services Break Down

Before selecting tools or vendors, identify where people struggle to get help and where staff repeat work. The examples below show problems that can arise when agencies and partner organizations collect information separately, use different processes, or cannot coordinate referrals.

### 1.1 Fragmented Information and Documentation

Agencies and partner organizations often collect information about the same person in separate systems. Intake is the first process for collecting information and assessing what help someone needs.

#### How This Happens in Practice

- A city social services office collects intake data using one internal database.
- A workforce agency issues its own participant ID for job placement programs.
- A national authority manages regularization—the process of obtaining lawful immigration status—in a separate system. The process and requirements differ by country.
- NGOs maintain spreadsheets to track assistance and documentation support.

Different identifiers make records harder to connect. Interoperability means that systems can exchange information and use it correctly. Linking records should serve an agreed purpose, with access limited to the information each agency needs.

#### Resulting Challenges

- Migrants must repeatedly submit the same documents across agencies, which can also lead to duplicate records.
- Caseworkers manually verify information through email or phone calls.
- Employers cannot easily validate documentation status.
- Agencies lack a unified view of service history.

> **Example Scenario**
>
> A migrant applies for temporary housing assistance. The city creates a local case ID, which ideally follows them throughout their government interactions.
>
> Weeks later, the same individual applies for a job training program, which generates a separate identifier and requires information to be resubmitted. When the migrant's regularization status changes, neither system updates automatically.
>
> The migrant experiences delay and confusion. Agencies duplicate verification work. No institution has a clear record of the services the person has received.

---

### 1.2 Disconnected Case Management Across Institutions

Even when digital tools exist, they often operate in isolation, making it difficult to share information. This leads to inconsistent follow-up and less reliable data on outcomes and geographic needs.

> **Example Scenario**
>
> A migrant receives mental health counseling and is referred to a municipal employment program. Because the systems are not connected, the migrant must reapply and resubmit all of their information. If they drop out of the employment program, there is no way to tie it back to other needs, like employment permission paperwork. At the system level, policymakers cannot track how many migrants move from intake to employment within a defined timeframe.

---

### 1.3 Difficulty Finding and Using Services

From the user perspective, service systems often feel confusing and unpredictable. Even when programs exist, understanding how to access them requires navigating multiple agencies, websites, and informal information channels.

A municipal website may describe housing support, while immigration requirements appear on a national portal and appointments are booked elsewhere. People must work out how those steps fit together.

When requirements change, agencies need to update all relevant guidance. Inconsistent information can lead to incomplete applications and repeated visits to clarify the next step.

> **Example Scenario**
>
> A newly arrived migrant attempts to understand how to regularize their status. They find three different web pages with inconsistent information. An appointment must be booked in person. Required documentation is unclear. After submission, there is no digital way to check progress. The result is repeated in-person visits, misinformation, and increased vulnerability to exploitation.

---

### 1.4 Limited Visibility Into System Performance

Fragmentation does not only affect migrants. It limits governments' ability to understand how their systems are functioning. Even basic operational questions become difficult to answer:

- How long does it take, on average, for a migrant to move from intake to employment?
- At which stage do most applicants drop out?
- Where are documentation bottlenecks most acute?
- Which neighborhoods experience the highest service demand?

Without agreed definitions and reliable records, staff may have to reconcile data manually to answer these questions. Start by defining each measure, its source, and who will maintain it.

> **AUTHOR Q02 — Confirm whether the figures below and the health-service example in Module 2 are illustrative or documented. They are unverified draft figures.** [Resolve Q02](open-questions.md#q02).

| Helpful Metrics for System Insight | Data Example |
|---|---|
| Initial Intake to Eligibility Screening | 4 business days |
| Applicant Drop-Off Rate by Stage | 1,200 submitted intake. Of those: 980 completed screening (82%), 650 uploaded documents (66% of prior stage), 520 received approval |
| Geographic Demand Concentration | Neighborhood A: 610 / B: 420 / C: 290 |

---


<a id="dashboard-example"></a>

#### Example: Read the Figures Before Using Them

A team planning employment support may use labor-market data alongside its own service records. [Plataforma](https://github.com/gutsiak-tech/plataforma), a project for exploring formal employment in Paraná, Brazil, illustrates this kind of analysis. Its charts can provide context; they cannot show how long an application takes or where a referral fails.

Use the guided views below to practice three checks that also matter when reviewing service figures: look behind a net total, compare periods, and distinguish missing records from zero activity. **All figures are synthetic. This illustration was built for the playbook and is separate from the Plataforma application.**

1. Select **Three-month view**. Compare Maringá's hires and separations with its net change.
2. Select **February view**. Does the overall increase describe every month?
3. Select **Missing records**. What would you check before treating the empty result as zero?

<iframe class="demo-frame" src="assets/demo.html" title="Guided dashboard example: compare totals, monthly changes, and missing records using synthetic data" loading="lazy"></iframe>

In this sample, Maringá's three-month increase of 48 includes a February decrease of 32. The total conceals a different monthly pattern, while the missing-records view leaves a gap that needs checking. Neither observation explains what happened in a service.

**Apply the checks to your service:** choose one measure from the table above. Record its definition, reporting period, source, and any missing records, then name who will verify it. Use that evidence when deciding what to investigate in sections 1.5–1.7.

<p class="demo-links"><a href="plataforma.html">See the actual Plataforma screenshot and source-code notes</a> · <a href="assets/demo.html">Open the guided example on its own</a></p>

> **AUTHOR Q07 — Confirm the project credit, our team's contribution, and the preferred public demonstration link.** [Resolve Q07](open-questions.md#q07).

### 1.5 Choose a Change That Addresses the Problem

Putting a form online can leave repeated data entry and manual checks unchanged. Before buying software, map the steps people and staff must complete. Decide which steps can be simplified, which information can be reused lawfully, and who will be responsible for the revised process.

A digital change may help, but policy changes, clearer guidance, or better coordination may address the problem more directly.

---

### 1.6 What Digital Improvement Involves

Useful improvements can include collecting less information, providing clearer application guidance, coordinating referrals, and giving staff a reliable record of what should happen next. Test the proposed change with the people who will use and operate the service.

Collect and link only the information needed for the agreed purpose. Keep assisted and non-digital routes available where people need them. See the [GOV.UK Service Standard](https://www.gov.uk/service-manual/service-standard) for a reference on designing services across channels.

---

### 1.7 Decide What to Investigate First

Choose one service problem and identify what you need to learn before acting. Use Module 2 to assess whether the agencies, staff, funding, and legal arrangements can support a pilot.

---

<a id="module-2"></a>

## Module 2. Assess Readiness and Decide What Comes First

Use this assessment to agree on what must be in place before a pilot begins. Include service leaders, frontline staff, technology teams, legal advisers, and finance or procurement staff. Different answers help identify assumptions that need to be resolved.

### 2.1 Readiness Assessment

Discuss the five areas below. Record the evidence behind each assessment and assign the next action to a named person. This is a discussion aid; it is not a validated scoring instrument.

| Area | Status: not ready, partly ready, or ready | Evidence | Next action and owner |
|---|---|---|---|
| Problem clarity | | | |
| Agency agreement and decision authority | | | |
| Legal authority and data governance | | | |
| Staff, budget, and operational capacity | | | |
| Pilot scope and evaluation | | | |

---

### 2.2 Readiness Domains

For each area, discuss the question, the evidence available, and what is still missing.

#### Domain 1: Problem Clarity

Is there a clearly defined service failure that digital reform would address? Institutions are ready in this domain when the bottleneck is documented and understood, the affected population is clearly defined, there is agreement across agencies about the core problem, and baseline indicators are known.

Warning signs include vague goals such as "modernize the system" or disagreement about what is broken. If this domain is weak, the first step is a focused diagnostic effort: mapping the service journey, identifying friction points, and establishing baseline metrics.

> **Example: Access to Neighborhood Health Services**
>
> **AUTHOR Q02 — Figures are unverified. Confirm their source or label them illustrative.** [Resolve Q02](open-questions.md#q02).
>
> **Poorly Framed:** "We need a digital health access portal."
>
> **Well Framed:** "Only 42% of newly arrived migrants complete a primary care visit within 60 days of intake. The primary bottleneck is address verification, which delays eligibility confirmation and clinic assignment."
>
> - Median time from intake to health eligibility confirmation: 18 days
> - 37% of applicants are asked to resubmit proof of address
> - 22% drop off after documentation request
>
> Reform target: Reduce documentation-related delay by 50% within 6 months. This is a system problem, not a "portal" problem.

#### Domain 2: Institutional Alignment

Are the relevant agencies willing and able to coordinate? Readiness requires a senior sponsor with decision-making authority, engagement from migration, IT, legal, and finance stakeholders, clear ownership of implementation, and willingness to establish lawful data-sharing mechanisms.

Warning signs include siloed decision-making, unclear governance, or reliance on IT teams to carry reform independently.

> **Agree on Who Can Decide**
>
> Give the project an accountable owner with authority to resolve decisions within an agreed scope. Record which decisions still require approval from individual agencies and how disagreements will be escalated.

#### Domain 3: Legal and Data Governance Foundations

Can information be shared securely and lawfully? Readiness requires clarity on legal authority for data collection and sharing, defined privacy safeguards, identified data stewards, and a shared understanding of what data is necessary—and what is not.

Warning signs include uncertainty about data-sharing legality, informal information exchange through email or spreadsheets, or absence of documented data protocols. Digital infrastructure without governance foundations creates risk.

#### Domain 4: Operational Capacity

Is there sufficient capacity to design, launch, and manage a pilot? Readiness includes a small team with the necessary service, design, and technical skills with dedicated time, budget for pilot implementation, procurement pathways that allow iteration, and realistic scope relative to staffing.

Warning signs include overextended staff, procurement schedules that do not fit the proposed work, or expectations of an immediate citywide launch. Choose a pilot the available staff and budget can support.

#### Domain 5: Pilot and Measurement Readiness

Can the reform be tested before scaling? Readiness requires a defined pilot scope (90–180 days), clear success metrics, mechanisms for collecting user feedback, and commitment to evaluation before expansion.

Warning signs include pressure to launch systemwide immediately or absence of measurable outcomes. Agree on how you will judge the pilot before it starts.

---

### 2.3 Use the Assessment to Plan the Next Step

> **AUTHOR Q01 — Define the readiness decision rule. Which unresolved issues must prevent a pilot from starting, who can accept other risks, and what evidence is required?** [Resolve Q01](open-questions.md#q01).

Record gaps and the actions needed to address them. The number of areas marked ready is not, by itself, an approval to proceed. Use the relevant modules to investigate gaps, then complete the assessment before committing to a pilot.

The author still needs to specify the approval rule. Until that is settled, this draft does not provide a go/no-go threshold.

---

# PART II: CORE SYSTEM MODULES


---

<a id="module-3"></a>

## Module 3. Improve Intake

Intake is where people first provide information, submit documents, and learn whether a service can help them. When agencies repeat these steps, applicants and staff spend time supplying and checking the same information. Start by identifying which steps cause avoidable work.

### 3.1 Common Intake Failure Patterns

Before redesigning intake, institutions should identify which failure patterns are present.

#### 1. Multiple Entry Points With No Coordination

Different agencies maintain separate intake forms and identifiers. Information collected at one entry point is not visible to another. Example: A migrant registers for food assistance through a municipal portal, then must complete a separate intake process for legal support through a partner NGO.

#### 2. Over-Collection of Information

Intake forms often request more data than necessary, increasing processing time and discouraging completion. Example: A job placement intake form requires detailed housing history unrelated to employment eligibility.

#### 3. Manual Document Verification

Documents are submitted physically or via email. Verification is handled manually and inconsistently. Example: Staff send WhatsApp messages or emails to confirm documentation status across departments.

#### 4. No Persistent Identifier

Individuals receive different identifiers across programs, making cross-service tracking difficult. Example: A workforce program ID does not link to the intake record used for housing assistance.

These problems can delay access before a person reaches the service itself.

---

### 3.2 What Modernized Intake Looks Like

Improving intake means agreeing on what information to collect, how to check it, and how participating agencies may use it. The main choices include:

- An agreed set of fields and definitions across participating agencies.
- Clear definition of minimum required information.
- Digital submission options that reduce repeated data entry.
- Secure document upload and verification processes.
- A reference number that stays with a person or record over time; specify which it identifies and how errors can be corrected.
- Defined rules for lawful data sharing.

In practice, this could range from a shared intake portal across municipal departments, to a coordinated intake system between city and NGO partners, to a digital pre-registration layer that feeds into existing systems. The design should reflect local authority and capacity.

---

### 3.3 Case Study: Coordinated Intake Reform in Practice

> **AUTHOR Q03 — Identify the city, dates, sources, and status of the intake case. Confirm the claimed outcomes before publication; the diagram notes refer to Mexico City.** [Resolve Q03](open-questions.md#q03).

**Context:** Prior to reform, migrant services were delivered across municipal agencies and partner organizations. Each maintained its own intake form and internal tracking system. Leadership identified three recurring issues: repeated document submission, delays caused by manual cross-verification, and inability to measure movement from intake to employment support.

Rather than launching a broad identity overhaul, the city began by redesigning intake for a single service pathway: employment access.

**Intervention:** The pilot focused on:
1. Creating a shared intake data model for participating agencies.
2. Defining a minimum information needed for the service required at entry.
3. Introducing digital document upload at intake.
4. Assigning a persistent local identifier usable across participating departments.
5. Establishing clear governance rules for data visibility.

The reform did not replace existing systems immediately. Instead, the intake layer fed structured data into downstream systems already in use.

**Service Flow (Before vs. After)**

Before: Migrant completes paper intake at workforce office → Later completes separate intake at social services → Documents verified manually via email → No shared identifier across programs.

After: Migrant completes unified intake form → Documentation uploaded once → Persistent identifier created → Participating agencies access intake record through defined permissions.

> **DIAGRAM PENDING — Mexico City service pathway.** An earlier diagram is on page 64 of the supplied feedback PDF. It repeats a documentation step. Confirm the sequence and agency names before integration. [Resolve Q09](open-questions.md#q09).

**Reported outcomes in the supplied draft, pending Q03:** Within the pilot scope, the city observed reduced duplicate data entry, shorter intake processing time, fewer manual verification exchanges, and clearer visibility into employment program enrollment. The pilot also surfaced governance questions that required clarification before scaling.

---

### 3.4 Questions to Take From the Case

Which service could be improved first? What information can be removed from intake? Which agency agreements must be in place? What evidence would show that the change reduced work for applicants or staff?

Confirm the case evidence under Q03 before presenting these as demonstrated lessons.

---

### 3.5 Decision Framework: Is Intake Modernization the Right Starting Point?

Use the following guiding questions:

- Do migrants currently submit the same information multiple times?
- Are there multiple identifiers across programs?
- Is manual document reconciliation common?
- Is intake data incomplete or inconsistent across agencies?
- Does intake delay downstream services?

If most answers are yes, intake may be a useful place to start. If the primary bottleneck lies in policy approval or legal review rather than information capture, intake reform alone will not resolve the issue.

---

### 3.6 Implementation Considerations

**Governance Questions:** Who owns the intake system? Which agencies must participate? What data is mandatory versus optional? What data may be shared, and under what conditions?

**Technical Considerations:** Does intake integrate with existing case management systems? Is there a unique identifier strategy? How will document uploads be stored and secured? Can the system operate in low-connectivity environments?

**User Experience Considerations:** Is the intake process multilingual? Is it mobile-friendly? Can users save progress? Is assistance available for those with limited digital literacy?

The simplest intake redesign that reduces duplication is preferable to a highly complex system that overreaches.

> **DIAGRAM PENDING — Case statuses.** An earlier diagram is on page 65 of the supplied feedback PDF. Confirm the relationship between pilot selection, service eligibility, and case closure. [Resolve Q09](open-questions.md#q09).

---

### 3.7 Plan an Intake Pilot

Choose one service pathway and a limited number of agencies. Agree on a few measures, such as time to complete intake, repeated document requests, and successful referrals. Set the duration around the service cycle and the time needed to observe results; 90–180 days is an example planning range, not a requirement. Collect feedback from applicants and staff throughout.

---

### 3.8 Consider the Risks

A shared intake process can create new risks: broader access to sensitive information, errors that spread between agencies, or forms that do not fit a partner's work. Agree on access limits, correction procedures, and responsibilities before sharing records. Test how the service works for people with limited connectivity or without the documents normally requested.

---

### 3.9 Connect Intake to Follow-Up

Use Module 4 to decide how staff will track referrals, decisions, and the next step after intake.

---

<a id="module-4"></a>

## Module 4. Choose and Sustain a Case Management System

A case management system helps staff answer three questions: Who did we serve? What did we provide? What should happen next? It must support daily casework and produce records the organization can rely on. Choose an approach the team can use, maintain, and adapt.

### 4.1 Why Case Management Systems Are Needed

Any organization that delivers services or benefits has to be able to answer three questions: Who did we serve? What did we provide? What should happen next?

These are operational questions, but they are also accountability questions. Governments and NGOs are expected to demonstrate that resources were used appropriately and that decisions were made fairly. Without a structured system, that record is incomplete, scattered, or reconstructed after the fact.

Most cases are not one-time transactions. A migration case alone may involve intake, eligibility review, document collection, interviews, decision, appeal, and post-decision support—each handled by a different person, sometimes in a different agency. Without a shared system, information is scattered across emails, spreadsheets, shared drives, and informal notes.

Informal tools can support these functions at small scale. They break down as volume and complexity increase. For migrant services specifically: cases often touch multiple agencies and span long timeframes. The accountability stakes are higher—a missing record can be the difference between someone receiving status, benefits, or legal protection on time—or not at all.

---

### 4.2 Common Failure Patterns

Even when a case management system is in place, migrant service systems tend to fail in recognizable ways.

**Pattern 1: Fragmentation Across Agencies.** Each agency builds or buys its own system. There is no shared identifier, no shared record, and no agreed way to share data. The same person appears in multiple databases under different IDs.

**Pattern 2: Paper-Based or Hybrid Workflows.** The official system exists, but real work happens in paper files, email threads, and unofficial spreadsheets. Staff use the formal system as a reporting layer rather than a working tool.

**Pattern 3: Dependence on a Few People.** A few caseworkers hold the institutional knowledge of how the system works. When they leave, that knowledge leaves with them.

**Pattern 4: Reports Don't Match Reality.** Leadership pulls reports from the system; frontline staff insist the numbers are wrong. The system captures what was entered, but what was entered does not reflect what happened.

**Pattern 5: Pilot-to-Production Gap.** A new system is piloted with a small team with hands-on vendor support. It works well. The roll-out to the rest of the organization fails because the broader workflows don't match, training is thin, and vendor support isn't available at scale.

**Pattern 6: Compliance-Driven Design.** The system is built around what auditors and donors require, not what caseworkers actually do. Fields proliferate. Frontline staff spend more time entering data than helping people.

---

### 4.3 Compare the Options

These approaches overlap. A product can be open source, commercially supported, and delivered as a hosted service. Compare the operating arrangement as well as the software.

| Approach | When it may fit | What to check |
|---|---|---|
| Structured spreadsheets or simple records | A small caseload and evolving process | Access controls, reliable history, backups, handover, and when to move to another system |
| Existing configurable platform | Established processes and a team able to maintain configuration | Fit to casework, ongoing costs, export options, and reliance on the implementation partner |
| Open-source platform | A suitable product and a sustainable support arrangement | License terms, maintenance, hosting, implementation costs, and available expertise |
| Custom development | Important needs that existing products cannot meet | Long-term product ownership, engineering capacity, maintenance funding, and an exit plan |
| Combination of systems | Different services need different tools | Clear responsibility for the authoritative record and for keeping information consistent |

#### Open-Source Tools to Examine

These established projects offer useful examples from humanitarian protection, public health, and nonprofit services. Each starts from a different kind of work. Use the table to identify candidates for a closer look, then test them against your team's casework.

| Tool | What it is used for | What to check for your service |
|---|---|---|
| [Primero](https://www.primero.org/) | Protection-related case management, including child protection and gender-based violence services; supports assessment, case planning, referrals, and closure. | Whether its protection workflows fit the service, what configuration and support are needed, and how access to sensitive records will work. Confirm access arrangements for the intended configuration. |
| [DHIS2 Tracker](https://dhis2.org/tracker/) | Individual records and follow-up over time, widely used in health programs; supports staged data collection, appointments, and reporting. | Whether its program stages represent your casework, how staff will handle exceptions, and what configuration and implementation support are needed. |
| [CiviCRM with CiviCase](https://docs.civicrm.org/user/en/latest/case-management/what-is-civicase/) | CiviCRM manages contacts for nonprofit and civic organizations. CiviCase adds linked activities, case roles, and follow-up around those contacts. | Whether contact-based cases fit the service, how permissions and referrals will work, and what additional configuration or extensions are needed. |

Open source means the software is available under a license that permits use, study, modification, and redistribution under its terms. Hosting, configuration, training, and maintenance still need resources. See the projects' [Primero license information](https://www.primero.org/technology), [DHIS2 overview](https://dhis2.org/tracker/), and [CiviCRM license information](https://civicrm.org/about). Some specialist configurations may have separate access arrangements.

**Compare them using the same case:** ask each team or supplier to demonstrate intake, assessment, a referral, a correction, and case closure with sample records. Record what works through configuration, what needs new code, and who would maintain it. Use those findings in sections 4.4–4.8 when assessing fit, sustainability, and procurement.

---

### 4.4 Fit the System to Casework

Casework involves changing circumstances, exceptions, and professional judgment. When evaluating a system, examine how it handles the following tensions.

**Tension 1: Consistent Records and Flexible Casework.** Staff need shared fields and processes, but cases do not always follow a fixed sequence. Test how the system handles exceptions. Avoid adding fields and rules that make routine work harder without improving the record.

**Tension 2: Unclear and Changing Processes.** A case management system requires answers to questions that many organizations have never formally resolved: What is a "case"? When does one open? When does it close? Who owns it when it spans multiple teams or agencies? Many organizations lack stable, well-defined workflows. As policies change and staff turn over, the system is continually rebuilt on shifting ground.

**Tension 3: Complexity vs. Usability.** Capturing the complexity of casework requires more fields, more rules, and more decision points. But as systems become more complete, they also become harder to use. A simpler system may be easier to use but capture less detail. Test how much detail staff need to do the work reliably. Decide which details are necessary for the service and test the design with staff.

**Tension 4: Misaligned Incentives.** Case management systems serve different users with competing priorities. Leadership needs structured data for oversight and decision-making; frontline staff need speed and flexibility. Systems that optimize for one tend to undermine the other, leading to partial adoption and inconsistent use.

**Tension 5: Workarounds.** Staff may need ways to handle tasks the system does not support. Staff develop parallel tools and informal processes to fill gaps in usability or functionality. Understanding this in advance changes the design question. Rather than asking "how do we build a system that eliminates workarounds," the more productive question is "which workarounds can we accommodate, and which ones will undermine the system's core purpose?"

**Review the Fit Over Time.** Ask frontline staff where the system slows them down or misrepresents a case. Review those problems with the person responsible for configuration and priorities. Procurement can reduce some risks, but the service will still need ongoing management.

---

### 4.5 Agree on Records and Data Sharing

A data model is the structure of the records a system keeps. Agree on what a case represents: a person, an episode of support, or a legal or administrative matter. One person may have several cases, and a case may involve a household. Keep those relationships clear.

Decide how staff will identify records, handle possible duplicates, and correct mistakes. A local service reference is not proof of legal identity. People without a national identity document need an appropriate route into the service.

Before connecting agencies, agree on the purpose of each exchange, the minimum information required, who can use it, and how long it will be kept. Linking housing, health, employment, and immigration information can create risks beyond those of each record on its own. Consent and other legal bases must be assessed for the local context; needing a service can limit a person's ability to refuse.

Ask the technical team to explain the options and their costs in terms of service needs. Detailed exchange and matching considerations are in [Appendix A1](technical-appendix.md#a1).

---

### 4.6 Sustainability and Long-Term Maintenance Risks

Many digital investments are evaluated based on initial cost and near-term implementation quality. The harder question—whether the system can be sustained and adapted over time—is often not asked until problems emerge.

**Total Cost of Ownership.** The cost of a case management system is not its licensing fee or initial implementation budget. It is the total cost of keeping it running over its operational life: infrastructure and hosting, ongoing configuration and maintenance, staff time to operate and administer, training for new staff, user support, security updates, and eventual migration costs. Include these costs when comparing options. A responsible investment begins with a realistic total cost of ownership estimate covering the expected operating life; five years can be a useful comparison period.

**Key-Person Risk.** In many organizations, the institutional knowledge of how the system works resides in one or two people. When they leave, that knowledge leaves with them. Managing this requires documentation of configuration decisions and their rationale, cross-training of at least two staff on system administration, and explicit succession planning for technical roles. Documentation deferred until "things settle down" is rarely written. Building it into the workflow—as a requirement for each configuration change—makes it more likely to be maintained.

**Vendor Lock-In.** Organizations that adopt commercial platforms become dependent in four ways: data lock-in (data stored in formats difficult to export), API and integration lock-in (other systems built to connect with specific vendor interfaces), skills lock-in (staff skills specific to one vendor's platform), and contractual lock-in (agreement terms that make exit expensive). The goal is to manage these explicitly: require data export capabilities in a standard format, maintain documentation of integrations, ensure internal staff can perform routine administration independently, and negotiate a clear exit path.

**When Policy and the System Fall Out of Step.** Case management systems encode policy at the time they are built. When policy changes—as it inevitably does—the system may not keep pace. Staff continue using the system in ways that reflect old policy, producing data that is either wrong or uninterpretable. Managing policy drift requires treating the system as a living operational tool, not a completed implementation. Changes in program policy should trigger an explicit review of whether the system needs to be updated.

---

### 4.7 Decision Guide: Choosing an Approach

There is no universally correct approach to case management. The following scenarios and cross-cutting questions support a structured decision.

**Scenario 1: Small Organization or Early-Stage Program.** A modest caseload, small team, limited technical resources, and still-evolving workflows. The overhead of implementing a commercial platform may exceed its benefits. A well-structured spreadsheet system can serve this context—provided the organization is honest about its limitations and has a plan for when it will no longer suffice. If software is appropriate, a configurable platform may provide more structure; assess access controls, support, and ongoing costs. The key question: if a key staff member left tomorrow, could someone else pick up the caseload using only the records in this system?

**Scenario 2: Mid-Sized Agency With Defined Programs.** Established workflows, multiple staff, and reporting obligations. A commercial off-the-shelf platform may be appropriate. The decision depends less on features than on fit—whether the platform's data model can reflect actual workflows without excessive customization, and whether the organization has capacity to maintain and adapt it. Suitable open-source platforms are worth evaluating if technical capacity for implementation and ongoing maintenance is available. The key question: does the organization have at least one person with the time, authority, and technical capability to own this system for the next three to five years?

**Scenario 3: Government Agency Requiring Integration.** Integration requirements should drive system selection as much as case management capabilities do. A platform that handles internal workflows well but cannot connect reliably to other systems will not solve the coordination problem. Data governance and legal authority questions must be resolved before system selection, not after. The key question: have the data-sharing agreements and legal authorities for integration been confirmed in writing?

**Scenario 4: Multi-Agency Consortium.** Joint delivery requires agreement about responsibilities as well as technology. A consortium needs agreement not only on what system to use, but on who owns data, who can see what, and how decisions are made when agencies disagree. The key question: is there a named entity with authority to make binding decisions about the system on behalf of all participants?

**Seven Cross-Cutting Questions:**
1. What problem is the system actually solving?
2. What is the minimum information needed for the service?
3. Who will own this system over time?
4. What does the migration path look like?
5. How will the system handle exceptions?
6. What is the plan for when the system is wrong?
7. Is the organization ready for the change management this requires?

---

### 4.8 Procurement and Vendor Risk Considerations

**Request for Proposals.** An RFP asks suppliers to explain how they would meet a defined need. Describe the service problem, users, constraints, and expected outcomes. Ask vendors to demonstrate a realistic task, including exceptions such as an interrupted connection or missing document. Request references from similar work, data export options, implementation and support plans, and a cost estimate covering the same period for every bidder.

**Contract Terms to Review.** Confirm the organization's rights to access and export its data, ownership or sufficient rights to use commissioned work, documentation and knowledge transfer, exit arrangements, security responsibilities, support expectations, and the basis for price changes. Distinguish newly commissioned code from the supplier's existing product. Procurement and legal staff should establish terms that are permitted and enforceable locally.

**Vendor Evaluation.** Assess the proposed implementation team as well as the platform. Ask reference clients what went wrong, how the supplier responded, and how the service is supported now. Confirm who will perform the work and how the organization can continue operating if that partner changes.

**Implementation Partners.** Most commercial platforms are implemented by third-party partners. A strong implementation partner understands both the technical and operational dimensions of deployment. Warning signs: teams that move immediately to configuration before completing user research; firms without government or social service experience; proposals that treat training as a single event at launch; and engagement models that create the same key-person and lock-in risks as the vendor itself.

---

### 4.9 Readiness Checklist

For each row, record **Not ready**, **Partly ready**, or **Ready**, with evidence and an action owner in your working copy. These are discussion prompts, not a scored approval.

Complete for each dimension: Not Ready / Partially Ready / Ready. Discuss unresolved items with the appropriate decision-maker before procurement begins.

| Dimension | Readiness Indicators | Status |
|---|---|---|
| Diagnosis | Primary problem documented and agreed; baseline metrics exist; current workflows mapped including informal workarounds | — |
| Workflow Maturity | Core workflows are stable enough to be translated into a system design; exceptions and edge cases catalogued; frontline staff involved in mapping | — |
| Capacity | At least one person identified to own the system over time; sufficient time and technical capability; training resources planned | — |
| Data and Integration | Minimum necessary dataset defined; legal authority for data collection confirmed; integration requirements identified and assessed | — |
| Procurement | RFP structured around outcomes and constraints; Total operating cost estimated over 5 years; data portability and exit rights reviewed by legal counsel | — |
| Adoption | Change management plan exists; mechanisms for ongoing frontline feedback defined; process for updating system assigned to a named person | — |
| Sustainability | Recurrent operational funding identified; vendor lock-in assessed across all four dimensions; key-person risk addressed through documentation and cross-training | — |

---
---

# PART III: METHODS FOR BUILDING SYSTEMS THAT WORK


---

<a id="module-5"></a>

## Module 5. Run a Pilot and Learn From It

A pilot is a limited trial used to test an approach before making a larger commitment. Agile working means delivering in small increments, learning from use, and revising priorities. This module offers an example pilot schedule that teams can adapt to their service and procurement arrangements.

### 5.1 Use Short Cycles to Test Assumptions

Long projects can deliver software that meets an old specification but no longer fits the service. Short cycles let teams test their understanding earlier, show working changes, and adjust priorities as they learn.

This still requires a clear problem, a responsible owner, funding, and agreement about who can approve changes. Module 7 addresses those responsibilities.

---

### 5.2 Explain the Working Method

Agree on a few practices: deliver small usable changes, involve applicants and frontline staff, revise plans when evidence changes, and review how the team works.

A **backlog** is a prioritized list of work. A **sprint** is a short, fixed work period. A **review** examines the result with users and stakeholders; a **retrospective** identifies improvements to how the team works.

Scrum organizes work in sprints of one month or less. Kanban organizes a continuous flow of work and limits how much is in progress. A team can use short cycles without claiming to follow every element of Scrum. See the [Scrum Guide](https://scrumguides.org/scrum-guide.html) for the defined framework.

---

### 5.3 Adapting Agile to Public-Sector Constraints

**Procurement Rules.** Fixed-price and time-and-materials arrangements can both support agile work, depending on how scope, risk, and change are managed. Work with procurement staff to choose a lawful approach with clear review points and spending controls. The UK [Contracting for Agile guidance](https://assets.publishing.service.gov.uk/media/648c3c98103ca6001303a097/Contracting_for_Agile_Guidance_Note.pdf) discusses several pricing models; it is a reference, not a substitute for local rules.

**Constraint 2: Political Timelines.** Administration priorities shift. Budget cycles impose annual decision points. Practical adaptations: frame incremental delivery as a political asset (a working system serving 200 users today is more defensible than a promised system serving 10,000 users in three years); identify a visible early win within the first 90 days; align sprint reviews with political reporting cycles.

**Constraint 3: Accountability and Audit.** Practical adaptations: maintain documentation as a byproduct of work, not as a separate activity; make sprint reviews open to oversight stakeholders; define what accountability looks like in an agile context before the project begins.

**Work That Depends on Other Agencies.** Identify approvals, information, and changes needed from partners before the pilot starts. Assign someone to follow up on each dependency. Where possible, test the proposed service without waiting for every connection to be completed, using safe test data and a clearly limited trial.

**Operational Risk.** Agree on the safeguards and evidence needed before people use the changed service. Start with a manageable scope, test critical tasks, and decide how to restore service if a change fails. Technical implementation is covered in the appendix.

---

### 5.4 Designing a 90-Day Pilot

The following 13-week schedule is an example of a roughly 90-day pilot. Adapt it to the service cycle, approvals, and time needed to observe results. Agree on the problem and intended outcome, then investigate and test the proposed approach.

**Phase 1: Pre-Pilot (Weeks 1–2).** Define the problem clearly in one paragraph. Select pilot scope (one workflow). Assemble the team with a product owner who has decision-making authority. Establish baseline metrics before changing anything. Agree with the technical team on safe testing and release arrangements.

**Phase 2: Discovery (Weeks 3–4).** Conduct rapid user interviews with 5–10 people. Map the current service journey. Identify a change likely to address the main obstacle. Write the first work list as user stories—short descriptions of a user's need: "As a caseworker, I need to see a migrant's previous intake record so that I don't ask them to resubmit documents."

**Phase 3: Build and Learn (Weeks 5–10).** Three two-week sprints, each with sprint planning, development and testing, sprint review (live demonstration of working software), and retrospective. Test with real users at least once per sprint.

**Phase 4: Evaluation (Weeks 11–13).** Use the questions and decision framework in Module 8. Compare results with the baseline, check whether people can use the service, and assess staffing, funding, and operating risks before deciding what comes next.

> **Draft Example: Immigration Intake Pilot — Evidence Pending Q04**
>
> **AUTHOR Q04 — Confirm whether this is a real pilot or a teaching example. The figures below have not been verified.** [Resolve Q04](open-questions.md#q04).
>
> Problem: Newly arrived migrants applying for emergency housing assistance are required to resubmit proof-of-address documentation already provided at initial intake, adding an average of 11 days to eligibility determination. 34% of applicants abandon the process after the resubmission request.
>
> Pilot scope: A single data-sharing mechanism between the city intake system and the housing assistance program, allowing the housing team to view proof-of-address documents already submitted.
>
> Phase 2 discovery: Interviews with 6 caseworkers revealed that the resubmission requirement existed because staff did not have a reliable way to access the intake record—not because policy required re-verification. The fix was a workflow and access problem, not a policy one.
>
> Phase 3 output: A shared document viewer integrated into the housing intake workflow, built in three two-week sprints.
>
> Phase 4 results: Average processing time reduced from 18 days to 7 days. Resubmission rate reduced from 71% to 12%. Caseworker satisfaction: 4.2/5.

---

### 5.5 Structuring Cross-Functional Teams

**Core Roles:**
- Product Owner: Owns the backlog, sets priorities, and makes decisions about what the team builds. Must have decision-making authority—not an advisory role.
- Delivery Lead / Scrum Master: Organizes planning and review meetings, resolves obstacles, and coordinates with other teams.
- Designers and Researchers: Responsible for user research, service journey mapping, and interface design. Coordinate research and design with development so findings can inform upcoming work.
- Engineers: Responsible for building, testing, and deploying software. Must be integrated into the team, not operating as a separate delivery arm.
- Subject Matter Expert / Operational Voice: A representative from the operational team who knows how the system actually functions. Must be embedded in or closely connected to the team.

**Team Arrangements.** Give members agreed time and clear priorities. Define decisions the team can make, integrate suppliers into the working process, and keep the group small enough to coordinate. Match its size and skills to the work.

**Reporting Lines.** Government teams may face a practical challenge: people who need to be on the team often report to different agencies. A senior sponsor must have the authority to assign people's time to the project and to address conflicts when institutional incentives pull team members in different directions.

---

### 5.6 Defining Measurable Outcomes

**Outputs vs. Outcomes:**

These are examples of measures, not reported project results. The numerical examples remain subject to [AUTHOR Q02](open-questions.md#q02).

| Output (what the team ships) | Outcome (what changes for users) |
|---|---|
| Launched a new intake portal | Average intake processing time reduced from 14 days to 5 days |
| Integrated two agency systems | Caseworkers no longer ask migrants to resubmit documentation already on file |
| Deployed a mobile-friendly form | Form completion rate increased from 48% to 74% among smartphone-only users |

**Three Types of Measures:**
- Headline metric: The main measure of the intended improvement, compared with a baseline and interpreted alongside other factors that may affect results.
- Safeguard metrics: Indicators that would signal the headline improvement came at unacceptable cost. Defined in advance, before results are known.
- Adoption metrics: Indicators of whether the system is being used as intended. If staff avoid the system, investigate why.

A good outcome measure is clear enough to tell whether the intended improvement happened, measurable with available tools, tied to a baseline, and tracked at the right frequency.

---

### 5.7 Iterative Development and Feedback Cycles

Use a short cycle to plan work, test the result, and decide what to do next.

**Plan:** Select work from the backlog; agree on a sprint goal (time-boxed). **Build:** Develop, test, and integrate work during the sprint; "done" means built, tested, reviewed, and deployable. **Show:** Live demonstration of working software to stakeholders—not a status update. **Measure:** Check outcome and adoption metrics. **Reflect:** Retrospective—what went well, what slowed the team down, one or two specific process commitments. **Reprioritize:** Product owner updates the backlog based on what was learned.

**Feedback Mechanisms:** Sprint-level user testing with 3–5 real users per sprint; analytics and operational data tracked continuously; regular feedback from caseworkers (a shared log or weekly 15-minute check-in); structured sprint review feedback.

**Retrospective Format:** (1) What went well? (5 min) (2) What didn't go well? (10 min) (3) What will we do differently? (10 min)—producing one or two specific, actionable commitments.

**Warning Signs:** Sprint reviews that become status presentations. Retrospectives skipped under time pressure. Feedback collected but not demonstrably acted on. Metrics reported without being acted on.

---

### 5.8 Managing Political and Operational Risk

**Political Risks and Management:**

| Risk | How It Manifests | Management Approach |
|---|---|---|
| Loss of senior sponsorship | Champion leaves or deprioritizes project | Identify a backup sponsor; brief senior stakeholders regularly |
| Scope expansion from leadership | Early successes trigger pressure to expand before foundations are solid | Define pilot scope in writing; use evaluation framework to set explicit expansion criteria |
| Stakeholder resistance | Agencies not involved in design become opponents | Map stakeholders before pilot; involve potential resisters early |
| Changing administration priorities | New leadership changes the priorities the project serves | Build case on durable outcomes (cost reduction, service improvement) rather than political framing |

**Operational Risks and Management:**

| Risk | How It Manifests | Management Approach |
|---|---|---|
| Key person dependency | Project depends on one or two people holding critical knowledge | Document decisions and architecture continuously; cross-train |
| Vendor lock-in | Vendor builds systems difficult to hand off or maintain without them | Agree on data access, rights to commissioned work, and documentation in contracts |
| Team burnout | Understaffed team sustains high output briefly, then performance degrades | Right-size scope to team capacity; make retrospective a safe place to surface workload concerns |
| Technical debt accumulation | Pressure to deliver quickly produces shortcuts making the system harder to maintain | Define minimum code quality standard before development begins; agree on time for maintenance and rework based on the problems the team is seeing |

**Risk-Management Practices:** Maintain a risk log reviewed at each sprint planning session. Assign ownership for non-technical risks explicitly. Define escalation criteria in advance. Build in explicit review points (end of Phase 2 and midpoint of Phase 3).

---

### 5.9 Readiness Checklist

For each row, record **Not ready**, **Partly ready**, or **Ready**, with evidence and an action owner in your working copy. These are discussion prompts, not a scored approval.

| Dimension | Readiness Indicators | Status |
|---|---|---|
| Problem and Scope | Specific service failure documented; affected population defined; pilot scope limited to one workflow; baseline metrics established | — |
| Team | Product owner with decision-making authority; core team roles filled; team members dedicated to the project; team small enough to coordinate | — |
| Procurement and Contracting | Contract structure allows scope to evolve; vendor integrated into team; rights to data and commissioned work agreed; knowledge transfer requirements specified | — |
| Outcomes | Headline metric defined and measurable; safeguard metrics defined in advance; adoption metrics identified; tracking cadence established | — |
| Operations | Technical lead confirms safe testing and release arrangements; plan for regular user testing; risk log maintained | — |
| Governance | Senior sponsor engaged; escalation criteria and path defined; key stakeholders identified and engaged; communications plan in place | — |
| Post-Day-90 Planning | Evaluation criteria for continue/expand/pivot/stop defined; funding pathway for next phase identified; institutional capacity to sustain system assessed; plan for retiring legacy systems exists | — |

---
---

<a id="module-6"></a>

## Module 6. Design With the People Who Use the Service

Human-centered design means learning from the people who use a service and testing changes with them. Talk with applicants and frontline staff, map the steps they take, and observe where they struggle. Use what you learn to improve the service before expanding it.

### 6.1 Conducting Rapid User Interviews

Technical teams often rely on assumptions about user behavior. Rapid interviews provide a quick way to validate or challenge those assumptions.

**How to do it:** Prepare a short interview guide to ensure consistency across sessions. Start with a small round of interviews, for example 5–8 people who have recently used or tried to use the service. Include different languages, access needs, and experiences; a small round is not a representative survey. Explain that participation is voluntary and will not affect access to services. Explain how notes will be used and protected. Focus on specific experiences, not opinions: "What did you do next?" rather than "Did you like it?" Keep sessions short (20–30 minutes).

Useful questions: "Where did you go for help?" "How long did you wait before continuing?" "What do you think this question is asking you to do?"

**Practical tips:** Avoid leading questions. Ask follow-ups like "Can you tell me more about that?" Capture exact phrases users use—these often reveal confusing language in your system. Take lightweight notes; you do not need full transcripts.

**What to look for:** Points of confusion or hesitation, workarounds (asking others for help, skipping steps), and mismatches between instructions and actual behavior.

**Building a Simple Interview Guide.** A strong guide typically includes 5–7 core questions organized in this order:
1. Context Setting: "Can you tell me what you were trying to complete?" "Had you done this process before?"
2. Entry Point: "How did you find out about this process?" "What did you do first?"
3. Step-by-Step Walkthrough: "What did you do next?" "Where did you go for help?" "How long did you wait before continuing?"—let them tell the story.
4. Moments of Friction: "Was there any step that was confusing or difficult?" "What do you think this question was asking you to do?"
5. Workarounds and Behavior: "Did you ask anyone for help?" "Did you use any other websites or tools?"
6. Outcome: "Were you able to finish the process?" "If not, where did you stop?"

---

### 6.2 Mapping the Service Journey

Technical teams often design systems based on internal workflows—how data moves, how approvals happen, how systems connect. Users experience something very different: a sequence of steps that may span multiple platforms, offices, and moments of uncertainty. A service journey map makes this visible.

**How to build a journey map.** Start with a single, clearly defined process (e.g., applying for a work permit). Map the journey step by step:
1. Entry Point: How does the user begin? (website, referral, in-person office, WhatsApp group)
2. User Actions: What does the user do at each step?
3. Touchpoints: Where does the interaction happen? (online form, government office, NGO, call center)
4. Requirements: What information or documents are needed at each step?
5. Time and Delays: How long does each step take? Are there waiting periods or dependencies?

Sources: rapid user interviews, administrative data if available, frontline staff. Do not rely solely on internal documentation—it often reflects the intended process, not the real one.

**What to look for:** Channel switching, redundancy, hidden steps, and bottlenecks.

**Common pitfall:** When teams map journeys internally, they often default to the "ideal path." Check for repeat visits, delays, and alternative routes that an idealized process may leave out.

---

### 6.3 Identifying Friction and Drop-Off Points

Friction points are steps where users struggle, hesitate, or make errors. Drop-off points are steps where users abandon the process altogether. You do not need a complete journey map to begin identifying these.

**How to identify friction points:**

1. Use any data you have. Website analytics can reveal where users spend the most time, where they abandon forms, what they search for on the site, and steps with high error or rejection rates.

2. Talk to frontline staff. Caseworkers, call center staff, and support teams can answer: "What's the question or point of confusion you hear about the most?" "Where do people get stuck most often?" "Where do you see people give up?"

3. Spot obvious friction in the system. Review the system directly at steps that ask people to enter information or upload documents: long or complex forms, unclear instructions or legal language, steps requiring switching between devices or locations, and document or photo upload requirements.

> **Deep Dive: Document and Photo Uploads**
>
> Document and photo uploads can prevent people from completing an application. If users are expected to generate and upload documents or photos, the system must actively support them. At a minimum: show examples of acceptable and unacceptable uploads; validate file type and size immediately and flag issues before submission; provide guardrails during capture (e.g., framing overlays); and catch issues as early as possible rather than at the end of a long process.

**Common High-Impact Friction Points:** Unclear or legalistic language; document requirements users cannot easily meet; technical barriers (file uploads, formatting issues, poor mobile performance); account creation and login issues; long or uncertain waiting periods with no status visibility.

**Prioritizing what to fix:** Focus on steps that prevent users from completing the process, affect a large number of users, and can be improved without major system redesign.

---

### 6.4 Testing Before Scaling

A common failure mode is to move directly from problem identification to full implementation. Testing introduces a simple but critical shift: before committing to a build, validate that your understanding of the problem—and your proposed solution—are correct.

Testing answers a basic question: can a real user successfully complete the task you are designing for? Abstract questions like "Does this make sense?" produce unreliable answers. Giving users a real task forces interaction with the system and reveals actual behavior.

**How to do it:**
1. Start with a simple prototype—a paper sketch, a basic digital mockup, or a lightly modified version of an existing form.
2. Define a clear task tied to a known friction point: "Upload your document," "Fill out this section of the application," "Find where to start the process."
3. Start with a small round of task-based tests, such as 3–5 participants in 15–20 minute sessions. Repeat after changes and include people with different access needs.
4. Observe behavior, not just feedback: watch where users hesitate, note where they make errors, avoid guiding them through the task.

**What to look for:** Misinterpretation of instructions, errors during input, points where users stop or hesitate, and time taken to complete key steps.

Testing is not a one-time step before launch. It should be integrated throughout development: test early concepts before building, test small changes before full rollout, re-test after fixes are introduced. This creates a feedback loop: identify a friction point → propose a solution → test it with users → refine based on what you observe.

---
---

For research planning, see the [GOV.UK user research guide](https://www.gov.uk/service-manual/user-research/plan-user-research-for-your-service).

# PART IV: GOVERNANCE, PROCUREMENT, AND SCALING


---

<a id="module-7"></a>

## Module 7. Coordinate Across Agencies

Migrant services often involve several agencies, each with its own responsibilities, budget, and systems. A change to intake or referrals may require decisions that no single project team can make alone.

Governance sets out who can make those decisions, who is responsible for the work, and how disagreements are resolved. Record these arrangements and review them when staffing, funding, or policy changes.

### 7.1 Why Governance Often Fails in Digital Reform

**Failure Mode 1: No One Owns the Cross-Agency View.** Each agency has its own leadership, budget, and accountability structure. When a reform spans multiple agencies, there is often no equivalent structure at the cross-agency level. In the absence of cross-agency ownership, decisions that require trade-offs between agencies go unmade.

**Failure Mode 2: Unclear Decision Authority.** A group may meet regularly without being able to resolve questions about funding, information sharing, or agency responsibilities. Define what it can decide, what requires another approval, and how unresolved issues will be escalated.

**Failure Mode 3: Unclear Accountability.** Assign an accountable owner for the shared outcome and record the responsibilities of each participating agency. Give those owners the authority and resources needed for their assigned work, with a succession arrangement when staff change.

**Failure Mode 4: Legal, Finance, and Policy Finding Out Late.** Late engagement produces late objections. Legal concerns that could have been resolved in design become blockers after significant investment. Involve these teams early enough to resolve issues before implementation.

**Failure Mode 5: Data Governance as Paperwork.** A signed memorandum of understanding (MOU) that staff have not read, that does not specify who is responsible for data quality, and that has no mechanism for resolving disputes is governance on paper only. Real data governance is a set of practiced decisions, not a set of signed documents.

**Failure Mode 6: Initiatives That Outlive Their Sponsors.** Initiatives that depend on a single champion are fragile. Durable reforms are institutionalized—embedded in budget lines, organizational structures, and operational practices that persist regardless of personnel.

---

### 7.2 Building Coalitions

A working coalition brings together the people who can commit the agencies to a shared service goal. It can operate through a steering committee, a lead agency, or another arrangement. What matters is its authority and how it follows through on decisions.

**Who Needs to Participate.** Include the initiative owner, agency leads whose work will change, the technical lead, and the legal and data protection staff needed to make decisions. Involve frontline staff and affected communities in service design. Keep the decision group workable while providing a clear route for consultation.

**What a Coalition Does:** Endorses decisions that individual agencies cannot make alone. Removes institutional blockers. Holds each other accountable through specific, time-bounded commitments. Defends the initiative when it faces political pressure.

**Build Agreement Before the First Meeting.** Discuss the service goal with each agency, identify concerns, and agree on the decisions that need joint action. Record commitments with a person responsible and a due date. Meet often enough to resolve issues before they delay the work.

**Warning Signs:** Coalition members who send deputies. Agendas dominated by status updates rather than decisions. Unresolved cross-agency conflicts the coalition is not addressing. Commitments made in meetings that are not tracked or followed up.

---

### 7.3 Defining Ownership and Accountability

**Three Kinds of Ownership:**
- Outcome ownership: Someone is responsible for the reform achieving its intended outcomes and can be asked "is it working?" Typically sits at the coalition level.
- Product ownership: Someone is responsible for what the system does—its features, workflows, and priorities—throughout its operational life, not just during active development.
- Operational ownership: Someone is responsible for the system's day-to-day functioning—uptime, data quality, staff training, user support, incident response. The question "who do users call when something goes wrong?" must have a specific answer.

**Example Decision Responsibilities — Adapt to Local Authority**

> **AUTHOR Q06 — Confirm who has legal and delegated authority for data sharing, procurement, policy interpretation, and budgets. Replace the example roles below with the applicable approvals.** [Resolve Q06](open-questions.md#q06).

| Decision Type | Decides | Consulted | Informed |
|---|---|---|---|
| Pilot scope and priorities | Product Owner | Coalition | Agency leads |
| Data-sharing approval | Authorized officials under applicable rules | Legal and data protection leads, participating agencies | Technical team |
| Budget allocation | Outcome Owner | Finance, coalition | All stakeholders |
| System architecture decisions | Technical lead | Product owner | Coalition |
| Vendor selection | Authorized procurement decision-maker | Product owner, technical lead, service staff | Participating agencies |
| Policy interpretation | Authorized policy or legal authority | Service and technical leads | Participating agencies |
| Incident response | Operational owner | Technical lead | Coalition, users |

**Support the People Responsible.** An owner needs authority, time, and resources to act, as well as an agreed way to report results and resolve problems. Record the role and the current postholder so accountability survives a change of staff.

---

### 7.4 Aligning Legal, Finance, and Policy Stakeholders

**Legal Stakeholders.** Practical patterns: assign a legal point of contact and agree on response times; use legal office hours (a standing 30-minute weekly slot); document legal interpretations in writing; prioritize data minimization to reduce legal risk.

**Finance Stakeholders.** A funding gap can appear between the pilot and ongoing operations. Practical patterns: map the funding landscape at the start; involve finance in pilot design; build total cost of ownership estimates early.

**Policy Stakeholders.** Software turns policy rules into steps, requirements, and decisions. When policy stakeholders are not involved in system design, policy is made by default by whoever makes technical decisions. Practical patterns: involve policy in journey mapping; build policy review into sprint cycles; be explicit about policy choices embedded in technical decisions.

---

### 7.5 Establishing Data Governance Structures

Agree on how information will be collected, shared, corrected, and deleted. Assign responsibility for applying these rules in daily work.

**Nine Elements Data Governance Must Cover:**

| Element | What It Specifies |
|---|---|
| Purpose limitation | What the data can and cannot be used for |
| Data minimization | What data is collected and shared (minimum necessary) |
| Legal authority | The legal basis for collecting and sharing each category of data |
| Data stewardship | Who is responsible for the quality and accuracy of each data element |
| Access controls | Who can see what data, under what conditions |
| Retention and deletion | How long data is kept and what happens when it is no longer needed |
| Breach and incident response | Who is responsible for detecting and responding to a data breach |
| Audit and oversight | Who has authority to audit data practices and how compliance is demonstrated |
| Dispute resolution | How disagreements between agencies about data are resolved |

**Common Operating Patterns:** Bilateral data-sharing agreements (manageable for few relationships, scales poorly). Hub-and-spoke governance (a central steward manages standards for all agencies). Federated governance (each agency retains autonomy; a cross-agency framework specifies minimum standards).

**Migrant-Specific Risks.** Information collected to provide support could later be requested or used for a different purpose, including enforcement. Assess that risk under the applicable rules and agreements. Limit collection and access, record sensitive access, and explain uses in language people understand. Technical controls support these arrangements; they cannot guarantee that every later use is lawful or appropriate.

---

### 7.6 Governance Operating Models

| Model | Structure | Strengths | Risks |
|---|---|---|---|
| Single-owner | One agency has full authority and accountability. Others participate as implementers or data providers. | Clear decision-making. Fast. Low coordination overhead. | Requires trust in lead agency. Risk of one agency imposing on others. |
| Steering committee with lead agency | Cross-agency committee provides oversight; designated lead agency has operational authority. | Distributes ownership while maintaining operational clarity. | Committee can become a bottleneck. Requires a strong lead agency. |
| Joint office / delivery unit | A new organizational unit staffed from multiple agencies with explicit cross-agency mandate. | Shared responsibility for delivery. Gives agencies a shared team. | Requires political will to create. Difficult to sustain without ongoing champion. |
| Federated model | Each agency retains authority; a cross-agency framework specifies shared standards and interoperability requirements. | Preserves agency autonomy. May support continuity through shared standards. | Can take time to establish. High coordination costs. |

---

### 7.7 Bogotá Case Study — Pending

> **AUTHOR Q05 — Provide the later Word case study and missing Anexo 5. Confirm interview sources, institutional authority, identity matching, and infrastructure before merging.** [Resolve Q05](open-questions.md#q05).

The earlier case study remains in the source package. Its technical description and interpretation of the committee's authority have not been reconciled with the later interview. This section reserves its place without presenting those open points as facts. [Sources and links still needed](resources.md#links-to-add).

### 7.8 Readiness Checklist

For each row, record **Not ready**, **Partly ready**, or **Ready**, with evidence and an action owner in your working copy. These are discussion prompts, not a scored approval.

| Dimension | Readiness Indicators | Status |
|---|---|---|
| Coalition | Accountable role and current postholder named for cross-agency outcomes; each agency committed a decision-maker; coalition has met and produced specific commitments; mechanism for regular decision-making exists | — |
| Ownership and Accountability | Outcome, product, and operational ownership each assigned to a named person; decision rights matrix specifies who decides, who is consulted, who is informed; each owner has authority and resources | — |
| Legal / Finance / Policy | Legal point of contact identified and working to agreed response times; legal authority for data collection and sharing confirmed in writing; funding for pilot and transition to operations mapped; policy stakeholders involved in journey mapping and sprint reviews | — |
| Data Governance | All nine data governance elements addressed; data steward named for each category of data exchanged; purpose limitation and data minimization standards defined; controls against unauthorized secondary use assessed | — |
| Operating Model | Governance model selected and documented; model matches distribution of authority; process exists for resolving cross-agency conflicts that cannot be resolved at working level | — |

---
---

<a id="module-8"></a>

## Module 8. Decide Whether and How to Expand

Before expanding a pilot, decide whether it improved the service and whether the organization can sustain it. Plan the handover, operating budget, support, and responsibilities before additional sites or users depend on it.

### 8.1 Why Pilots Can Stall

**Pattern 1: Pilot Conditions That Cannot Be Sustained.** A trial may have unusual staff time, supplier attention, or leadership support. Evaluate how it would work under the conditions the permanent service can afford.

**Pattern 2: Pilot That Becomes Production by Default.** A pilot runs, it works, no formal decision is made. Six months later the system is serving twice as many users as intended, running on pilot infrastructure, staffed by a team never resourced for operations. The pilot-to-production transition requires an explicit decision, explicit resources, and explicit ownership.

**Pattern 3: No Sustainable Funding Path.** Pilot funding is project-based. Operational funding is recurrent. Without operating funds, a successful pilot may still have to close. Build the case for operational funding early, with ongoing costs, staffing needs, and expected service benefits.

**Pattern 4: Teams That Don't Translate.** The permanent team may need training or additional skills to take on work performed by the pilot team. Knowledge transfer requires time, overlap, and structured learning—not a handover meeting and a set of files.

**Pattern 5: Political Windows That Close.** When the champion who launched the reform leaves, the reform loses its political cover. Institutionalization—embedding the reform in budget lines, organizational structures, and operational practices—can help protect continuity when leadership changes.

**Pattern 6: Scaling That Goes Too Fast.** Pressure to demonstrate impact can push teams to scale faster than systems, staff, and governance can support. Phased scaling, described in section 8.6, is the response.

---

### 8.2 Evaluating Pilot Performance

**Four Evaluation Questions:**
1. Did the system improve the outcome it was designed to address?
2. Can users successfully complete the task the system was built for?
3. What did the team learn about the problem that it did not know at the start?
4. What are the conditions required to continue, expand, or stop?

**Evaluation Methods.** Compare results with the baseline—the measurement taken before the change. Check differences in case mix, demand, staffing, and policy that could also affect results. Use interviews, task observation, operating data, and an assessment of whether outcomes differ by language, location, disability, or other relevant needs. Collect only the information needed for that assessment. A before-and-after comparison alone does not establish causation.

**Practices for Honest Evaluation:** Define evaluation criteria before the pilot ends. Involve people who were skeptical of the pilot. Separate evaluation from advocacy. Report what didn't work as prominently as what did.

---

### 8.3 Making the Continue / Expand / Pivot / Stop Decision

| Path | What It Means | Conditions Required |
|---|---|---|
| Continue | Pilot scope maintained; focus on operational readiness | Meaningful outcome improvements; operational funding secured; ownership clearly assigned; technical infrastructure stable |
| Expand | Extended to additional sites, users, or service pathways | Improvements are robust and reproducible; operational capacity can absorb expansion; governance in place for expanded scope; funding covers full expansion |
| Pivot | Approach changes based on what was learned; problem remains the right problem | Problem definition remains valid; evaluation identified what did not work and why; alternative approach identified |
| Stop | Initiative ends | Problem solved by other means, or approach is not working and no viable alternative exists, or institutional conditions no longer support the initiative |

**Make and Record the Decision:** Define decision criteria in advance. Assign decision authority to a named person. Set a decision deadline that leaves time to fund the next phase or close the pilot safely. Document the reasoning.

---

### 8.4 Securing Sustainable Funding

**Three Phases of Funding:**
- Pilot funding: Covers the limited trial and evaluation. Estimate both its cost and the likely operating costs before committing to the trial.
- Transition funding: Covers the period between pilot completion and full operational deployment. Systematically underfunded because it is neither the exciting pilot nor the stable operation.
- Steady-state funding: Covers the ongoing cost of operating the system at scale. Needs a dependable budget arrangement covering operations and maintenance.

**Practical Sustainability Approaches:** Build the operational funding case during the pilot. Identify the recurrent budget owner early. Embed costs in program budgets (housing assistance, workforce services, health) rather than a separate digital budget. Use interagency cost-sharing.

**Migrant-Specific Funding Vulnerabilities.** Migrant services are politically exposed. Two mitigations: frame investments in service-neutral terms where accurate (a unified intake system can serve multiple populations); build coalitions with constituencies beyond migrant advocates (labor organizations, employers, health systems).

---

### 8.5 Build Lasting Teams and Skills

**Plan for Ongoing Work.** Identify who will manage priorities, understand users, administer the system, support staff, and maintain the technology after the pilot. Establish the time, authority, and funding for these responsibilities.

**Possible Team Arrangements.** A central digital team can support several services. Staff embedded in a service team can work closely with frontline operations. Shared services can provide common support across agencies. External partners can provide specialist help, with a clear handover and oversight arrangement. Choose according to the work and capacity available.

**Capability Investments Worth Making Early:** Hire at least one senior product manager or digital service lead before the pilot ends. Create a documentation practice. Build relationships with the procurement office. Establish a continuous user feedback channel.

**Career Paths and Retention:** Practices that support retention: mission clarity (making the connection between technical work and service outcomes visible); learning and development; leadership pathways (ensuring digital expertise is a recognized path to senior leadership).

---

### 8.6 Phased Scaling

| Phase | Scope | Primary Question |
|---|---|---|
| Pilot | Single workflow, single site, limited user group. 90–180 days. | Does this approach improve outcomes under controlled conditions? |
| Stabilization | Same scope as pilot. Focus on operational readiness. | Can the system operate without pilot-level support? |
| Controlled expansion | One additional site or user group. Operational team leads. | Do improvements replicate under operational conditions? |
| Broader rollout | Multiple sites or user groups. Operational team fully accountable. | Can the operational team sustain quality at scale? |
| Steady state | Full intended scope. Ongoing operations with continuous improvement. | What does the system need to keep improving? |

**Five Scaling Dimensions:** User volume. Geographic coverage. Service pathway coverage. Agency participation. Operational ownership (the transfer of accountability from pilot team to permanent operational team).

**Before Expanding.** Review reliability over a period appropriate to the service, test important tasks under expected demand, and confirm that the operating team can run the service. Complete handover and support arrangements, and update agreements for any new participating agencies. A quiet month alone does not demonstrate readiness.

---

### 8.7 Review the Service After the Pilot

**Signals Warranting Pause or Pivot:**
- Persistent outcome gap: The intended outcome has not improved over the review period agreed for the service.
- Adoption failure: Staff or users are systematically routing around the system.
- Governance breakdown: The cross-agency governance structure has stopped functioning.
- Funding cliff: Operational funding has not been secured and is unlikely to materialize.
- Policy misalignment: A change in policy has made the system's purpose unclear or its legal basis uncertain.

**Structural Defenses Against Drift:** Annual performance reviews with defined continuation criteria tied to budget approval. Sunset clauses in major contracts and data-sharing agreements. Equity audits by parties independent of the operational team. A public commitment to publish evaluation findings.

---

### 8.8 Readiness Checklist

For each row, record **Not ready**, **Partly ready**, or **Ready**, with evidence and an action owner in your working copy. These are discussion prompts, not a scored approval.

| Dimension | Readiness Indicators | Status |
|---|---|---|
| Evaluation | Headline metric measured against baseline; user testing with real users conducted; operational metrics assessed; equity analysis conducted; evaluation criteria defined before results were known | — |
| Decision | Decision criteria defined before pilot ended; named decision-maker identified; decision deadline agreed before funding expires; decision will be documented | — |
| Funding | Operational (recurrent) funding identified and secured; transition-phase funding in place; Total operating cost estimated realistically; interagency cost-sharing arrangements in place | — |
| Institutionalization | At least one senior digital role hired or assigned; documentation complete and accessible; continuous user feedback channel operates; career pathways for digital staff defined | — |
| Scaling Plan | Phased scaling plan documented; operational readiness assessed across all five dimensions; operating team practiced the work with the pilot team; support infrastructure in place | — |
| Governance and Communications | Ownership assigned for expanded scope; data governance agreements in place for any new agencies; public communications plan for expansion in place; stop/pivot criteria defined | — |

---
---

<a id="module-9"></a>

## Module 9. Keep the Service Safe and Reliable

People may rely on a digital service to meet a deadline, receive assistance, or protect their status. Leaders need to know what happens when it fails, how information is protected, and who can act. The technical team should provide evidence for the questions below, using the [engineering appendix](technical-appendix.md).

### 9.1 Protect Access to Information

Agree on which staff need which information, who approves access, and when it ends. Review access when roles change or people leave. Require appropriate protection for staff sign-ins and vendor access, and ask the technical team how it will prevent a stolen login from exposing many records.

For applicants, test sign-in and account recovery with people who may share devices, change phone numbers, or have limited connectivity. Provide a supported route when someone cannot use the standard process. Explain what information the service collects and how people can seek correction.

### 9.2 Check Changes Before Release

Ask the team to demonstrate the tasks that matter: starting an application, saving progress, submitting a document, checking status, and receiving support. Test with appropriate sample data before changing the live service. Ask how the team will detect a problem after release and restore the service safely.

For a purchased service, agree on the supplier's responsibilities, notice of changes, testing arrangements, and support. The organization remains responsible for deciding whether the service meets its needs.

### 9.3 Plan for Interruptions and Data Loss

Name the person responsible for responding when the service fails. Agree on how staff and applicants will be informed, what alternative route they can use, and how urgent cases or deadlines will be handled. Confirm that the team has practiced restoring the service and its data.

Ask how long the service can be unavailable and how much recent work could be lost. These decisions determine recovery requirements and cost. Keep responsibility for communicating with users alongside responsibility for fixing the system.

### 9.4 Review Evidence and Fund Maintenance

Review successful completion of important tasks, incidents, unresolved security issues, support requests, and the most recent recovery exercise. Include maintenance, support, and security work in the operating budget. Agree on how suppliers report problems and how the organization verifies they have been addressed.

> **AUTHOR Q08 — Set the service-specific targets and approval responsibilities: support coverage, acceptable downtime and data loss, review intervals, and urgent security response.** [Resolve Q08](open-questions.md#q08).

### 9.5 Questions Before Launch or Expansion

| Question | Evidence to request | Owner and next action |
|---|---|---|
| Can intended users complete the service, including those who need assistance? | Observed task tests, accessibility findings, and support arrangements | |
| Is access limited to the people and purposes agreed? | Access review and responsibilities for changes and departures | |
| Can the team detect failures and restore service? | Monitoring demonstration, response plan, and recovery exercise results | |
| Can people get help during an outage? | User communications and an alternative service process | |
| Are maintenance and security work funded? | Operating budget, supplier responsibilities, and unresolved issue list | |
| Are data uses and retention approved? | Applicable authority, data-sharing arrangements, and deletion process | |

Use the [technical controls checklist](technical-appendix.md#controls-checklist) with the people who build and operate the service. Keep the leadership decision and the supporting technical evidence together.
