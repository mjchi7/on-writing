**To:** [Manager's name]
**From:** [Your name]
**Date:** [Date]
**Subject:** Request for two weeks to reduce technical debt in the payment service

## Request

I ask that the team spend the next two weeks, [start date] to [end date], on technical debt in the payment service. We would pause new feature work on this service during that time. I expect this work to reduce incidents and to make future payment features faster to build.

## The problem

The payment service has several problems that cost us time and create risk. [Replace the examples below with your real data.]

- Incidents. The service caused [N] production incidents in the last [period]. [N] of them came from [specific cause, for example the retry logic for failed card charges].
- Slow delivery. Changes to the service take longer than changes to our other services. For example, [feature X] took [N] weeks, and the original estimate was [N] weeks. Most of the extra time went to [specific cause, for example manual testing because the service has few automated tests].
- On-call load. Engineers on call spent about [N] hours in the last [period] on alerts from this service.
- Risk. [Name a specific risk, for example: the service uses a version of the payment provider's SDK that loses support on (date). After that date, the provider will not fix security issues in it.]

## The plan

We would focus on the items with the highest cost. [Adjust this list to your real backlog.]

1. Add automated tests for the charge, refund, and retry flows. Today [N]% of this code has test coverage.
2. Fix the retry logic that caused [N] of the recent incidents.
3. Upgrade the payment provider SDK to a supported version.
4. Remove [N] unused feature flags and the dead code behind them.

We will list each item as a ticket with an estimate before we start.

## Expected results

After the two weeks, I expect these results:

- Fewer incidents from the payment service. We will compare the incident count in the [N] weeks after the work with the [N] weeks before it.
- Faster delivery of the next payment features on the roadmap, such as [feature]. I estimate that [feature] will take [N] weeks instead of [N] weeks.
- No dependency that loses vendor support in the next [N] months.

I will send you a short report at the end of the two weeks. It will list what we finished and what remains.

## Cost and risks

The main cost is a two-week delay to [feature or roadmap item]. [State whether this delay affects any customer commitment or deadline.]

To limit the risk, we will do these things:

- Release changes in small steps, behind feature flags where possible.
- Keep one engineer available for urgent production issues and urgent requests.
- Stop the work and return to features if a business-critical need comes up.

If we do not do this work now, the incidents and the slow delivery will continue. They will also grow as we add more features to the service.

## Next step

Could we discuss this in our next one-on-one? If you agree, we can start on [start date].
