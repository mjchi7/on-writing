Here is a draft that you can adjust:

---

Hi [Name],

Thanks for the PR for [feature]. I read through it, and the approach to [specific part, for example the retry logic] makes sense to me.

I can't merge it yet, because it doesn't include tests. On our team, every change needs tests before it merges. Tests tell the next person who edits this code whether they broke something, and that person is often us, six months later.

To get it merged, please add tests for these cases:

- [the main success case]
- [an error case, for example when the upstream call times out]
- [an edge case, for example an empty input]

You can use [existing test file or test class] as an example of how we set up the mocks.

If you aren't sure how to test a part of it, message me, and we can pair on it for 20 minutes. I'm happy to help. Once the tests are in, I'll review it again quickly.

Thanks,
[Your name]

---

Replace the placeholders in brackets with the real details. The specific test cases matter most, because they tell the engineer exactly what "done" looks like.
