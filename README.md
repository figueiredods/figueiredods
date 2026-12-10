### Hi there, I'm Daniel 👋
##### 📊 About Me

* 🔭 **Latest release**: [Infra SLA Observability](https://github.com/figueiredods/proj-2-infra-sla-observability) — a Medallion data pipeline that measures infrastructure SLAs with zero divergence between daily, monthly and incident views
* 🌱 **Currently learning**: Distributed processing with PySpark & Delta Lake, T-SQL performance, Advanced DAX Modeling and Data Pipelines
* 💬 **Ask me about**: PySpark/Delta Lake data quality, SQL Star Schema (T-SQL & MySQL), SLA/MTTR/MTBF metrics, Python (`Decimal` exact arithmetic), Tax/VAT Compliance and Power BI
* 📫 **How to reach me**: [![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/daniel-da-silva-figueiredo/) | [![Email](https://img.shields.io/badge/Email-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:figueiredo.ds2018@gmail.com)

---

##### 🛠️ Tech Stack & Tools
<p align="left">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/PySpark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white" alt="PySpark" />
  <img src="https://img.shields.io/badge/Delta_Lake-00ADD4?style=for-the-badge&logo=delta&logoColor=white" alt="Delta Lake" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" />
  <img src="https://img.shields.io/badge/SQL_Server-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white" alt="SQL Server" />
  <img src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white" alt="MySQL" />
  <img src="https://img.shields.io/badge/SQL-003B57?style=for-the-badge&logo=postgresql&logoColor=white" alt="SQL" />
  <img src="https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black" alt="Power BI" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="Pytest" />
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions" />
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git" />
</p>

---

##### 🚀 Featured Projects

📡 **[Infra SLA Observability](https://github.com/figueiredods/proj-2-infra-sla-observability)** *(Main / Hero Project)*
> **Medallion SLA observability pipeline for infrastructure and telecom managed services**
> Hourly telemetry → data quality & quarantine → SLA, MTTR/MTBF and contract penalties → SQL Server → Power BI

[![CI](https://github.com/figueiredods/proj-2-infra-sla-observability/actions/workflows/ci.yml/badge.svg)](https://github.com/figueiredods/proj-2-infra-sla-observability/actions/workflows/ci.yml)
![PySpark](https://img.shields.io/badge/PySpark-E25A1C?logo=apachespark&logoColor=white)
![Delta Lake](https://img.shields.io/badge/Delta%20Lake-00ADD4?logo=delta&logoColor=white)
![SQL Server](https://img.shields.io/badge/T--SQL-CC2927?logo=microsoftsqlserver&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-102%20tests-0A9EDC?logo=pytest&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?logo=powerbi&logoColor=black)

| 🥉 Bronze | 🥈 Silver | 🥇 Gold | 🗄️ SQL Server |
| --- | --- | --- | --- |
| 144,120 synthetic hourly readings + 424 injected errors | Delta Lake, 9 quarantine rules, deterministic deduplication | Outage episodes, daily/monthly SLA, MTTR/MTBF, `Decimal` penalties | Star Schema, atomic `XACT_ABORT ON` promotion, 6 reporting views |

* ⚡ **Core Tech**: PySpark 4 + Delta Lake, SQL Server 2022 (T-SQL), `pymssql`, Docker Compose, `pytest`, GitHub Actions, Power BI Web.
* 🎯 **Business invariants enforced in 3 layers** (Python, T-SQL `CHECK`, export gate): `eligible + maintenance = 1,440 min` per device/day, and daily = monthly = sum of outage episodes (18,960 = 18,960 = 18,960 min).
* 🛡️ **Quarantine, not deletion**: invalid records are isolated with a reason code; `bronze = silver + quarantine + duplicates` is tested.
* 🔒 **Atomic load**: staging → production in a single transaction with rollback, audit trail and Delta ↔ SQL Server parity checks.
* 🧪 **Quality**: 102 automated tests, including real SQL Server integration (rollback, idempotency, parity) in a CI service container.
* 📈 **Business Value**: one trusted SLA number for clients and contracts — no double-counted outages, no maintenance counted as downtime, penalties recalculated in SQL to detect divergence.

🏆 **[VAT Reconciliation & Risk Analytics](https://github.com/figueiredods/vat-reconciliation-risk-analytics)**
> **Automated EU Cross-Border VAT Audit Engine & Executive Dashboard**
* ⚡ **Core Tech**: Python (`Decimal` exact arithmetic), MySQL 8+ Star Schema, Power BI Web (DAX measures), `pytest`, `Makefile`.
* 🎯 **Detection quality**: 100% recall on material VAT errors, 0 false positives over 104,134 clean records, 18 automated tests.
* 📦 **Scale**: 99,441 payment orders reconciled and 112,650 simulated item lines with 8,516 injected tax errors.
* 📈 **Business Value**: Eliminates manual tax reconciliation overhead and flags compliance risks prior to regulatory audits.

📊 **[Large Salary Analysis](https://github.com/figueiredods/large-salary-analysis)**
> **End-to-End Salary Modeling & ETL Pipeline**
* ⚡ **Core Tech**: Python ETL pipeline over 6,695 employment records, linear regression modeling ($R^2 = 0.6546$), Seaborn visualizations and automated Markdown report generation.
* 📈 **Business Value**: Quantifies how experience and education drive compensation (+$7,039.75 per year of experience) and keeps the report reproducible from raw data.

---

##### 🧪 Engineering Practices
- **Tested code**: `pytest` suites covering business invariants, data-quality edge cases, deterministic simulations and real database integration.
- **Reproducible pipelines**: `Makefile` targets and Docker Compose run data generation, transformation, database load, exports and tests in one command.
- **Continuous integration**: GitHub Actions runs the full suite plus SQL Server integration tests on every push.
- **Data quality by design**: quarantine with reason codes, reconciliation checks and atomic promotion instead of silent fixes.
- **Documented decisions**: assumptions, limitations and data-quality checks written down next to the code, not only in slides.

---

##### 📈 GitHub Stats
<p align="left">
<img src="https://github-stats-extended.vercel.app/api?username=figueiredods&show_icons=true&theme=tokyonight&count_private=true" alt="Daniel's GitHub Stats" height="165"/>
<img src="https://github-stats-extended.vercel.app/api/top-langs/?username=figueiredods&layout=compact&theme=tokyonight" alt="Top Languages" height="165"/>
</p>
