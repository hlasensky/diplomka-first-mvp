---
type: concept
aliases: [database abstraction, query translation, SQL dialect, SQL transpilation, backend independence, odstínění od databáze, překlad dotazů, dialekt SQL]
---

Odstínění platformy od konkrétní databáze: dotaz se zapíše jednou a vrstva překladu ho převede do jazyka (dialektu SQL) databáze, ve které jsou data uložena; co databáze neumí, dopočítá platforma jinde.

## Sources
- [[ibisprojectIbisPortablePython]] — nástroj: Ibis.
- [[sqlglotSqlglotPythonSQL]] — nástroj: sqlglot.
- [[influxdataSQLReferenceDocumentation]] — nástroj: SQL reference documentation.
- [[apachesoftwarefoundationApacheDataFusionDocumentation]] — nástroj: Apache DataFusion documentation.
- [[duckdbfoundationJOINClausesDuckDB]] — nástroj: FROM and JOIN Clauses.
- [[raasveldtDuckDBEmbeddableAnalytical2019]] — nástroj: DuckDB jako relační úložiště.
- [[lambApacheArrowDataFusion2024]] — C1: DataFusion jako vestavitelný dotazovací engine; C2: používá ho InfluxDB 3.0 a další databáze časových řad jako sdílený backend.

## Napětí

## Související
- [[time-series-database]]
- [[text-to-sql]]
