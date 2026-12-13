# The Integrated Strategy: Platform, Organization, Governance

**Brian Pelow &middot; Version 2.0 &middot; December 2026**

*Version 1.0 (May 2026) is preserved unchanged at [versions/STRATEGY-v1.0.md](./versions/STRATEGY-v1.0.md). The changes in this version are listed at the end.*

---

Regulated institutions that fail at AI will rarely fail because they picked the wrong model. They will fail because they never built the organization, the infrastructure and the record that let AI run in production and stand up to examination.

I made that argument in May across a technology thesis, an operating model and a governance framework. It holds, and the reasons for it have changed. Regulators have stepped back from AI, agents have moved from writing code to taking actions, and the tooling I built to prove the argument has taught me more about where governance breaks than the writing did.

---

## Regulators Retreated, Agents Advanced, and the Portfolio Talked Back

**The supervisory floor moved down.** In April the Federal Reserve, OCC and FDIC replaced SR 11-7 with SR 26-2 (OCC Bulletin 2026-13). The new guidance narrows the definition of a model and states that generative and agentic AI models are outside its scope, with a request for information on AI still to come. In July the EU adopted the Digital Omnibus, moving high-risk AI obligations to December 2027 for stand-alone systems and August 2028 for systems embedded in regulated products. Colorado replaced its AI Act with a narrower law on automated decision-making technology, effective January 2027. The CFPB withdrew its guidance on adverse action for algorithmic credit decisions, although the requirement in ECOA and Regulation B to state specific reasons still stands.

Many institutions will read this as permission to slow down. I read it as a transfer of responsibility. When the supervisory framework is silent on how agentic systems should be governed, every institution running them is writing its own standard, and it will be asked to defend that standard later, without having had a rulebook to point to. The institutions with complete decision records will shape what the next guidance says. The ones without them will be shaped by it.

**Agents now act.** In May, agents mostly drafted code and humans shipped it. Today agents open pull requests, change configuration and call production APIs. The Model Context Protocol hardened its authorization model in July, OWASP ranks identity and privilege abuse among the top three agentic risks, and NIST has opened a project on identity for software agents. The governance question has grown from "show me exactly what happened" to include "show me who allowed it to happen."

**The portfolio produced evidence I did not expect.** Building and running the tools in this portfolio surfaced failures that no architecture diagram would have shown: a licensing check that passed forty-four repositories containing no license, a nightly regulatory agent that kept citing rescinded guidance for seven months, model integrations that went silent when their providers withdrew the models, and continuous integration that stayed red for months without anyone noticing. Each one is documented and fixed in public. Together they changed how I think about governance, and that change runs through all three documents.

---

## The Three Failures Still Hold, With Sharper Edges

**The infrastructure failure.** Institutions are still deploying AI on infrastructure that was never built for it: compliance controls written as prose that no agent can evaluate, change processes measured in days, pipelines without automated policy enforcement, and audit trails assembled by hand. What I would add now is identity. An agent that can act needs an identity the platform issues, scopes and records. Most platforms have none to give it, so agents borrow a human's credentials or a shared service token, and accountability goes with them.

**The organizational failure.** Engineering organizations built on the assumptions that output scales with headcount and that compliance lives at the boundary cannot run agentic delivery. That remains true. What has sharpened is the shape of the work. The highest-value engineering activity is turning intent into specifications that agents execute inside a governed harness, then judging the result. Organizations that bolt agents onto their existing process get faster at producing the same output. Organizations that redesign the work around intent get different output.

**The governance failure.** Every consequential AI decision will eventually be examined by a regulator, a plaintiff's attorney, a board or an acquirer. The institution must be able to reconstruct it. That demand has not softened with the regulatory retreat, because litigation and acquisition diligence do not wait for guidance. What I underweighted in May is durability. A governance control that works on the day it ships and decays quietly afterward is worse than no control, because it produces confidence without evidence.

---

## The Sequence Holds, and Durability Joins It

The three failures still have to be addressed in order, and the order still matters.

Governance depends on the platform. A replay architecture needs a model registry, a decision record layer, context capture and now an identity layer for agents, all of which are platform capabilities. Without the platform, a governance framework is a document.

The operating model depends on the platform. Small, high-autonomy teams governing large numbers of agents need a service registry, a policy engine, a deployment gate and observability that covers agents as well as services. Without them the operating model is an aspiration.

The platform depends on the operating model. Building it is a leadership decision about funding, talent density and holding the governance line under delivery pressure. A leader who cannot make that case will not get the platform built, however sound the strategy.

```
    Platform infrastructure
        enables the operating model
        enables the governance framework
        enables AI in production at scale

    Without the platform, the operating model is aspirational.
    Without the operating model, the platform does not get built.
    Without governance, the platform creates invisible liability.
    Without durability, all three decay after launch.
```

The last line is new. It is the lesson of the past seven months.

---

## Controls Decay Unless Someone Proves They Work

Every control I built for this portfolio was correct on the day it shipped. Several were wrong within months, and nothing told me.

The regulatory tracker published a confident daily digest for seven months. Its relevance filter matched "AI" inside ordinary words, and its recency window was never applied. Whenever it ran without a language model it filled the gap from a fixed list of sentences, one of which cited SR 11-7, rescinded more than three weeks before the tracker's first issue. It ran without a model every night: no key was configured, and the free model it named had since been withdrawn by its provider. Every component reported success.

The same pattern appeared elsewhere: a license check that never read the file, a team-health metric that was a fixed fraction of another metric, and live tools showing visitors prepared text without saying so. All of them looked like working software.

Four properties decide whether a control is still working eighteen months after launch, and none of them show up on an architecture diagram:

- **It fails loudly.** A fallback is labeled as a fallback, an empty source is named in the output, and a degraded run says it is degraded.
- **It measures the property, not the artifact.** A file existing is not a license. A digest being published is not a regulatory signal.
- **No single dependency is load-bearing.** Model providers withdraw models without notice. Routing across available models, and recording which one answered, is the minimum.
- **It is exercised against reality on a schedule.** A replay drill, a restore drill or a citation check against current guidance finds decay before an examiner does.

These are platform capabilities, and they belong in the governance framework. This version adds them to both.

---

## The Organization That Gets This Right Looks Different by 2028

By 2028 the organization that built all three runs a smaller, denser engineering team whose engineers spend their time on intent, judgment and verification instead of typing code. Agents carry out the work inside a harness that applies the institution's own reference architectures, standards and test gates automatically, whichever vendor supplies the harness itself, and every agent acts under an identity the platform issued and can revoke.

A new AI use case inherits its compliance review, audit trail, identity model and deployment gate from the platform, so it reaches production in weeks. Examination packages are generated by the systems, any consequential decision can be reconstructed on request, including the authority an agent acted under, and the governance team spends its time on policy and testing instead of assembling evidence. When the guidance SR 26-2 deferred arrives, this institution will have been operating above it for two years, and each new use case will cost less than the last.

---

## Three Moves, and the Measures That Prove Them

**Start with the platform, and include identity.** The deployment gate is still the highest-value first target: automate the change package, encode one control, and generate the first audit trail automatically. In the same quarter, give agents their own identities. Retire shared tokens and human credentials used by automation, and record the agent and the authorizing human separately on every consequential action.

**Build the operating model in parallel.** Stop backfilling every open role. Raise the hiring bar. Publish the non-negotiables. Restructure one team around a business domain and have it deliver one outcome from written intent through an agentic harness, end to end.

**Govern the highest-consequence systems first, and make the controls durable.** Stand up the model registry and the decision record layer for the most consequential system. Then schedule the drills that keep them honest: a monthly replay drill, a quarterly restore drill and a recurring check of every cited regulation against current guidance.

**Measure it.** Five measures show whether this is working: the elapsed time and governance cost to bring each new AI use case to production, the time to produce a complete examination package, the replay drill pass rate, change failure rate and rework rate across agent-produced change, and the number of controls with a durability check that ran on schedule. Each should improve quarter over quarter. If the first two are not falling after a year, the platform is not being reused and the plan needs to change.

The full path from first platform investment to the organization described above is 24 to 36 months. The regulatory retreat has not shortened it. It has only removed the external deadline, which means the institutions that move now will be setting the standard rather than catching up to one.

The model will not save you. A platform built before you need it, and kept honest after you ship it, will.

---

## Read the Full Work

| Document | The argument |
|----------|-------------|
| [Platform First](https://github.com/brianpelow/platform-engineering-thesis) | Platform engineering is the prerequisite for AI in regulated industries |
| [Engineering Operating Model](https://github.com/brianpelow/engineering-operating-model) | How to build and lead the organization that executes the strategy |
| [AI Governance Framework](https://github.com/brianpelow/ai-governance-framework) | How to govern AI so every decision can be reconstructed, defended and attributed |

---

## Changes in Version 2.0

- Replaced references to SR 11-7 with SR 26-2 / OCC Bulletin 2026-13 and its exclusion of generative and agentic AI; added the EU Digital Omnibus dates, the Colorado replacement law and the withdrawal of CFPB adverse action guidance.
- Added agent identity to the infrastructure failure and to the first steps.
- Reframed the organizational failure around intent-driven, end-to-end agentic delivery.
- Added control durability as the fourth condition in the sequence, drawn from failures found and fixed in this portfolio.
- Removed the unsourced headline statistics from the opening; the sourced figures remain in the thesis.

---

*Brian Pelow is an engineering leader specializing in platform engineering, agentic systems and regulated industry transformation. All referenced portfolio work is available at github.com/brianpelow.*
