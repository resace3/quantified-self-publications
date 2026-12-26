"""Build the SQLite snapshot from the published data using Python 3 and SQLite FTS5."""
import csv
import sqlite3
from pathlib import Path

root = Path(__file__).resolve().parent
def records(name):
    with (root / 'data' / name).open(encoding='utf-8-sig', newline='') as f:
        yield from csv.DictReader(f)

target = root / 'publications.sqlite'
db = sqlite3.connect(':memory:')
db.executescript("""
PRAGMA foreign_keys=ON;
CREATE TABLE publications (
 id TEXT PRIMARY KEY, year INTEGER, title TEXT, authors TEXT, venue TEXT,
 type TEXT, focused INTEGER, doi TEXT, openalex TEXT, pmid TEXT, merged_ids TEXT
);
CREATE TABLE countries (
 id TEXT REFERENCES publications, code TEXT, PRIMARY KEY(id, code)
);
CREATE INDEX by_country ON countries(code);
CREATE TABLE topics (
 id TEXT REFERENCES publications, topic TEXT, PRIMARY KEY(id, topic)
);
CREATE VIRTUAL TABLE search USING fts5(id UNINDEXED, title, authors, venue);
CREATE VIEW focused_publications AS SELECT * FROM publications WHERE focused=1;
""")
for row in records('publications.csv'):
    key = row['Work ID']
    db.execute('INSERT INTO publications VALUES(?,?,?,?,?,?,?,?,?,?,?)',
               (key,int(row['Year']),row['Title'],row['Authors'],row['Venue'],row['Type'],
                row['Three phrases']=='Yes',row['DOI'],row['OpenAlex'],row['PMID'],row['Merged IDs']))
    db.executemany('INSERT INTO countries VALUES(?,?)',[(key,c) for c in row['Country codes'].split()])
    db.executemany('INSERT INTO topics VALUES(?,?)',[(key,t) for t in row['Search matches'].split(' | ')])
db.execute('INSERT INTO search SELECT id,title,authors,venue FROM publications')
for mode,table in [('focused','focused_publications'),('broad','publications')]:
    counts = dict(((c,y),n) for c,y,n in db.execute(
        f'SELECT code,year,count(*) FROM {table} JOIN countries USING(id) GROUP BY code,year'))
    for row in records(mode+'_country_year.csv'):
        c,y = row['Code'],int(row['Year'])
        assert counts.get((c,y),0)==int(row['Annual'])
        assert sum(counts.get((c,t),0) for t in range(2004,y+1))==int(row['Cumulative'])
db.commit()
assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
with sqlite3.connect(target) as out:
    db.backup(out)
print('Verified both country series and wrote', target.name)
