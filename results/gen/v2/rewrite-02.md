Here is a clearer version:

"We investigated why the backfill job slowed down. We found two causes. First, the job splits data into partitions by customer ID, and some customers have much more data than others. As a result, a few partitions held most of the data. Second, the job did not run enough consumers in parallel. Because of these two problems, the job fell further behind during the hours when we ingest the most data."
