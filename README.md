# Steam Marketplace Analysis

**Daniel Roach · Individual Power BI capstone · Humber Polytechnic · 94%**

I analyzed 27,075 games to examine how the number of releases changed over time and how player reviews varied by genre and price. One comparison stood out during validation. A 37% positive review rate for free titles in the Early Access group came from a single title.

[Power BI report](steam-marketplace-analysis.pbix) · [Validation results](validation.txt) · [Reproduction script](verify.py)

## Marketplace overview

The dataset contains 6,357 releases in 2017 and 8,160 in 2018, an increase of about 28%. The latest release date is May 1, 2019. The drop at the end of the chart reflects a partial year, so I excluded 2019 from full-year comparisons.

![Power BI overview showing annual releases, positive review share, game count and average price](dashboard-overview.png)

## How I measured player reception

I used Power Query to prepare the data and built a dimensional model around a games fact table with genre, price band and ownership range dimensions. I used DAX measures to summarize game counts, average price and the share of positive reviews.

Across the dataset, 27,090,122 of 32,803,682 ratings were positive (82.58%). I calculated the percentage by dividing total positive ratings by total ratings within each selection. Games with more reviews carry more weight in this calculation.

| First listed genre | Titles | Positive review share |
| --- | ---: | ---: |
| Indie | 2,623 | 89.22% |
| Adventure | 5,256 | 86.24% |
| RPG | 407 | 86.19% |
| Early Access | 9 | 52.70% |

![Positive review rates for the 16 primary categories displayed in the report](genre-performance.png)

Steam records can list several genres. The report groups each title under the first entry in the source genre field. A title tagged Action followed by Indie counts under Action. This matters particularly for Early Access, which describes a release status and can appear later in the list.

## Looking closer at Early Access

I used a decomposition tree to explore review rates by primary genre, price band and estimated ownership range. The chart displays proportions as decimals, so 0.37 represents roughly 37%.

![Early Access branch showing review shares for budget, free and standard price bands](driver-analysis.png)

In this branch, the free price band had a positive review rate of about 37%, compared with 74% for the standard band. Checking the source records showed that YouTube VR accounted for all 335 ratings in the free band, including 124 positive ratings. The comparison tells us how that title performed. It provides too little evidence to recommend a pricing strategy for Early Access games generally.

For a publisher considering a launch price, I would first include every title tagged Early Access, then compare similar games by release year and review volume. I would also compare the typical game’s review rate with the pooled percentage to see how strongly popular titles influence the result.

## Explore the report

Open the PBIX in Power BI Desktop. Start on **Title Page** for the release trend. On **Genre Performance**, select a price band and right-click a genre column to drill through to **Genre Details**. Use **Driver Analysis** to explore individual branches of the decomposition tree.

## Data and verification

The source is the historical `steam.csv` used in my coursework, with release dates from June 1997 through May 2019. Ownership values are estimates expressed as ranges. Review share measures reception and cannot establish revenue, profitability or the effect of changing a price.

I added a separate Python check for this portfolio edition. With the original CSV available, run `python verify.py steam.csv` using Python 3. The script uses the standard library and checks game counts, release dates, pooled review rates and the free Early Access subgroup. The report’s price bands are shown in the screenshot. The independent check groups prices only as free or paid.

The source CSV is omitted from this repository. Refreshing the Power BI model may require updating the local source path.
