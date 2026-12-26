# Quantified Self publications by country, 2004–2025

The focused race covers works that mention **Quantified Self**, **personal informatics** or **personal science** in their title or abstract. The broader race adds **self-tracking** and **lifelogging**. It includes research on recording, organizing and retrieving personal data, including technical work on lifelog search. The focused series is a subset of the broader one. Do not add the two totals.

| Through 2025 | Focused | Broader |
| --- | ---: | ---: |
| Distinct works after screening and merging | 1,412 | 4,231 |
| Works with at least one affiliation country | 998 | 3,187 |
| Share with country information | 70.7% | 75.3% |
| Works missing country information | 414 | 1,044 |
| Countries and territories represented | 58 | 83 |
| International collaborations | 206 | 675 |
| Country credits across all works | 1,314 | 4,221 |
| First year with country information | 2009 | 2005 |

Use the focused figures when referring to the three named research areas. The broader search changes what the comparison measures. For example, Japan ranks fourth and Ireland sixth in the broader results, where lifelogging contributes many papers. In the three-phrase sample, neither appears in the 2025 top 15.

## Counting and ranking

1. Each distinct publication gives one credit to each different country in its author affiliations. Two authors with the same country count once. A work with affiliations in Germany and the United States contributes one to each country's bar and one to the unique works total. Country codes describe the affiliations recorded for that work. They do not measure author nationality, participant geography or wearable adoption.
2. The search uses the publication year supplied by OpenAlex for a matched record and the PubMed year for additional records. When records for the same work are merged, the earliest included year is used. Counts start at zero before the 2004–2025 window. Annual counts are added to the prior year's running total. Missing country codes are never inferred from journal, language or author name.
3. Each top 50 file uses a fixed set of countries ordered by their 2025 totals. The race ranks every country each year, omitting zero totals. At each year-end it shows at most 15. Tied countries share the same competition rank. Alphabetical order breaks display ties, including at the cutoff. In the focused data, 15 countries with one paper tie for rank 44, and seven of them fit in the 50 rows. The full country files include all ties.
4. No focused record qualified in 2004–2008. The only broad match in 2004 lacked a country. The openings summarize those years and begin with the first positive country counts. Each video interpolates between annual observations and rescales the axis as the leading total grows. During transitions, numbers are rounded for readability. The annual tables give the exact observations. The large footer number counts distinct works with country data across all countries.

## Where the records came from

The two databases were queried on 26 December 2026 UTC. Each query page, return count and time is recorded in `search_pages.csv`. No Google Trends scores, modeled publication totals or estimates were used.

- [OpenAlex Works](https://help.openalex.org/api/searching/) supplied 5,225 distinct candidate IDs. The four result sets contained 1,187 and 565 records for the three phrases and 2,364 and 1,490 records for related terms. The sets overlap. The type filters covered articles, reviews, books, book chapters, conference papers and data papers. Records marked as retracted were excluded. Country information came from the [countries on authorships](https://help.openalex.org/data/authorships/).
- [PubMed via Europe PMC](https://europepmc.org/RestfulWebService) supplied 546 MED records. The additional source helped confirm phrases when OpenAlex lacked usable abstract text. Matching used DOI, followed by normalized title, a two-year window and title length or author evidence. Twelve records were initially unmatched. All 546 PubMed IDs are mapped in `pubmed_crosswalk.csv`. Two IDs relate to the same excluded solar-tracking DOI.
- Of the 4,231 retained works, 4,229 had an OpenAlex record in the search and 467 had a PubMed match. Two were additional PubMed works. One added a South Korean country credit and the other had no country. All focused works had an OpenAlex match. A PubMed affiliation is used only where the source record lacks an OpenAlex country, or when matching duplicate records are consolidated. PubMed affiliations were mapped using explicit country names or conventional abbreviations.

### Search terms

OpenAlex used `search.title_and_abstract.exact` with quoted phrases in two groups. The date filter was `publication_year:2004-2025`. Europe PMC used `SRC:MED`, `PUB_YEAR:[2004 TO 2025]` and the same terms under `TITLE_ABS`.

- `"quantified self" OR "personal informatics" OR "personal science"`
- `"self tracking" OR "selftracking" OR "lifelogging" OR "life logging" OR "lifelog" OR "lifelogs"`

### Screening and duplicate records

The screen normalizes case, punctuation, hyphens and spacing, then checks terms again in the available title and abstract. It uses context rules and individual decisions for ambiguous matches. Examples of excluded material include science teaching self-efficacy, self-tracking solar equipment, unrelated uses of “quantified self-reported” and some collection front matter. The scripts include the rules and individual record exceptions. This is a search-defined bibliometric sample. No full-text relevance review was performed.

After the initial source match, 5,237 candidate rows remained. Screening excluded 894, including 330 whose phrases could not be confirmed in the available text. Another 112 rows were merged into other records. The duplicate check uses DOI, matching normalized titles with a shared author surname within three years, and selected title variants reviewed individually. Annual conference editions with different year or version identifiers generally remain separate. Merged records retain the union of their country codes and terms. Articles, chapters and conference contributions can describe the same underlying study. The unit counted here is the publication.

The 1,412 focused publications include 1,081 with a Quantified Self match, 346 with personal informatics and 14 with personal science. Terms overlap. One example of a joint publication is [A Conceptual Framework for Personal Science](https://doi.org/10.3389/fcomp.2020.00021), credited to the Netherlands and United States.

### Interpretation and limitations

Coverage varies by source, country, language, year and publication type. English search phrases can miss relevant work, including articles using synonyms. Some matches mention a term only in passing. A zero means the search yielded no qualifying country credit. Missing affiliations and duplicate resolution can change rankings, especially for countries separated by a few works. For formal reporting, cite the search terms, snapshot date and counting rule alongside the totals, and review borderline records in the audit file.

## Data files

- `focused_top50_cumulative.csv` and `broad_top50_cumulative.csv` give 22 year-end totals for each of the final top 50. The corresponding annual files give new works per year.
- `*_country_year.csv` includes every represented country, annual and cumulative counts, competition ranks and display membership. An empty rank denotes a zero count.
- `*_coverage.csv` gives annual and cumulative distinct work totals and the count with usable affiliation information.
- `publications.csv` contains one row per distinct work, titles, country codes, matching topics, source identifiers, the focused subset flag and merged identifiers. Filter **Three phrases** to **Yes** for the main race.
- `screening.csv` includes candidate decisions and the resulting work IDs. The short tags QS, PI, PS, ST and LL represent Quantified Self, personal informatics, personal science, self-tracking and lifelogging. The screen column records a rule category. The decision column includes exceptions.
- `animation.json` stores the values used in the MP4s and the offline explorer. All CSV files are UTF-8 with a byte order mark. Some titles have a leading apostrophe to prevent spreadsheet formula interpretation.
