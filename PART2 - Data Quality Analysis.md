# Part 2: Data Quality Analysis

## 1. Root Cause Analysis

The difference between the internal 3 billion dollar total and the 2.8 billion from the public API is most likely explained by the way the SQL computes value and how it groups trades by day. The query uses a daily average exchange rate instead of the actual execution price. Since market prices move constantly, especially in active assets like BTC and ETH, the value becomes inaccurate because real trades happen at many different prices, not one average.

Timezone handling is another likely cause. The SQL casts the trade timestamp to a date, and that depends on the database’s local timezone. If the warehouse is using a different timezone than the public API, then the system is grouping trades into the wrong day window. A small shift of only a few hours can change daily aggregates by a noticeable amount.

The query may also include categories of transactions that do not belong in the public API comparison. The SQL sums the raw amount field without filtering by transaction type or source. If internal systems record adjustments or test transactions, it would increase the total even though they never appear in the public feed.

## 2. Investigation Plan

I would start by narrowing the problem down to a single day or a single hour. When I worked on reconciliation problems at JPMorgan, breaking a discrepancy into the smallest possible slice made the issue much easier to understand. I would manually sum the trades for a specific hour using real execution prices and compare that to the dashboard’s value for the same window.

Next, I would examine the distribution of transactions in the week. I would check whether certain hours have more volume internally than what the public data stream reports. If I notice that a given hour has trades that should belong to the previous or next day, that would confirm a timezone issue.

I would then compare the total value calculated using actual prices with the value calculated using the daily average rate. If the difference matches the size of the discrepancy, that immediately identifies the cause. I have done similar comparisons before when validating financial models or automated ETL steps, and matching the pattern of the error usually reveals which transformation is responsible.

Finally, I would check the table for records that represent internal adjustments or activity that would not exist on a public exchange API. If removing those rows aligns the totals, then the dashboard is simply counting more than what the public endpoint measures.

## 3. Prevention Strategy

I think a good fix is to compute the USD value at the moment the transaction is recorded using the actual execution price. Storing that number directly removes the need to join against a daily rate later and avoids any drift created by averaging.

I would also add a simple daily reconciliation check that compares the internal total with a value derived from the public API. During my work at JPMorgan, a similar comparison helped catch issues early before they reached reporting. If the difference exceeds a small threshold, the system should flag it.

I would also add basic validation rules during ingestion so that only clean trading activity enters the warehouse. Transactions with missing fields, unusual timestamps, or values that do not match expected patterns should be reviewed before they affect a dashboard. This is a common pattern in the asset audit and analytics systems I worked on, and it consistently reduces errors downstream.