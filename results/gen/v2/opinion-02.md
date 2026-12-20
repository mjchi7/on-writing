# Why code review matters

Code review is the practice in which another engineer reads a change before it is merged. It helps teams in several concrete ways.

First, it finds defects before users see them. The author of a change knows what the code should do, so the author often reads the code as intended and misses errors. A reviewer reads the code without that knowledge, so the reviewer is more likely to spot a missing null check, a wrong boundary, or a race condition. A bug that a reviewer finds costs a few minutes to fix. The same bug in production can cost hours of debugging and can harm users.

Second, review spreads knowledge across the team. When a reviewer reads a change, the reviewer learns how that part of the system works. As a result, more than one person can maintain each part of the code. This helps when the author is on vacation or leaves the company.

Third, review keeps the code consistent. Reviewers point out when a change ignores the team's conventions for names, error handling, or tests. Consistent code is easier for everyone to read and change later.

Review also helps new engineers learn. When senior engineers explain their comments, new engineers learn the reasons behind the team's practices.

Code review has costs. It slows down each merge, and a slow reviewer can block the author for days. Teams reduce this cost when they keep changes small and agree to review within one working day. With these habits, review takes a small part of each engineer's time, and the team gets fewer defects and more shared knowledge in return.
