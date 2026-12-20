In my view, engineers should write a design document before they code because it lets the team find design mistakes before those mistakes cost weeks of work. A design document is a short written plan. It says what problem the team will solve, how the system will work, and which other options the author rejected and why. A change to a two-page document takes an hour, but the same change after three weeks of coding can take another three weeks.

Here are the main reasons I hold this view.

- Writing makes you find the decisions that you have not made yet. When you explain a design in full sentences, you must decide things that you can skip in your head. For example, you must say what happens when the database is down, or which team owns the data after a migration. Many engineers find a flaw in their own plan while they write the section on failure cases.
- Other people can review the plan before the work starts. A reviewer can read a document in 20 minutes and point out that another team already built a similar service, or that the plan breaks a security rule. If the same comment comes in a code review, the author must throw away finished work.
- The team agrees on scope. A design document states what the project will do and what it will leave out. The "out of scope" list prevents arguments later, when a stakeholder expects a feature that nobody planned.
- The document records why the team made each decision. A year later, a new engineer may ask why the service uses a queue instead of direct calls. The code shows what the system does, but it rarely shows the reasons. The design document gives the reasons, so the new engineer does not undo a choice that had a good reason.
- The work is easier to split and estimate. A clear design lists the components and the interfaces between them. With that list, several engineers can work in parallel, and the team lead can give a more accurate estimate.

Here is a short example. A team plans to add refunds to a payment service, and the author writes a two-page design document. In the "failure cases" section, she asks what happens if the refund call to the card network times out. She sees that a simple retry could refund the customer twice. So she adds an idempotency key to the design. An idempotency key is a unique ID that the service sends with each request. The card network uses it to ignore a second copy of the same request. That one paragraph prevents a bug that could have paid out real money twice in production.

Some caveats are important:

- Match the size of the document to the size of the risk. A one-line bug fix needs no document. A new service, a data migration, or a change to a public API needs one.
- Keep the document short. One to five pages is enough for most projects. Reviewers often skim a 30-page document instead of reading it carefully.
- Update the document when the plan changes. Code often shows that a part of the design is wrong. When that happens, change the document and tell the reviewers.
- A small prototype is sometimes the better first step. If you do not know whether an approach can work at all, spend a day on a throwaway prototype. Then write the document with what you learned.

A simple template that works for most teams has these sections: problem, goals, out of scope, proposed design, alternatives considered, failure cases, rollout plan, and open questions.
