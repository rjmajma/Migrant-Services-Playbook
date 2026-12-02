# Example: Reading an Employment Dashboard

Plataforma is an example of software for exploring formal employment in Paraná, Brazil. Its maps and dashboards offer a way to examine patterns by place and period. This page brings together a guided illustration, a screenshot of the actual interface, and questions to ask when reviewing its source code.

Use it when discussing how to read a dashboard or assess an existing analytics tool. It complements the playbook's guidance on evidence and software selection. It does not demonstrate an intake or case management workflow.

## Read the Figures Before Using Them

Suppose a colleague reports that employment rose over three months. Before using that statement in a planning discussion, check the activity behind the total, changes within the period, and whether records are missing.

The illustration below uses synthetic data created for the playbook. It is separate from the Plataforma application. Use its three guided views:

1. **Three-month view:** compare Maringá's hires and separations with its net change. A small net change can conceal substantial activity.
2. **February view:** check whether the overall increase holds in a single month.
3. **Missing records:** distinguish an empty result from a verified count of zero.

<iframe class="demo-frame" src="assets/demo.html" title="Guided dashboard example: compare totals, monthly changes, and missing records using synthetic data" loading="lazy"></iframe>

<p class="demo-links"><a href="assets/demo.html">Open the guided example on its own</a></p>

## What You Can Conclude

In this sample, Maringá has 404 hires and 356 separations over three months: a net increase of 48. February alone has 110 hires and 142 separations: a net decrease of 32. A description of the whole period therefore needs to acknowledge variation within it.

The missing-records view has no sample rows for the selected combination. Before interpreting an equivalent gap in real data, check coverage and collection. An empty result does not establish that no activity occurred.

These measures describe job movements, not unique people. They do not establish why employment changed or whether a service caused it. To assess a referral program, you would also need defined participant outcomes and evidence about the referral process. This is the distinction behind the service-performance questions in [Module 1](module-1.html#14-limited-visibility-into-system-performance).

## Assess the Source Code

The [public repository](https://github.com/gutsiak-tech/plataforma) is useful for a different task: examining what it would take to run and maintain an analytics tool. It is not a case management product recommendation.

| Review question | What to examine |
|---|---|
| Does it answer the intended question? | Compare the available measures and filters with the decisions your team needs to make. |
| Can the team obtain the required data? | Read the data prerequisites. The full processed dataset is not included in the repository. |
| Can the team reuse the code? | Confirm the license and intended reuse terms with the maintainer; public visibility alone does not establish permission. |
| What would operating it involve? | Review setup instructions and software dependencies, and identify who would host it, resolve failures, and update it. |
| Are the data definitions clear? | Ask a developer to trace a displayed measure back to its data fields and check how missing values are handled. |

Use these questions alongside [Module 4's comparison of software options](module-4.html#43-compare-the-options). Developers can use the [technical appendix](technical-appendix.md#a2) to connect code inspection with implementation review.

## What Plataforma Looks Like

This is a screenshot of the actual frontend from the public repository, run locally. The displayed values are synthetic demonstration data, including additional sample responses supplied for this preview. Data-source labels were changed to identify the values as simulated.

<figure>
<a href="assets/plataforma-demo.png"><img src="assets/plataforma-demo.png" width="1440" height="1470" loading="lazy" alt="Actual Plataforma dashboard in Portuguese, shown with synthetic data: month and state filters, employment and salary measures, and bar charts by country and municipality. A banner labels the view as a local demonstration, not published results."></a>
<figcaption>Plataforma’s interface, captured locally on 2 December 2026. All displayed figures are illustrative. Select the image to view it at full size.</figcaption>
</figure>

[View the Plataforma repository](https://github.com/gutsiak-tech/plataforma) · [View the frontend at the captured revision](https://github.com/gutsiak-tech/plataforma/tree/5e518969643450355377807dfaf9d367dab5acf3/services/web-frontend)

The screenshot shows the application’s interface; it does not demonstrate production readiness or measured impact. The playbook demonstration runs entirely in the browser and does not connect to Plataforma or collect information about visitors.

> **AUTHOR Q07 — Confirm the project credit, how to describe our team's contribution, and the preferred public demonstration link.** The local screenshot and playbook illustration are available now. A publicly hosted version of the full platform has not been confirmed. [Resolve Q07](open-questions.md#q07).
