Nearly 2 million battery-electric cars were licensed in Great Britain by the middle of 2026: 5.9% of all 33.8 million cars, up from 90,000 at the end of 2019. Diesel cars peaked at 40% of the fleet in 2018 and are now 27%; petrol cars are still more than half (54%). This dataset gives the number of licensed vehicles by body type and fuel type at the end of each quarter, from the Department for Transport.

## What stands out

- **Diesel's rise and fall**: from 7% of cars in 1994 to a peak of 40% in 2018 (12.4 million cars), then down to 27%. New diesel sales in the UK [hit a record in 2016](https://www.just-auto.com/?p=68941), the year after the emissions scandal, then [fell 17% in 2017](https://www.just-auto.com/?p=70603), when vehicle tax also changed.
- **Hybrids still outnumber battery-electric cars two to one**: 4.2 million hybrid cars, plug-in or not, against 2.0 million battery-electric ones in mid-2026.
- **The fleet keeps growing**: 41.5 million licensed vehicles of all kinds in Great Britain, up from 25.2 million at the end of 1994.

## Data

- `data/licensed-vehicles.csv`: one row per quarter, area and body type: the number of licensed vehicles by fuel type (petrol, diesel, hybrid and plug-in hybrid petrol and diesel, battery electric, range-extended electric, fuel cell, gas and other) and in total. Areas are England, Scotland, Wales and Great Britain from 1994, and Northern Ireland and the United Kingdom from 2014. Body types are cars, motorcycles, light and heavy goods vehicles, buses and coaches, other vehicles and the total.

Counts are taken at the end of each year to 2008 (with one extra count for September 2008) and the end of each quarter since. A licensed vehicle is one with a current vehicle tax licence or registered as exempt, per DfT's [notes and definitions](https://www.gov.uk/government/publications/vehicles-statistics-information/vehicle-licensing-statistics-notes-and-definitions); vehicles declared off the road (SORN) are not included. Great Britain can be slightly more than England, Scotland and Wales added up, because some vehicles have no postcode that places them in a nation. The source gives thousands to three decimal places, so the figures here are whole vehicles; a count DfT marks as low but not zero would be blank (there are none at present).

## Source and licence

Department for Transport, [Vehicle licensing statistics data tables](https://www.gov.uk/government/statistical-data-sets/vehicle-licensing-statistics-data-tables), table VEH1103: licensed vehicles at the end of the quarter by body type and fuel type, Great Britain and United Kingdom (sheet VEH1103b, all licensed vehicles). Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

## Upkeep

Updated quarterly. DfT publishes new quarterly figures about three months after each quarter ends; a GitHub Actions job checks weekly, finds the current table through the GOV.UK content API, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. The figures quoted above are for the end of June 2026.
