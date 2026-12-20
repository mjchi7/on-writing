I think engineers should write a design document before they code when the work is large, hard to undo, or affects other teams. A design document makes you decide the hard questions while changes are still cheap. It also lets other people find problems in your plan before you spend weeks on code.

For small changes, a design document costs more time than it saves. I'd skip it there.

## Reasons to write one

Writing exposes gaps in your thinking. In your head, a plan can feel complete. When you write "the service reads the user's quota from the cache", you must also write what happens when the cache is empty. Many design problems show up at this step, before anyone else reads the document.

Reviewers catch problems that you cannot see. A teammate from another team may know that their API has a rate limit of 100 requests per second. A security engineer may notice that you plan to log personal data. If they tell you this during design review, you change a paragraph. If they tell you after launch, you change code, data, and maybe a migration.

The document shows alternatives and the reasons for the choice. A good design document lists the options that you rejected and explains why. Six months later, someone will ask "why didn't we use a queue here?" The document answers that question, even after the original author has left the team.

It lets people work in parallel. When the API contracts and data models are written down, the frontend and backend engineers can start at the same time. They do not have to wait for the first version of the code.

It makes the cost of the work visible. When the plan is written, a manager can see that the project needs a database migration and changes in three services. This helps the team give a realistic estimate.

## What a useful design document contains

A design document for a medium-sized feature can be 2 to 5 pages. It usually covers:

- The problem, and the goals and non-goals
- The proposed design, with a diagram if the flow involves several services
- The data model and the API changes
- Alternatives that you considered, and why you rejected them
- Risks, open questions, and the rollout and rollback plan
- How you will know that it works, such as metrics or tests

## When to skip it

- The change is small and easy to revert, such as a bug fix or a new field in an existing form.
- You do not yet know enough to design. In that case, build a short prototype first, for example one or two days of throwaway code. Then write the document with what you learned.
- The team is one or two people who already agree on the plan. A short written note in the ticket may be enough.

## Watch out for

- Do not let the document replace learning from code. Some questions, such as real performance numbers, need a prototype or a benchmark.
- Keep the review short. Set a deadline for comments, such as 3 working days, so the document does not block the work for weeks.
- Update the document when the design changes in a major way, or mark it as outdated. An old document with wrong information misleads new team members.
