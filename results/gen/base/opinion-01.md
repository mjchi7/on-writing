My view is that design documents are one of the highest-leverage habits an engineering team can have, as long as they're used for the right-sized problems and kept lightweight. Here's why I think they're worth it.

## 1. Writing forces clear thinking

It's easy to feel like you understand a problem when it's only in your head. Writing it down exposes the gaps: the edge case you hadn't considered, the dependency you assumed would work, the requirement that turns out to be ambiguous. Many design docs end up changing the design simply because the author had to explain it in full sentences.

## 2. Mistakes are cheapest to fix before code exists

Changing a paragraph in a document takes minutes. Changing an architecture after it's been built, deployed, and has data flowing through it can take weeks. A design review that catches a wrong data model or a missing failure mode saves far more time than it costs.

## 3. It gets the right people involved early

A design doc gives others a concrete thing to react to. Security can flag a concern before the endpoint exists. The team that owns a downstream service can point out that their API doesn't behave the way you assumed. A senior engineer can mention that someone tried this approach two years ago and it didn't work. Without a doc, that feedback tends to arrive in code review, when it's expensive and demoralizing to act on.

## 4. It makes alternatives and trade-offs explicit

A good design doc includes the options you considered and why you rejected them. This matters for two reasons. First, it pushes you to actually consider alternatives instead of going with the first idea. Second, it saves future engineers from re-litigating the same decision, or from "fixing" something that was deliberately done a certain way.

## 5. It creates a record

Six months later, when someone asks "why does this service work this way?", the design doc answers it. Code shows *what* the system does; it rarely shows *why*. That context is valuable for onboarding, incident response, and future changes.

## 6. It helps with alignment and planning

A doc clarifies scope and non-goals, which helps prevent scope creep. It also makes it easier to break work into tasks, estimate effort, and coordinate between people working on different parts.

## The caveats

Design docs can go wrong, and I think the objections to them are usually about these failure modes:

- **Too much process for small changes.** A bug fix or a small feature doesn't need a document. I'd reserve docs for work that spans multiple weeks, touches several teams or services, changes a data model or public API, or is hard to reverse.
- **Docs that try to specify everything.** A design doc should cover the key decisions and risks, not every function signature. Some things are best figured out while coding.
- **Using docs to avoid prototyping.** Sometimes you genuinely don't know if an approach will work until you try it. In that case, a quick spike first, followed by a doc informed by what you learned, is better than speculating on paper.
- **Review as a bottleneck.** If docs sit for two weeks waiting for approval, people will stop writing them or route around them. Reviews should be time-boxed.
- **Treating the doc as a contract.** Plans change once you start building. It's fine to deviate, as long as significant changes get noted.

## What a useful design doc looks like

A lot of good docs are two to five pages and cover:

- Context and the problem being solved
- Goals and non-goals
- The proposed design
- Alternatives considered and why they weren't chosen
- Risks, open questions, and how you'll roll it out and monitor it

## Bottom line

I'd argue for writing design docs because they move the hardest thinking and the most valuable feedback to the point where changes are cheapest. The key is proportion: use them for decisions that are significant or hard to reverse, keep them short, and treat them as a tool for thinking and collaboration rather than bureaucracy.
