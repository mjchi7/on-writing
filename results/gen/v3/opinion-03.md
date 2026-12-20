A good tech lead makes sure that the team makes sound technical decisions and delivers working software. The tech lead does part of this work through their own code. They do most of it by helping other engineers make good decisions and by removing the problems that slow the team down.

Here are the qualities that I think matter most, with examples of what they look like in practice.

## Makes clear technical decisions

A good tech lead helps the team reach a decision and then writes it down. When two engineers disagree about a database schema, the tech lead asks each of them for their reasons and checks the trade-offs. Then the tech lead makes the call or helps the group make it. The decision and the reasons go into a design document or a short decision record. The team does not repeat the same debate every month.

A good tech lead also knows which decisions are easy to undo. They decide those quickly. They spend more time on decisions that are hard to reverse, such as a public API, a data model, or a choice of database.

## Explains the "why"

A good tech lead connects the technical work to the business goal. For example, they explain that the team must cut checkout latency because slow checkout pages lose sales. Engineers who know the reason can make better small decisions without asking the tech lead each time.

## Grows other engineers

A good tech lead gives hard and visible work to other engineers, even when the tech lead could do it faster. They review designs and code with specific, useful comments. They pair with junior engineers on difficult bugs. A good test is whether the team can still make good decisions when the tech lead is on vacation for two weeks.

## Stays technical

A good tech lead still writes code, but less than before. Often they take tasks that unblock others, such as a shared library, a prototype, or a tricky migration. They avoid taking the critical-path feature, because meetings and reviews will interrupt them and delay it. Writing some code keeps them in touch with the real state of the codebase and the build tools.

## Manages risk and quality

A good tech lead looks for the problems that can hurt the project: an unclear requirement, a dependency on another team, missing tests, or a slow deploy pipeline. They raise these problems early with the manager or product owner. They also push for the basics, such as monitoring, on-call runbooks, and time to pay down technical debt.

## Communicates outside the team

A good tech lead represents the team in discussions with other teams, product managers, and leadership. They give honest estimates and explain trade-offs in terms that non-engineers understand. For example, they might say "we can ship on the 15th without the export feature, or on the 29th with it."

## Common mistakes

- Doing all the hard work alone. The team then learns little and depends on one person.
- Avoiding decisions to keep everyone happy. Engineers then lose time on open debates.
- Stopping all coding. The tech lead's estimates and reviews then drift away from the real state of the code.
- Treating the role as a promotion to have authority. The role works best when the tech lead serves the team's goals.

The exact balance depends on the company. In some companies, the tech lead also manages people. In others, an engineering manager handles hiring, career growth, and performance reviews, and the tech lead focuses on technical direction.
