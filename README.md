# Quantified Self publications

Search **4,231 publications from 2004–2025** on Quantified Self, personal informatics, personal science, self-tracking and lifelogging. Find papers by title, author or affiliation country, follow links to the original records, or reproduce annual country rankings.

[Download CSV](https://raw.githubusercontent.com/resace3/quantified-self-publications/main/data/publications.csv) · [Download SQLite](https://raw.githubusercontent.com/resace3/quantified-self-publications/main/publications.sqlite) · [Download offline explorer](https://raw.githubusercontent.com/resace3/quantified-self-publications/main/explorer.html) · [Methods](METHODS.md)

## Choose a research scope

| Search | Distinct works | With country data | Countries and territories |
| --- | ---: | ---: | ---: |
| Quantified Self, personal informatics or personal science | 1,412 | 998 | 58 |
| All five topics, including self-tracking and lifelogging | 4,231 | 3,187 | 83 |

The first row is a subset of the second. In [the CSV](data/publications.csv), filter **Three phrases** to **Yes** for the focused set. Topics overlap, so adding the topic counts would double-count some publications.

## Explore the research

**Without installing software**, save [explorer.html](explorer.html) using GitHub’s **Download raw file** button and open it locally in a browser. Choose a year, click a country, search a title or DOI, and export the filtered results. The explorer works offline except for external article links.

**For a spreadsheet**, open [publications.csv](data/publications.csv). Each row represents one retained work. Author names, topics and merged identifiers use a vertical bar as the separator. Country codes use spaces. The register includes authors for 4,211 works. Blank fields indicate unavailable metadata. Author names follow the selected source record and can be incomplete.

**For analysis**, download [publications.sqlite](publications.sqlite). The database includes a `publications` table, a `focused_publications` view, separate `countries` and `topics` tables, and a full-text index called `search` for titles, authors and venues.

### Example · Which papers contributed to Qatar’s ranking?

This query returns the seven focused publications with at least one Qatar affiliation from 2012 through 2025.

```sql
SELECT year, title, authors, doi
FROM focused_publications
JOIN countries USING (id)
WHERE code = 'QA' AND year BETWEEN 2012 AND 2025
ORDER BY year, title;
```

### Example · Find publications about sleep

```sql
SELECT p.year, p.title, p.doi
FROM search AS s
JOIN publications AS p USING (id)
WHERE search MATCH 'title:sleep'
ORDER BY p.year DESC;
```

To rebuild the SQLite file from the included CSV, run `python build.py` with Python 3 and SQLite FTS5. The script checks annual and cumulative counts against both country series before saving the database.

## Compare countries

| Scope | Annual and cumulative data | Final top 50 by year |
| --- | --- | --- |
| Three phrases | [All countries](data/focused_country_year.csv) | [Cumulative](data/focused_top50_cumulative.csv) · [Annual](data/focused_top50_annual.csv) |
| Five topics | [All countries](data/broad_country_year.csv) | [Cumulative](data/broad_top50_cumulative.csv) · [Annual](data/broad_top50_annual.csv) |

Each work contributes one credit to every country represented in the author affiliations. A German–Dutch collaboration counts once for Germany and once for the Netherlands. The global register counts the work once. Missing affiliations remain in the register and are excluded from the rankings.

### Research output share, 2012–2025

The [normalized country table](data/normalized-2012-2025.csv) starts both counts in 2012. It measures how much of each country's indexed output matched the focused search.

**Share (%) = 100 × cumulative focused works ÷ cumulative OpenAlex works in the same publication types**

For example, Qatar had 7 matches among 83,103 publications, or **0.00842%**. Small counts can lead to large rank changes. The percentage race included countries with at least five matches by 2025. The file retains all 58 countries in the focused sample and flags eligibility. Each row links to the annual OpenAlex query for its denominator.

## Sources and limitations

The snapshot was retrieved on **26 December 2026 UTC** from [OpenAlex](https://openalex.org/) and [PubMed via Europe PMC](https://europepmc.org/RestfulWebService). The register contains publication metadata and source links. No full texts are included.

English title and abstract searches can miss relevant work or capture incidental references. Index coverage and affiliation completeness vary by country and year. Use these figures to describe the indexed literature, with care when comparing small samples.

[Search queries](data/search_pages.csv) · [Screening decisions](data/screening.csv) · [PubMed crosswalk](data/pubmed_crosswalk.csv) · [Counting and deduplication methods](METHODS.md)

## Cite or correct the dataset

Suggested citation — *Quantified Self publications, 2004–2025*. Snapshot retrieved 26 December 2026 UTC. [resace3/quantified-self-publications](https://github.com/resace3/quantified-self-publications). For reproducibility, include the Git commit used and your chosen search scope.

Please [open an issue](https://github.com/resace3/quantified-self-publications/issues/new) with the work ID, source link and proposed correction for missing publications, duplicates or incorrect affiliations. Refer to the original records for source-specific rights and attribution.
