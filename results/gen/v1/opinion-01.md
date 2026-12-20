I think engineers should write a design document before they code when the work is large, hard to undo, or affects other teams. A design document lets the team find mistakes while they are still cheap to fix. A change to a document takes minutes. A change to a system that is already built and deployed can take weeks.

## Reasons

**Writing finds gaps in your own thinking.** An idea in your head often feels complete. When you write it down step by step, you find the parts that you have not decided. For example, you may notice that you do not know how the system handles a failed payment or a duplicate request.

**Other people can review the plan before you build it.** Reviewers find problems that the author missed. A teammate may know that another service already does what you planned to build. A security engineer may see a data leak. Feedback on a document costs the reviewer an hour. Feedback on a finished pull request often means that the author must rewrite the code.

**The team agrees on the approach early.** A design document records the decision and the options that the team rejected. People who disagree can say so before the work starts. This reduces arguments during code review and late changes to the plan.

**The document explains the system later.** New team members can read why the system works the way it does. When someone later asks "Why did we use a queue here?", the answer is written down. Without the document, the answer often leaves the company when the author leaves.

**Other teams can plan around the change.** If your work changes an API or a shared database, the teams that depend on it need to know early.

## When a design document is not worth it

A design document takes time to write and review. Some work does not need one:

- Small changes that touch one part of the code and are easy to revert.
- Bug fixes with a clear cause.
- Prototypes whose purpose is to learn whether an idea works. In this case, write the document after the prototype, using what you learned.

## What makes a design document useful

A useful design document is short and specific. It usually covers these points:

- The problem and the goals, including what is out of scope.
- The proposed design, with enough detail that a reviewer can find problems.
- The alternatives that you considered and why you rejected them.
- The risks, the open questions, and the plan for rollout and rollback.

Two to five pages is enough for most projects. A long document that nobody reads gives none of the benefits above.
