# WI homepage — evidence-led editorial design

**Status:** proposed, awaiting review  
**Date:** 2026-07-20  
**Canonical site repo:** `/home/ubuntu/repos/workflow-intelligence-site`

## Decision

Rebuild the public WI homepage as a focused, evidence-led editorial site. Preserve the current WI offer and core copy. Replace inherited Open Design mechanics, routes, links, artwork, and metadata with a production-safe WI implementation.

This is a marketing and service surface for Workflow Intelligence. It is **not** Paperclip, an open-source platform, or a product for assembling a team of agents.

## Offer source of truth

The current homepage copy is canonical:

- WI designs, deploys, and monitors secure personalised agents.
- Each agent connects to the client company's existing software, channels, and model preferences.
- WI starts with a mapping session covering roles, tasks, channels, tools, permission boundaries, and model preferences.
- The ongoing offer includes monitoring, maintenance, adaptation, security, audit, and human control.

The existing copy hierarchy remains. The implementation may remove incorrect scaffold labels, fake metrics, broken external actions, and irrelevant navigation, but will not reposition WI as agency-workflow software or Paperclip.

## Design inspiration to preserve

- **ISO Meet:** editorial pacing, spacious and curated conversion, considered discovery.
- **Attio:** polished product surfaces, strong information hierarchy, operational clarity.
- **Shakuro / Dstudio:** commercial rhythm and controlled asymmetry.
- **Revolut:** premium neutral base and disciplined accent use.
- **Japanese architecture and calligraphy:** restraint, line quality, purposeful negative space.
- **London Underground:** wayfinding, legible system logic, colour for navigation.
- **Instagram scroll-world reference:** only a later, contained experiment for hero-to-workflow transitions; not a dependency for comprehension.

## Visual system

### Public mode: Warm Authority

- Warm-neutral/pale-stone canvas with raised white surfaces.
- Ink text, restrained borders, calm shadows, and one decisive action accent.
- Editorial serif for key statements; clean sans-serif for reading/UI; mono only for source/status detail.
- Negative space supports scanning and confidence; it must never create blank, inaccessible page regions.
- Motion is progressive enhancement only. Essential content is visible without JavaScript, scroll position, or animation.

### Non-negotiables

- No robots, mascots, literal AI brains, generic futuristic stock, or invented metrics.
- No fake testimonials or fabricated case studies.
- No Open Design/GitHub/release/licence/contributor content in public WI navigation or page body.
- No direct dependency on unavailable remote image hosts.
- No fake dashboard implying WI sells workflow management software.

## Homepage structure

1. **Header**
   - WI wordmark and task-based navigation.
   - Primary CTA: mapping/working session.
   - Optional quieter secondary action: see how it works.

2. **Hero**
   - Retain the existing personalised-agent offer and explanatory copy.
   - Pair it with an `Agent setup brief` proof object, not a product-dashboard fantasy.
   - The visual demonstrates role, connected software/channels, model preference, permission boundary, and human control.

3. **Trust / service promise band**
   - Three true, short statements: bespoke to the role; connected to existing work surfaces; maintained and governed over time.
   - Remove unsupported numerical claims and template status decoration.

4. **How WI works**
   - Preserve the existing mapping → build → launch → operate story.
   - Use a compact, legible sequence with evidence labels, not oversized decorative staging.

5. **Agent examples**
   - Show examples as service-design artefacts rather than as a Paperclip-like agent roster:
     - `Agent brief`: role, work context, tools/channels, permissions, escalation rule.
     - `Connection map`: the existing surfaces an agent joins.
     - `Ongoing operations`: monitoring, maintenance, adaptation, security, audit.
   - Keep examples company-wide and role-neutral unless approved client-specific proof becomes available.

6. **Governance and human control**
   - Make permissions, approval points, traceability, and human override visible as service capabilities.

7. **Final CTA**
   - Preserve the invitation to map the first agent setup.
   - Route to a real WI contact or booking destination once provided; do not use inherited GitHub links or placeholder anchors.

## Asset plan

### Replace

- The inherited Open Design logo/mark.
- Broken remote hero, proof, CTA, and scaffold imagery.
- Generic editorial artwork used as primary service proof.

### Create or compose

1. **WI wordmark / mark** — simple, light-surface-safe identity asset.
2. **Agent setup brief** — a visual brief showing role, work context, connections, model preference, permission boundary, and escalation/human control.
3. **Connection map** — a light, wayfinding-style diagram of existing company surfaces joined by one agent.
4. **Operations card** — monitoring, maintenance, adaptation, security, and audit shown as a service loop.
5. **Line icon set** — role, connection, permission, monitor, audit, and human override.

These are explanatory artefacts, not claims about a proprietary dashboard product.

## Technical remediation

- Serve all public assets same-origin with readable Caddy permissions.
- Remove dead `static.workflow-intelligence.io` asset references.
- Make reveal effects opt-in after a JavaScript enhancement check; default state is visible.
- Remove inherited Open Design API calls, GitHub/release/content logic, irrelevant multilingual routes, and unrelated public navigation.
- Scope sitemap, navigation, metadata, analytics, and accessibility behaviour to WI.
- Verify desktop, mobile, reduced-motion, JavaScript-off, asset failure, and primary CTA states before deployment.

## Later experiment: scroll-world

After the static page is accepted, prototype one optional hero-to-workflow transition inspired by the Instagram reference. It must:

- preserve fast comprehension of the offer;
- show agent setup and connected work surfaces, not Paperclip-style orchestration;
- work with reduced motion and without scroll-driven JavaScript;
- be removable without affecting content or CTA flow.

## Acceptance criteria

- A visitor understands WI's actual offer, how it starts, and what is maintained after deployment.
- The page feels selective and premium without becoming precious or abstract.
- Visuals explain agent creation and ongoing operation for companies; they do not imply a workflow-management product.
- There are no broken assets, blank reveal regions, fabricated proof, or Open Design residue.
- The only primary action is a real WI mapping/working-session path.
