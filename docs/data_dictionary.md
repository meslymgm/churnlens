# Data dictionary

The observed ranges below are the minimum and maximum values in the supplied
summary; they are not necessarily the complete set of valid values. Variable
descriptions follow the Iranian Churn Dataset documentation.

| Variable | Description | Data type | Observed range | Notes |
|---|---|---|---:|---|
| Call Failure | Number of call failures | Integer count | 0–36 | |
| Complains | Whether the customer registered a complaint | Binary categorical | 0–1 | 0/1 observed |
| Subscription Length | Length of the customer’s subscription, in months | Integer | 3–47 | |
| Charge Amount | Ordinal charge-level category | Ordinal | 0–10 | Dataset documentation describes 0 as the lowest and 9 as the highest; the observed maximum of 10 should be checked against the source data. |
| Seconds of Use | Total duration of calls, in seconds | Integer count | 0–17,090 | |
| Frequency of Use | Number of calls | Integer count | 0–255 | |
| Frequency of SMS | Number of text messages | Integer count | 0–522 | |
| Distinct Called Numbers | Number of distinct numbers called | Integer count | 0–97 | |
| Age Group | Ordinal age-group category | Ordinal | 1–5 | 1 represents the younger group and 5 the older group; group cutoffs are not specified here. |
| Tariff Plan | Customer tariff-plan category | Categorical | 0–1 | The observed 0/1 encoding differs from the 1/2 encoding described in the dataset documentation; confirm the mapping before interpreting category labels. |
| Status | Customer activity status | Categorical | 0–1 | The observed 0/1 encoding differs from the 1/2 encoding described in the dataset documentation; confirm the mapping before interpreting category labels. |
| Age | Customer age, in years | Integer | 15–55 | |
| Customer Value | Calculated customer value | Numeric | 0–2,165.28 | Unit and calculation details are not specified here. |

The source dataset describes the customer attributes as aggregated over the
first nine months, with churn status measured at the end of month 12 and a
three-month planning gap. The supplied range summary does not include a
`Churn` range, so churn is not included in the table above.
