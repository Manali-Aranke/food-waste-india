# Food waste in India: second by total, 181st per person

India wastes more food than any country except China. Per person, it wastes less than almost any country in the world. Both statements come from the same table, and they point to different policy.

**Tools:** Excel, Python. **Portfolio:** [manaliaranke.vercel.app](https://manaliaranke.vercel.app)

## The 2023 original, in Excel

![Food waste per person for nine countries, from my 2023 workbook](original-2023/excel-per-person-nine-countries.png)

How I built it:

1. Took the food waste estimates from UNEP's data platform.
2. Kept the raw rows on one sheet: indicator, country, year and value.
3. Made two smaller tables for nine countries (India, five neighbours and three developed countries), one in tonnes and one in kilograms per person. Each splits the waste into household, retail and out of home.
4. Built a pivot table on each one and charted it as a column chart.
5. Charted India's split between the three sectors as a pie chart.

![Total food waste for the same nine countries](original-2023/excel-total-nine-countries.png)

![India's food waste by sector](original-2023/excel-india-by-sector.png)

The charts are from my 2023 report.

## The 2026 rebuild

![Total against per person, nine countries](outputs/chart.png)

## The question

Where does India stand on food waste, and where should a reduction effort start?

I first worked on this in 2023 as MSc coursework in environmental analytics, in Excel. This repository is my rebuild: one script, the figures checked against the source table, and the finding I missed the first time.

## What the data says

UNEP's Food Waste Index Report 2021 gives estimates for 2019 in three sectors: household, out of home and retail.

| | India | Position |
|---|---|---|
| Total food waste | 127.9 million tonnes | 2nd of 189 countries |
| Share of all tonnes in the table | 14.0% | |
| Per person | 92.5 kg | 181st of 189 countries |
| Median country, per person | 124.3 kg | |

Among the nine countries I compared in the coursework:

| Country | Million tonnes | Rank | Kg per person | Rank |
|---|---|---|---|---|
| China | 179.45 | 1 | 126.20 | 2 |
| India | 127.91 | 2 | 92.47 | 8 |
| United States | 45.45 | 3 | 135.94 | 1 |
| Pakistan | 25.32 | 4 | 113.41 | 5 |
| Bangladesh | 13.71 | 5 | 82.85 | 9 |
| Germany | 8.48 | 6 | 101.99 | 6 |
| United Kingdom | 6.60 | 7 | 98.81 | 7 |
| Nepal | 3.49 | 8 | 120.97 | 4 |
| Bhutan | 0.09 | 9 | 121.22 | 3 |

In India, households account for 53.8% of the total, out of home for 29.5% and retail for 16.7%.

## What it means

- The total is large because the population is large. Per person, India is below 180 of the other 188 countries.
- "India wastes the most food" and "people in India waste little food" are both true. Tonnes matter for landfill, emissions and transport. Kilograms per person matter for any campaign aimed at behaviour.
- Households hold 53.8% of India's tonnes. That is where the volume is, even though each person wastes little.
- India's out of home and retail figures sit in narrow bands shared with many other countries (27 to 28 kg in 67 countries, 15 to 16 kg in 90). They look like regional averages, so these two sectors should be measured in India before anyone acts on them.
- Report both measures side by side. A total alone ranks countries by population.

## How far to trust the figures

These are estimates, and many are modelled. Retail waste is between 15 and 16 kg per person in 90 of the 189 countries, which is a regional average applied to each country, not a local measurement.

A gap as wide as 2nd against 181st survives that. A difference of a few kilograms between two countries does not.

## What I would change from the 2023 version

- I reported tonnes and per person figures in separate tables and did not put them side by side. The contrast is the finding.
- One table was labelled tonnes where the values were million tonnes.
- I quoted a waste reduction law with targets and gave no source. I could not find one, so it is not repeated here.
- The recommendations were not tested against the data. The points above come only from what the table shows.

## Run it

```
python analysis/food_waste.py
```

Python 3, standard library only. It reads the nine-country extract, writes the tables and the chart, and runs 6 tests.

To repeat the 189-country ranks, download the food waste indicators for 2019 from UNEP's World Environment Situation Room, save them with the columns `country, sector, tonnes, kg_per_person`, and run:

```
python analysis/food_waste.py --full path/to/food-waste-2019.csv
```

With the full table the script runs 9 tests.

## What is in the repository

| Path | What it is |
|---|---|
| `data/nine-countries.csv` | 27 rows: nine countries, three sectors, tonnes and kg per person |
| `analysis/food_waste.py` | Totals, ranks, sector shares, chart and tests |
| `outputs/` | The tables, the summary and the chart the script writes |

## Source

United Nations Environment Programme (2021). Food Waste Index Report 2021. Nairobi.

UNEP allows its figures to be reproduced for educational and non-profit purposes when the source is credited. The full country table is not copied into this repository. Only the figures quoted on this page are included.
