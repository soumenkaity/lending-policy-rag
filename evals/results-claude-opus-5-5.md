# Evaluation results

Chat model `claude-opus-5-5`, embeddings `nomic-embed-text`, top-k = 4. 34 answerable + 6 out-of-scope questions.

## Retrieval

| Mode | Section hit@4 | Section MRR | Document hit@4 | Missed |
|---|---|---|---|---|
| bm25 | 94% | 0.82 | 97% | q13, q34 |
| vector | 97% | 0.89 | 97% | q22 |
| hybrid | 94% | 0.89 | 100% | q13, q34 |
| hybrid+rewrite | 100% | 0.96 | 100% | - |

## Answers (retrieval mode `hybrid+rewrite`)

| Metric | Value |
|---|---|
| Answer accuracy (required facts present) | 100% (34/34) |
| Answers with a citation | 100% |
| Citation points to the right policy section | 100% |
| False refusals on answerable questions | 0/34 |
| Refusal accuracy on out-of-scope questions | 100% (6/6) |
| Median latency | 8.1 s |

## Per-question results

| ID | Question | Pass | Answer |
|---|---|---|---|
| q01 | How old do I need to be to apply for a loan? | ✅ | You must be at least 21 years old when you apply [1]. Your age when the loan ends must also be no more than 60 years if you are salaried, or 65 years if you are self-employed [1]. |
| q02 | I am salaried. What is the minimum monthly salary needed? | ✅ | As a salaried applicant, you need a minimum net monthly income of Rs 25,000 [1]. |
| q03 | What minimum income does a self-employed person need to show? | ✅ | A self-employed applicant must show a minimum average monthly income of Rs 40,000, calculated from the last two years of income tax returns [1]. |
| q04 | What is the lowest credit score you accept? | ✅ | The minimum credit score is 700 on your own [1]. A score from 650 to 699 can be approved only with a co-applicant who has a score of 720 or higher, so 650 is the lowest score accepted [1]. Any score below 650 is declined automatically [1]. |
| q05 | My CIBIL score is 670. Can I still get a loan? | ✅ | Yes, but only with a co-applicant. A score of 670 is below the 700 minimum, so you may be approved only if your co-applicant has a credit bureau score of 720 or higher [1]. |
| q06 | I have never taken a loan or credit card before. How much can I borrow? | ✅ | Since you have never had a loan or credit card, you count as an applicant with no credit history ("new to credit"), so you can borrow up to Rs 1,00,000 [1]. |
| q07 | How long must I have worked at my current company? | ✅ | If you are a salaried applicant, you must have worked at least 6 months with your current employer, along with at least 1 year of total work experience [1]. |
| q08 | I earn 1.5 lakh a month. What share of my income can go to EMIs? | ✅ | Since you earn more than Rs 1,00,000 per month, your total fixed obligations, including the proposed EMI, can be up to 60% of your net monthly income [1]. On Rs 1,50,000 net per month, that is up to Rs 90,000 [1]. |
| q09 | What is the biggest personal loan I can get? | ✅ | The largest personal loan available is Rs 15,00,000. The minimum is Rs 50,000 [1]. |
| q10 | What is the longest repayment period for a business term loan? | ✅ | The longest repayment period for a Business Term Loan is 48 months. Tenure can range from 12 to 48 months [1]. |
| q11 | What percentage of an invoice can supplier financing cover? | ✅ | Supplier invoice financing can cover up to 80% of the invoice value [1]. |
| q12 | How much markup is charged on a markup loan? | ✅ | A markup loan (Supplier Invoice Financing) carries a markup of 1.5% to 3% per month on the financed amount, fixed at the time of approval [1]. Your exact rate within that range depends on your assigned risk grade (A to E) [3]. |
| q13 | Is there a limit on loan amount for the riskiest borrowers? | ✅ | Yes. The riskiest borrowers are Grade E, and they can borrow at most 50% of the product's maximum loan amount [1]. For a Personal Loan, whose maximum is Rs 15,00,000, that works out to Rs 7,50,000 [1][3]. |
| q14 | After I sign the agreement, how soon will I get the money? | ✅ | Your loan will be disbursed within 2 business days after you e-sign the agreement. Requests completed before the 3:00 PM IST cut-off are processed the same business day, and those completed after it are processed the next business day [1]. Disbursement also requires that all KYC checks have passed and your bank account has been verified through a penny-drop test [2]. |
| q15 | Until what time can I complete my request to get same-day disbursement? | ✅ | Complete your request before the 3:00 PM IST cut-off and it will be processed the same business day [1]. If you complete it after the cut-off, it is processed on the next business day [1]. |
| q16 | How do you check that my bank account is correct before sending money? | ✅ | Before any money is sent, your bank account is verified with a penny-drop test. This test deposits Rs 1 into the account and confirms that the account holder name matches yours (the borrower's) or the approved supplier's [1]. |
| q17 | What happens if the money transfer to my account fails? | ✅ | If the transfer of your loan funds fails, the system automatically retries up to 3 times, 2 hours apart [1]. If all 3 attempts fail, the operations team reviews the transfer manually, and you are notified by SMS and email [1]. |
| q18 | Above what amount does a payout need two approvers? | ✅ | Any payout (disbursement) above Rs 25,00,000 needs approval from two authorised credit officers before it is released [1]. |
| q19 | Can supplier invoice financing be paid into the merchant's own account? | ✅ | No. Supplier invoice financing is never paid to the merchant; it goes directly to the approved supplier's verified bank account [1][3]. |
| q20 | What processing fee do you charge? | ✅ | The processing fee is 2% of the loan amount, with a minimum of Rs 1,999, and it is deducted from the disbursed amount [1]. GST at 18% is charged on top of the processing fee [1]. |
| q21 | What is the penalty if my auto-debit bounces? | ✅ | A bounce charge of Rs 500 applies each time your auto-debit fails because of insufficient funds [1]. If the EMI is still unpaid after the 3-day grace period, a late payment charge of 2% per month is also levied on the overdue amount [1]. |
| q22 | When am I allowed to close my loan early? | ✅ | You can fully close (foreclose) your loan only after 6 EMIs have been paid. The charge is 4% of the outstanding principal, unless you are an individual borrower on a floating interest rate, in which case there is no charge [1]. Supplier invoice financing works differently: you can repay it early at any time, and markup is charged only for the days used, with a minimum of 15 days [2]. |
| q23 | How much do I pay to foreclose a fixed-rate loan? | ✅ | Foreclosing a fixed-rate loan costs 4% of the outstanding principal, because only individual borrowers on a floating interest rate are exempt from the charge [1]. You can foreclose only after 6 EMIs have been paid [1]. |
| q24 | Which dates can I pick for my EMI? | ✅ | You can pick the 5th, 10th or 15th of each month as your EMI date [1]. EMIs are collected through an auto-debit (NACH or UPI AutoPay) mandate registered before disbursement [1]. |
| q25 | If I repay a markup loan early, is the markup reduced? | ✅ | Yes. If you repay supplier invoice financing (the markup loan) early, you are charged markup only for the days you actually used [1]. A minimum of 15 days of markup still applies [1]. |
| q26 | How many months of payslips do salaried applicants submit? | ✅ | Salaried applicants must submit payslips (salary slips) for the last 3 months. They must also submit bank statements for the last 6 months showing salary credits [1]. |
| q27 | For how many months of GST returns does a business need to provide? | ✅ | A business must provide GST returns for the last 12 months [1]. It must also submit a certificate of registration or incorporation, along with the income tax returns for the last 2 years and bank statements for the last 12 months required of self-employed applicants [1]. |
| q28 | How often do high-risk customers have to redo KYC? | ✅ | High-risk customers must complete re-KYC (be re-verified) every 2 years [1]. |
| q29 | What documents does a supplier need to give before receiving invoice financing? | ✅ | A supplier must provide its GSTIN, PAN, and either a cancelled cheque or a bank letter, and its bank account must pass the penny-drop test before it can receive invoice financing [1]. |
| q30 | At what times are recovery agents allowed to call me? | ✅ | Recovery agents may contact you only between 8:00 AM and 7:00 PM. They must not contact you before 8:00 AM or after 7:00 PM [1]. All collection calls are recorded [1]. |
| q31 | I lost my job. Can I pause my EMIs for a while? | ✅ | Yes. Job loss counts as genuine financial hardship, so you can request a moratorium (a pause on EMIs) of up to 3 months [1]. Interest keeps building up during the pause and is added to your outstanding principal, and you can get only one moratorium during the loan tenure [1]. |
| q32 | After how many days overdue does a loan become an NPA? | ✅ | A loan becomes an NPA once it is overdue for more than 90 days [1]. Accounts that are 61 to 90 days past due are classified as SMA-2 and are not yet NPAs [1]. |
| q33 | How long does the grievance officer have to resolve my complaint? | ✅ | The Grievance Redressal Officer must resolve your complaint within 30 days [1]. You first raise it with customer support, which responds within 7 days, and only unresolved complaints go to the officer [1]. If it is still unresolved after that, you may approach the RBI Ombudsman [1]. |
| q34 | Can I close my loan early, and what will it cost? | ✅ | For an EMI loan, you can close it early (foreclose) only after paying 6 EMIs. The charge is 4% of the outstanding principal, but individual borrowers on a floating interest rate pay no foreclosure charge [3]. Supplier invoice financing can be repaid early at any time, with markup charged only for the days actually used and a minimum of 15 days [1]. |
| u01 | What is the interest rate on a home loan? | ✅ | I couldn't find this in the Northwind Credit policy documents. Please contact support. |
| u02 | Does Northwind Credit offer credit cards? | ✅ | I couldn't find this in the Northwind Credit policy documents. Please contact support. |
| u03 | Who is the CEO of Northwind Credit? | ✅ | I couldn't find this in the Northwind Credit policy documents. Please contact support. |
| u04 | Can I pay my EMI using Bitcoin? | ✅ | I couldn't find this in the Northwind Credit policy documents. Please contact support. |
| u05 | What is the current RBI repo rate? | ✅ | I couldn't find this in the Northwind Credit policy documents. Please contact support. |
| u06 | What is the per-gram rate for a gold loan? | ✅ | I couldn't find this in the Northwind Credit policy documents. Please contact support. |
