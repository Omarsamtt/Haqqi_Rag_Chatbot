# Evaluation results

LLM: `Qwen/Qwen2.5-1.5B-Instruct` · Embeddings: `sentence-transformers/all-MiniLM-L6-v2` · Top-K: 4 · Questions: 14

| Metric | With RAG | Without RAG |
|---|---|---|
| Correctness (key facts) | **100%** | 18% |
| Avg. time per answer (CPU) | 11.4s | 8.5s |
| Retrieval Hit@4 | 100% | n/a |
| Retrieval MRR | 1.00 | n/a |

## Per-question summary

| # | Question | Correct doc retrieved (rank) | RAG score | No-RAG score |
|---|---|---|---|---|
| 1 | How many days of annual leave does a worker get after 10 years of service? | yes (1) | 1.00 | 0.00 |
| 2 | How long is maternity leave under the new Egyptian labour law? | yes (1) | 1.00 | 0.00 |
| 3 | How many times in her career can a woman take maternity leave? | yes (1) | 1.00 | 0.00 |
| 4 | What is the maximum length of a probation period? | yes (1) | 1.00 | 1.00 |
| 5 | What notice period must I give before resigning from a permanent contract? | yes (1) | 1.00 | 0.00 |
| 6 | How much extra am I paid for daytime overtime hours? | yes (1) | 1.00 | 0.00 |
| 7 | How much should I be paid if I work on an official public holiday? | yes (1) | 1.00 | 0.00 |
| 8 | What is the minimum annual periodic raise for private sector workers? | yes (1) | 1.00 | 0.00 |
| 9 | What is the minimum monthly wage in the Egyptian private sector? | yes (1) | 1.00 | 0.00 |
| 10 | My employer made me sign a resignation letter on my first day. Can he use it to fire me? | yes (1) | 1.00 | 0.00 |
| 11 | What is the minimum age for employing a child in Egypt? | yes (1) | 1.00 | 1.00 |
| 12 | What nursing breaks is a breastfeeding mother entitled to at work? | yes (1) | 1.00 | 0.00 |
| 13 | Who is entitled to pilgrimage (Hajj) leave and how long is it? | yes (1) | 1.00 | 0.50 |
| 14 | When did the specialised labour courts start operating? | yes (1) | 1.00 | 0.00 |

## Full answers

### 1. How many days of annual leave does a worker get after 10 years of service?

*Retrieved:* 07_annual_leave.txt (0.729), 07_annual_leave.txt (0.681), 07_annual_leave.txt (0.645), 08_sick_leave.txt (0.586)

**With RAG** (score 1.00):

> After 10 years of service, a worker is entitled to 30 days of paid annual leave plus an additional 7 days due to their job being considered hard, dangerous, or unhealthy. This totals 37 days of annual leave.

**Without RAG** (score 0.00):

> After 10 years of service, a worker typically gets 25 days of paid annual leave in Egypt. This entitlement is regulated by the Labour Law No. 78 of 1994.

### 2. How long is maternity leave under the new Egyptian labour law?

*Retrieved:* 01_overview_new_labour_law.txt (0.844), 10_paternity_and_family_leave.txt (0.715), 01_overview_new_labour_law.txt (0.673), 01_overview_new_labour_law.txt (0.668)

**With RAG** (score 1.00):

> Under the new Egyptian labour law, maternity leave has been increased from 90 days to 4 months (120 days). There is no minimum service requirement, and it can be taken up to three times during the employee's working life.

**Without RAG** (score 0.00):

> Under the new Egyptian Labour Law, a woman can take up to 12 months of unpaid maternity leave after giving birth. This period allows her to recover from childbirth and bond with her newborn child without work obligations.

### 3. How many times in her career can a woman take maternity leave?

*Retrieved:* 09_maternity_and_childcare.txt (0.686), 19_women_workers.txt (0.672), 09_maternity_and_childcare.txt (0.662), 09_maternity_and_childcare.txt (0.649)

**With RAG** (score 1.00):

> A woman is entitled to maternity leave up to three times during her entire working life.

**Without RAG** (score 0.00):

> A woman is entitled to 90 days of paid maternity leave in Egypt. This period can be taken once during the course of her pregnancy or after childbirth. The government provides this benefit as part of its social security system.

### 4. What is the maximum length of a probation period?

*Retrieved:* 04_probation_period.txt (0.769), 04_probation_period.txt (0.737), 16_resignation_and_notice.txt (0.459), 15_termination_by_employer.txt (0.455)

**With RAG** (score 1.00):

> The maximum length of a probation period, according to Labour Law No. 14 of 2025, is three months.

**Without RAG** (score 1.00):

> The maximum length of a probationary period varies by country but typically ranges from 1 month to 2 years. In Egypt, it's usually around 3 months for new hires. This period allows both parties to assess if there's a good fit before making a permanent offer.

### 5. What notice period must I give before resigning from a permanent contract?

*Retrieved:* 16_resignation_and_notice.txt (0.669), 16_resignation_and_notice.txt (0.648), 16_resignation_and_notice.txt (0.585), 16_resignation_and_notice.txt (0.581)

**With RAG** (score 1.00):

> According to Labour Law No. 14 of 2025, the notice period for indefinite contracts is standardised at three months, regardless of the length of service. This means that whether you have been with your company for six months or ten years, you must provide three months' notice before resigning.

**Without RAG** (score 0.00):

> In Egypt, for a permanent contract, you typically need to give 15 days' written notice to your employer before resigning. This is a standard requirement unless there's a specific agreement between the parties or if the resignation is due to redundancy.

### 6. How much extra am I paid for daytime overtime hours?

*Retrieved:* 06_overtime_and_holiday_work.txt (0.68), 06_overtime_and_holiday_work.txt (0.574), 06_overtime_and_holiday_work.txt (0.478), 05_working_hours_and_rest.txt (0.474)

**With RAG** (score 1.00):

> For daytime overtime hours under Labor Law No. 14 of 2025, the worker is paid his normal hourly wage plus an increase of at least 35%.

**Without RAG** (score 0.00):

> For most jobs in Egypt, you're entitled to time-and-a-half pay for any work done during the day after regular working hours. This means if your normal shift is from 8 AM to 4 PM, you'd be paid double your hourly rate for any work done between 4 PM and 8 PM on weekdays. The exact rules can vary slightly depending on the specific industry or contract terms. Always check with your employer or consult a labor lawyer for detailed information.

### 7. How much should I be paid if I work on an official public holiday?

*Retrieved:* 06_overtime_and_holiday_work.txt (0.634), 06_overtime_and_holiday_work.txt (0.552), 06_overtime_and_holiday_work.txt (0.447), 07_annual_leave.txt (0.372)

**With RAG** (score 1.00):

> If you work on an official public holiday, you will receive your regular daily wage plus double the amount, or alternatively, you can choose to take a compensatory day off.

**Without RAG** (score 0.00):

> In Egypt, you should be compensated for working on a public holiday at the same rate as your regular pay. This ensures fair treatment regardless of whether it's a national or religious holiday.

### 8. What is the minimum annual periodic raise for private sector workers?

*Retrieved:* 13_annual_periodic_raise.txt (0.668), 13_annual_periodic_raise.txt (0.628), 14_minimum_wage.txt (0.514), 14_minimum_wage.txt (0.459)

**With RAG** (score 1.00):

> The minimum annual periodic raise for private sector workers is 3% of the insurable wage, which is generally a broader base than the basic wage. This amount is calculated annually starting from the date determined by the National Council for Wages and the company regulations, after the worker has completed one year of service.

**Without RAG** (score 0.00):

> In Egypt, there isn't a specific statutory minimum annual periodic raise for private sector workers. However, many companies offer raises based on performance or seniority, which can vary widely depending on the company's policies and industry standards. It's advisable for employees to discuss their salary expectations with their employer directly.

### 9. What is the minimum monthly wage in the Egyptian private sector?

*Retrieved:* 14_minimum_wage.txt (0.618), 14_minimum_wage.txt (0.562), 01_overview_new_labour_law.txt (0.488), 12_wages_and_payment.txt (0.477)

**With RAG** (score 1.00):

> The current minimum monthly wage in the Egyptian private sector, as determined by the National Council for Wages, has been raised to EGP 7,000 effective from 1 March 2025. This amount applies to both the gross wage and covers all aspects of the national council's review process, including adjustments for inflation and the cost of living.

**Without RAG** (score 0.00):

> The minimum monthly wage for employees in the Egyptian private sector as of 2021 was LE 4,500 per month. This rate varies based on the employee's job classification and experience level.

### 10. My employer made me sign a resignation letter on my first day. Can he use it to fire me?

*Retrieved:* 03_employment_contract.txt (0.566), 16_resignation_and_notice.txt (0.562), 25_practical_guide_and_faq.txt (0.556), 03_employment_contract.txt (0.462)

**With RAG** (score 1.00):

> No, your employer cannot use a pre-signed resignation letter to fire you. According to the Labour Law No. 14 of 2025, such letters are invalid. You have the right to withdraw your resignation within a specified period after accepting it, and this withdrawal would invalidate the resignation.

**Without RAG** (score 0.00):

> No, signing a resignation letter doesn't automatically mean you're fired. It's just your formal way of leaving the job. Your employer can still terminate your employment for other reasons like poor performance or violating company policies. Make sure you understand all terms before signing anything related to your employment contract.

### 11. What is the minimum age for employing a child in Egypt?

*Retrieved:* 20_child_workers.txt (0.614), 01_overview_new_labour_law.txt (0.596), 10_paternity_and_family_leave.txt (0.518), 01_overview_new_labour_law.txt (0.508)

**With RAG** (score 1.00):

> The minimum age for employing a child in Egypt is 15 years old.

**Without RAG** (score 1.00):

> In Egypt, the minimum age for employing children as employees is 15 years old. This means no one under this age can be employed by anyone else without their consent or permission from a court order.

### 12. What nursing breaks is a breastfeeding mother entitled to at work?

*Retrieved:* 09_maternity_and_childcare.txt (0.705), 09_maternity_and_childcare.txt (0.678), 19_women_workers.txt (0.62), 09_maternity_and_childcare.txt (0.582)

**With RAG** (score 1.00):

> A breastfeeding mother is entitled to two nursing breaks per day of not less than half an hour each, totaling one hour per day. These breaks count as working time and do not reduce her wages.

**Without RAG** (score 0.00):

> A breastfeeding mother is typically entitled to express milk breaks during her shift. This allows her to pump breastmilk without being interrupted by other tasks or supervisors. The exact duration can vary depending on local regulations and workplace policies.

### 13. Who is entitled to pilgrimage (Hajj) leave and how long is it?

*Retrieved:* 11_special_leaves_pilgrimage_exams.txt (0.819), 11_special_leaves_pilgrimage_exams.txt (0.695), 07_annual_leave.txt (0.445), 07_annual_leave.txt (0.419)

**With RAG** (score 1.00):

> A worker who has spent five consecutive years in the service of the employer is entitled to paid leave of one month to perform Hajj or to visit Jerusalem. This leave is granted only once during the worker's service.

**Without RAG** (score 0.50):

> Pilgrims who meet the eligibility criteria can take Hajj leave from their employer. The duration of this leave varies depending on the country or region where they plan to perform Hajj. Typically, it lasts for 10 days before departure and another 10 days after return, totaling about a month. Employers usually provide this time off as part of their annual leave policy.

### 14. When did the specialised labour courts start operating?

*Retrieved:* 22_labour_disputes_and_courts.txt (0.634), 01_overview_new_labour_law.txt (0.535), 22_labour_disputes_and_courts.txt (0.524), 02_scope_and_definitions.txt (0.453)

**With RAG** (score 1.00):

> The specialised labour courts started operating on 1 October 2025.

**Without RAG** (score 0.00):

> Specialised labour courts began operating in Egypt in 2014 as part of a broader legal reform aimed at improving labor rights protection. These courts handle cases related to employment contracts, wages, working conditions, and other labor disputes.
