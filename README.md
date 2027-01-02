<div align="center">

<!-- animated contribution graph: real data, boxes reveal cell by cell
     (regenerated daily by .github/workflows/update-profile-art.yml) -->

<h3><code>prashant@github ~ $ ./contributions.sh</code></h3>

<img src="./contrib-heatmap.svg" width="860" alt="Prashant's GitHub contribution graph — auto-refreshed daily" />

<br>
<br>

<!-- profile art (left) + streak/numbers card (right). both svgs are
     840x880 so equal widths give equal heights.
     art:      python scripts/make_ascii_svg.py
     stats:    python scripts/render_stats_svg.py (same daily workflow) -->

<h3><code>prashant@github ~ $ whoami</code></h3>

<table>
<tr>
<td valign="top"><img src="./profile-ascii.svg" width="420" alt="Penguin profile art" /></td>
<td valign="top"><img src="./stats.svg" width="420" alt="Prashant's GitHub streak and contribution stats — auto-refreshed daily" /></td>
</tr>
</table>

<br>
<br>

<h3><code>prashant@github ~ $ cat about-me.txt</code></h3>

<p>I'm Prashant Lodhi, a Data &amp; Analytics Engineer based in Gurgaon, India, focused on cloud ETL pipelines, clinical &amp; business statistical modeling, and tested Python/BI analytics.</p>

<ul align="left">
  <li>M.Sc. in Biotechnology; bringing a research-oriented, evidence-first approach to clinical RWE and business analytics.</li>
  <li>Built an event-driven AWS ETL pipeline (S3, Lambda, Glue/PySpark, Redshift Serverless, Athena) and star-schema Power BI semantic models.</li>
  <li>Shipped a multivariable logistic regression study across 289,595 ClinicalTrials.gov records and a CI-tested forecasting app (132 automated pytest checks).</li>
</ul>

<h3><code>prashant@github ~ $ tech-stack --list</code></h3>

<h4>Cloud &amp; Data Engineering</h4>

![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonaws&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![Amazon Redshift](https://img.shields.io/badge/Redshift-8C4FFF?style=for-the-badge&logo=amazonredshift&logoColor=white)
![dbt](https://img.shields.io/badge/dbt-FF694B?style=for-the-badge&logo=dbt&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

<h4>Python, Statistics &amp; ML</h4>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)

<h4>BI &amp; Analytics</h4>

![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Power Query](https://img.shields.io/badge/Power%20Query-217346?style=for-the-badge)
![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

<br>

<h3><code>prashant@github ~ $ ls ./featured-projects</code></h3>

<table align="center">
<tr>
<td width="50%" valign="top">

<h4><a href="https://github.com/PrashantDes/careplus-ticket-insights">CarePlus Ticket Insights (AWS ETL Pipeline)</a></h4>

<p>Event-driven serverless AWS ETL pipeline unifying operational support tickets and system logs into Amazon Redshift Serverless.</p>

<ul align="left">
  <li>Automated S3 events &rarr; Lambda &rarr; AWS Glue (PySpark) &rarr; partitioned Parquet &rarr; Redshift COPY with least-privilege IAM roles.</li>
  <li>Modeled a 4-table star schema queried via Amazon Athena and visualized in 2 Power BI SLA &amp; latency dashboards.</li>
  <li>Tools: AWS (S3, Lambda, Glue/PySpark, Redshift, Athena), SQL, Power BI.</li>
</ul>

</td>
<td width="50%" valign="top">

<h4><a href="https://github.com/PrashantDes/clinical_trial_termination_analysis">Clinical Trial Termination Analysis</a></h4>

<p>Statistical &amp; BI analysis of 289,595 ClinicalTrials.gov records (filtered from 606,820 AACT records across 200+ countries).</p>

<ul align="left">
  <li>Fit multivariable logistic regression showing Phase 1/2 trials carry 85% higher termination odds than Phase 3 (OR 1.85, 95% CI 1.73&ndash;1.98).</li>
  <li>Engineered a 5-table star schema, 10-category regex stop-reason classifier, and 6-page Power BI executive dashboard.</li>
  <li>Tools: Python, SQL, Statsmodels, Power BI, DAX.</li>
</ul>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h4><a href="https://github.com/PrashantDes/Sales-Intelligence-Dashboard">Sales Intelligence &amp; Forecasting Platform</a></h4>

<p>CI-tested forecasting and anomaly-detection Streamlit platform with auditable SQL/Python metric reconciliation.</p>

<ul align="left">
  <li>Cut chronological holdout forecast error (WAPE) from 18.68% to 4.13% using Holt-Winters + Isolation Forest anomaly screening.</li>
  <li>Backed by 132 automated pytest tests, GitHub Actions CI (Python 3.11/3.12), and opt-in multi-provider LLM brief adapters.</li>
  <li>Tools: Python, SQL, Streamlit, Statsmodels, scikit-learn, Pytest, GitHub Actions.</li>
</ul>

</td>
<td width="50%" valign="top">

<h4><a href="https://github.com/PrashantDes/expense-tracking-system">Expense Tracking REST API &amp; App</a></h4>

<p>Full-stack CRUD application for recording expenses and reviewing spending by category, date range, and month.</p>

<ul align="left">
  <li>Built a Streamlit analytics interface backed by a FastAPI REST backend and MySQL relational persistence.</li>
  <li>Includes input schema validation, OpenAPI documentation, and automated pytest coverage.</li>
  <li>Tools: Python, FastAPI, MySQL, Streamlit, Pytest.</li>
</ul>

</td>
</tr>
</table>

<h3><code>prashant@github ~ $ ./links.sh</code></h3>

[![GitHub](https://img.shields.io/badge/GitHub-PrashantDes-0d1117?style=for-the-badge&logo=github&logoColor=white)](https://github.com/PrashantDes)
[![Portfolio](https://img.shields.io/badge/Portfolio-prashant--lodhi--portfolio.vercel.app-0d1117?style=for-the-badge&logo=vercel&logoColor=white)](https://prashant-lodhi-portfolio.vercel.app/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/itsprashantlodhi)
[![Instagram](https://img.shields.io/badge/Instagram-%40pra__zent-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/pra_zent/)

<br>

</div>
