# Why Code Review Matters

Code review is the practice in which one or more engineers read a change before it goes into the main codebase. It costs time, and teams sometimes treat it as a formality. I think it is one of the most useful habits a software team can keep, for four reasons.

First, review finds defects before users see them. The author of a change knows what the code should do. As a result, the author often reads what they meant instead of what they wrote. A reviewer reads the code without that assumption. So the reviewer notices a missing null check, an off-by-one error, or a query that runs once for each row. A bug that a reviewer finds costs a few minutes to fix. The same bug in production can cost hours of debugging and can harm customers.

Second, review spreads knowledge across the team. Each review teaches the reviewer about a part of the system that they did not write. Over time, more than one person understands each part of the codebase. Then the team can handle an outage or an absence without waiting for one expert.

Third, review keeps the code consistent. Reviewers point out names, patterns, and structures that differ from the rest of the code. Consistent code is easier for everyone to read and change later.

Fourth, review helps engineers learn. Junior engineers get specific feedback on real work. Senior engineers also learn when a reviewer questions an assumption.

Code review has limits. It does not replace automated tests. Very large changes also get poor reviews, because reviewers lose focus. Teams get the most from review when they keep each change small and review it within a day.
