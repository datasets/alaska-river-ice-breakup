Every spring since 1917, people in Alaska have bet on the minute the ice will break up on the Tanana River at Nenana. It now goes about six days earlier than it did a century ago: around 30 April on average, against 6 May. This dataset gives the break-up date for about 280 places on Alaska's rivers and a few in Canada, with full records for Nenana since 1917 and for Dawson, just over the border in Canada, since 1896.

Updated annually, in June, July and September, after the ice has gone (see Upkeep).

## What stands out

- **All nine sites with long records have moved the same way.** On the Yukon, Kuskokwim, Tanana and Chena rivers, the ice now breaks up three to seven days earlier than in 1917–1946.
- **Very early springs are new.** At Nenana the ice has gone before 25 April in nine years. One was 1940. The other eight have all come since 1990, and the earliest, 14 April, was in 2019.
- **Late springs still happen, but rarely.** In 1917–1946 the ice at Nenana lasted beyond 10 May in nine years out of 30. In the latest 30 years it has done so once, on 20 May 2013, which ties with 1964 as the latest on record.
- **2026 was an ordinary year.** The ice at Nenana went on 4 May, a few days after the recent average.

## Data

### data/nenana.csv

One row per year for the Tanana River at Nenana, with the average over the past 30 years.

### data/change-by-site.csv

The nine sites with a date for at least 20 years of both 1917–1946 and the latest 30 years: the average then, the average now and the difference in days.

### data/breakup-dates.csv

One row per site and year: `site`, `river`, `place`, `year`, `breakup_date` and `day_of_year`. The day is counted in a 365-day year, so 1 May is always day 121.

### data/sites.csv

One row per site: how many years it has, its average date, and its earliest and latest break-up.

## Caveats

- **"Break-up" isn't the day the river is clear.** At Nenana it is when a tripod standing on the ice moves far enough to stop a clock. The Weather Service [says](https://www.weather.gov/aprfc/breakupRecon) contests like this can end "even though ice sheets still remain in front of the town". Elsewhere, break-up is often recorded a day or more after the ice first moves.
- **Four Nenana dates differ from the contest's own.** The [Nenana Ice Classic](https://www.nenanaakiceclassic.com/brochures) gives 13 May for 1927, 23 April for 1993, 5 May for 1996 and 2 May for 2006. The Weather Service has 12 May, 24 April, 6 May and 7 May, and we keep its dates. The six-day change comes out the same either way.
- **Many observers, one column.** The dates come from local people, newspapers and, lately, satellite pictures. For some places and years they may mean something slightly different.
- **Most sites have gaps.** More than half have fewer than ten years of dates. For a trend, use the nine long records.
- **Fairbanks is the shakiest of the nine.** The Chena River's dates there jumped around in the 1950s to 1990s, sometimes falling in early April. The ice now goes seven days earlier than in 1917–1946, but about six days later than in 1951–1980.
- **The dates don't say why.** Air temperature, snow, ice thickness and water flow all play a part.
- **Rivers only.** We left out the lakes and stretches of sea in the source. We also left out 12 dates that can't be right: eight filed under the wrong year and four in December or January.

## Source and licence

Source: National Weather Service, Alaska-Pacific River Forecast Center, [Break Up Database](https://www.weather.gov/aprfc/breakupDB), retrieved 23 December 2026. The file as downloaded, last changed by the Weather Service on 29 June 2026, is in [`archive/`](https://github.com/datasets/alaska-river-ice-breakup/tree/main/archive). The history of the contest is from the [National Snow and Ice Data Center](https://nsidc.org/data/nsidc-0064).

Licence: US public domain. The Weather Service [says](https://www.weather.gov/disclaimer) the information on its pages is "in the public domain, unless specifically noted otherwise, and may be used without charge for any lawful purpose", as long as nobody claims it as their own, implies the Weather Service's endorsement or passes off a changed version as official. The averages and the choice of sites are DataHub's; the Weather Service does not endorse this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/alaska-river-ice-breakup/blob/main/.github/workflows/update.yml) downloads the database on the 15th of June, July and September. The build stops if the format changes, Nenana has a gap, too many dates look wrong or a long record disappears. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
