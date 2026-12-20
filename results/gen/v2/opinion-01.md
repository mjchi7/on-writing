I think engineers should write a design document before they code when the work is large, risky, or affects other teams. A design document finds mistakes when they are still cheap to fix, and it gets the right people to agree before anyone builds.

## Writing finds gaps in your own thinking

When you write the design down, you must state each step in order. You often find a case that you had not thought about, such as a failure mode, a missing data field, or a migration step. If you find that problem in the document, you change a paragraph. If you find it after two weeks of coding, you may need to rewrite a lot of code.

## Reviewers find what you missed

A design document lets other engineers review the plan before you build it. A colleague may know that another team already has a service that does part of the work. A security engineer may see that the design stores data that it should not store. Code review comes too late for these comments, because by then the design is fixed in the code.

## The team agrees on one plan

When several people or teams work on a project, each person may have a different picture of the result. The document gives everyone the same plan. It also records which options the team rejected and why. Six months later, a new engineer can read why the system works the way it does, so the team does not repeat the same discussion.

## Keep it in proportion

A design document has a cost, so it should match the size of the work. A small bug fix or a change inside one module does not need one. A one-page document is enough for a feature that takes about a week. A new service or a change to a shared data model needs a longer document with a review meeting.

A good design document usually covers these points:

- the problem and the goals
- the non-goals, so that reviewers know what is out of scope
- the proposed design
- the alternatives that you considered
- the risks, and how you will test, roll out, and roll back the change

Some teams also write a quick prototype before or during the design. I think this is good practice when the main risk is technical and a short experiment can answer it. Then the document can report what the prototype showed.
