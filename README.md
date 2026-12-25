# data-field-notes

[![tests](https://github.com/anandi-mahure/data-field-notes/actions/workflows/tests.yml/badge.svg)](https://github.com/anandi-mahure/data-field-notes/actions/workflows/tests.yml)

Short, runnable lessons on the work data people actually do, drawn from insurance data migration and analytics.

Every lesson answers one real problem and follows the same shape:

1. **The problem**, in two or three lines
2. **The concept**, explained simply
3. **The code**: a tiny dataset and a solution you can run
4. **A test** that proves the answer
5. **The common mistake**, and one **interview question**

## Tracks

| Track | Folder |
| --- | --- |
| SQL | `sql/` |
| Python | `python/` |
| Data engineering | `data-engineering/` |
| Data science | `data-science/` |
| AI | `ai/` |
| Daily notes | `til/` |

## Lessons

| # | Track | Lesson |
| --- | --- | --- |
| 01 | SQL | [Row count reconciliation](sql/01-row-count-reconciliation/) |
| 02 | Python | [Reconciling two files with pandas](python/02-pandas-file-reconciliation/) |
| 03 | Data engineering | [Medallion layers: bronze, silver, gold](data-engineering/03-medallion-layers/) |
| 04 | SQL | [Anti-joins and the NOT IN trap](sql/04-anti-joins-and-null/) |
| 05 | Data science | [Target leakage: the model that cheats](data-science/05-target-leakage/) |
| 06 | Data engineering | [Data-quality tests with pytest](data-engineering/06-data-quality-tests/) |

## Run the tests

```bash
pip install -r requirements.txt
pytest -v
```
