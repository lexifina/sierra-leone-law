# Structure

One folder per law at the top level, named after its short title (`employment/`, `companies/`); a second law with the same name gets its year (`finance-2016/`). The Constitution is `constitution/`.

- **By section** (most Acts): one file per section, `sec-NNN.md` (`sec-071.md` is section 71), plus `sch-NN.md` for schedules and `README.md` listing the provisions.
- **Whole text** (the Acts listed below): one file, `text.md`, holding the Act as printed from its title to the printer's colophon, where the print's text layer is complete but could not be split into one file per section (side notes printed on the same line as the section number, two-column prints, Appropriation schedules), and every Act read by OCR. Their commits carry `Layout: whole text`. Each was checked to hold sections 1 to N in order, N being the last number of the printed Arrangement of Sections, and no repeated page; copies with missing pages are not here.

Each version is one commit dated noon (Africa/Freetown, GMT) on the day it took effect, with `In-force:` and `In-force-basis:` trailers; see README.md.

## Whole-text Acts (127)

| Folder | Act | Law | In force | Source |
| --- | --- | --- | --- | --- |
| `administration-estates-amendment/` | The Administration of Estates (Amendment) Act, 2006 | Act No. 5 of 2006 | 2006-04-20 | official print |
| `anti-corruption/` | The Anti-Corruption Act, 2000 | Act No. 1 of 2000 | 2000-02-03 | secondary copy |
| `anti-money-laundering/` | The Anti-Money Laundering Act, 2005 | Act No. 6 of 2005 | 2005-07-21 | official print |
| `anti-money-laundering-combating-financing-terrorism/` | The Anti Money Laundering and Combating of Financing of Terrorism Act, 2012 | Act No. 2 of 2012 | 2012-03-15 | official print |
| `anti-money-laundering-combating-financing-terrorism-financing-prolifer/` | The Anti-Money Laundering and Combating of Financing of Terrorism and Financing of Proliferation of Weapons of Mass Destruction Act, 2024 | Act No. 4 of 2024 | 2024-06-06 | official print, OCR |
| `appropriation/` | The Appropriation Act, 2005 | Act No. 4 of 2005 | 2005-06-09 | official print |
| `appropriation-1999/` | The Appropriation Act, 1999 | Act No. 2 of 1999 | 1999-01-01 | official print, OCR |
| `appropriation-2002/` | The Appropriation Act, 2002 | Act No. 8 of 2002 | 2002-01-01 | official print, OCR |
| `appropriation-2003/` | The Appropriation Act, 2003 | Act No. 1 of 2003 | 2003-03-20 | secondary copy, OCR |
| `appropriation-2004/` | The Appropriation Act, 2004 | Act No. 5 of 2004 | 2004-01-01 | official print |
| `appropriation-2006/` | The Appropriation Act, 2006 | Act No. 8 of 2006 | 2006-06-22 | official print |
| `appropriation-2007/` | The Appropriation Act, 2007 | Act No. 1 of 2007 | 2007-04-05 | official print |
| `appropriation-2008/` | The Appropriation Act, 2008 | Act No. 3 of 2008 | 2008-05-22 | official print |
| `appropriation-2009/` | The Appropriation Act, 2009 | Act No. 2 of 2009 | 2009-01-01 | official print |
| `appropriation-2019/` | The Appropriation Act, 2019 | Act No. 1 of 2019 | 2019-01-11 | official print |
| `appropriation-2021/` | The Appropriation Act, 2021 | Act No. 2 of 2021 | 2021-01-28 | official print |
| `appropriation-2022/` | The Appropriation Act, 2022 | Act No. 2 of 2022 | 2022-01-13 | official print |
| `appropriation-2023/` | The Appropriation Act, 2023 | Act No. 3 of 2023 | 2023-03-23 | official print, OCR |
| `appropriation-2024/` | The Appropriation Act, 2024 | Act No. 2 of 2024 | 2024-01-01 | official print, OCR |
| `appropriation-2025/` | The Appropriation Act, 2025 | Act No. 2 of 2025 | 2025-01-16 | official print |
| `armed-forces-republic-sierra-leone-amendment/` | The Armed Forces of the Republic of Sierra Leone (Amendment) Act, 2000 | Act No. 13 of 2000 | 2000-08-17 | secondary copy, OCR |
| `armed-forces-republic-sierra-leone-amendment-2003/` | The Armed Forces of the Republic of Sierra Leone (Amendment) Act, 2003 | Act No. 2 of 2003 | 2003-04-10 | official print |
| `arms-ammunition/` | The Arms and Ammunition Act, 2012 | Act No. 9 of 2012 | 2012-08-30 | official print |
| `bank-sierra-leone/` | The Bank of Sierra Leone Act, 2000 | Act No. 3 of 2000 | 2000-03-02 | secondary copy, OCR |
| `bank-sierra-leone-2019/` | The Bank of Sierra Leone Act, 2019 | Act No. 5 of 2019 | 2019-06-27 | official print |
| `bank-sierra-leone-amendment/` | The Bank of Sierra Leone (Amendment) Act, 1998 | Act No. 4 of 1998 | 1998-01-01 | official print, OCR |
| `civil-aviation/` | The Civil Aviation Act, 2019 | Act No. 7 of 2019 | 2019-08-29 | official print |
| `civil-aviation-2023/` | The Civil Aviation Act, 2023 | Act No. 27 of 2023 | 2023-06-29 | government body copy |
| `civil-marriage-amendment/` | The Civil Marriage (Amendment) Act, 2000 | Act No. 6 of 2000 | 2000-06-08 | official print, OCR |
| `constitution-sierra-leone-amendment/` | The Constitution of Sierra Leone (Amendment) Act, 2022 | Act No. 22 of 2022 | 2022-12-22 | official print, OCR |
| `constitutional-statutory-instruments/` | The Constitutional and Statutory Instruments Act, 1999 | Act No. 6 of 1999 | 1999-09-16 | secondary copy, OCR |
| `copy-right/` | The Copy Right Act, 2011 | Act No. 8 of 2011 | 2011-10-06 | secondary copy, OCR |
| `courts-amendment/` | The Courts (Amendment) Act 2006 | Act No. 2 of 2006 | 2006-03-23 | official print |
| `crown-lands-amendment/` | The Crown Lands (Amendment) Act, 1961 | Act No. 37 of 1961 | 1965-06-10 | secondary copy |
| `customs/` | The Customs Act, 2011 | Act No. 9 of 2011 | 2011-10-20 | government body copy |
| `development-learning-centre/` | The Development Learning Centre Act, 2007 | Act No. 17 of 2007 | 2007-09-11 | official print |
| `electoral-laws-amendment/` | The Electoral Laws (Amendment) Act, 2002 | Act No. 2 of 2002 | 2002-04-04 | official print, OCR |
| `electoral-provisions-amendment/` | The Electoral Provisions (Amendment) Act, 1998 | Act No. 3 of 1998 | 1998-09-25 | official print, OCR |
| `entertainment-tax-amendment/` | The Entertainment Tax (Amendment) Act, 2004 | Act No. 12 of 2004 | 2004-04-01 | official print |
| `environment-protection/` | The Environment Protection Act, 2000 | Act No. 2 of 2000 | 2000-03-02 | secondary copy, OCR |
| `explosives-amendment/` | The Explosives (Amendment) Act, 1974 | Act No. 18 of 1974 | 1974-12-31 | official print, OCR |
| `extradition/` | The Extradition Act, 1974 | Act No. 11 of 1974 | 1974-11-21 | secondary copy |
| `factories/` | The Factories Act, 1974 | Act No. 3 of 1974 | 1974-05-30 | official print, OCR |
| `finance-2007/` | The Finance Act, 2007 | Act No. 22 of 2007 | 2007-09-20 | secondary copy |
| `finance-2010/` | The Finance Act, 2010 | Act No. 2 of 2010 | 2010-01-01 | official print |
| `finance-2011/` | The Finance Act, 2011 | Act No. 12 of 2011 | 2011-11-10 | official print |
| `finance-2014/` | The Finance Act, 2015 | Act No. 15 of 2014 | 2014-12-30 | secondary copy |
| `finance-2017/` | The Finance Act, 2017 | Act No. 1 of 2017 | 2017-06-08 | official print |
| `finance-2023/` | The Finance Act, 2023 | Act No. 14 of 2023 | 2023-04-28 | government body copy |
| `finance-2024/` | The Finance Act, 2024 | Act No. 1 of 2024 | 2024-01-11 | official print, OCR |
| `fiscal-management-control/` | The Fiscal Management and Control Act, 2017 | Act No. 9 of 2017 | 2017-07-01 | official print |
| `fisheries-management-development-amendment/` | The Fisheries (Management and Development) (Amendment) Act, 2007 | Act No. 10 of 2007 | 2007-09-06 | official print |
| `freetown-municipality-amendment/` | The Freetown Municipality (Amendment) Act, 1975 | Act No. 8 of 1975 | 1975-08-14 | official print, OCR |
| `goods-services-tax/` | The Goods and Services Tax Act, 2009 | Act No. 6 of 2009 | 2009-09-01 | official print |
| `government-budgeting-accountability-amendment/` | The Government Budgeting and Accountability (Amendment) Act, 2011 | Act No. 6 of 2011 | 2011-07-14 | secondary copy, OCR |
| `guma-valley-water-company/` | The Guma Valley Water Company Act, 2017 | Act No. 6 of 2017 | 2017-08-17 | official print |
| `hospital-boards/` | The Hospital Boards Act, 2003 | Act No. 6 of 2003 | 2003-11-06 | secondary copy, OCR |
| `human-rights-commission-sierra-leone/` | The Human Rights Commission of Sierra Leone Act, 2004 | Act No. 9 of 2004 | 2004-08-26 | official print |
| `ihe-appropriation/` | The Ihe Appropriation Act, 1998 | Act No. 2 of 1998 | 1998-02-17 | official print, OCR |
| `income-tax/` | The Income Tax Act, 2000 | Act No. 8 of 2000 | 2000-06-15 | secondary copy |
| `investment-promotion/` | The Investment Promotion Act, 2004 | Act No. 10 of 2004 | 2004-08-26 | official print |
| `legal-practitioners/` | The Legal Practitioners Act, 2000 | Act No. 15 of 2000 | 2000-10-12 | secondary copy, OCR |
| `legal-practitioners-amendment-2005/` | The Legal Practitioners (Amendment) Act, 2005 | Act No. 2 of 2005 | 2005-03-10 | official print |
| `legal-practitioners-amendment-2015/` | The Legal Practitioners (Amendment) Act, 2015 | Act No. 2 of 2015 | 2015-08-06 | official print |
| `local-courts/` | The Local Courts Act, 2011 | Act No. 10 of 2011 | 2011-10-27 | official print, OCR |
| `local-courts-amendment/` | The Local Courts (Amendment) Act, 1965 | Act No. 29 of 1965 | 1965-10-01 | secondary copy |
| `local-courts-amendment-1966/` | The Local Courts (Amendment) Act, 1966 | Act No. 28 of 1966 | 1966-09-22 | secondary copy |
| `local-courts-amendment-1974/` | The Local Courts (Amendment) Act, 1974 | Act No. 19 of 1974 | 1974-11-08 | official print, OCR |
| `local-courts-amendment-2014/` | The Local Courts (Amendment) Act, 2014 | Act No. 1 of 2014 | 2014-05-01 | official print |
| `local-government-amendment-2017/` | The Local Government (Amendment) Act, 2017 | Act No. 2 of 2017 | 2017-06-22 | official print |
| `local-government-amendment-2022/` | The Local Government (Amendment) Act, 2022 | Act No. 7 of 2022 | 2022-06-16 | official print, OCR |
| `merchant-shipping/` | The Merchant Shipping Act, 2003 | Act No. 3 of 2003 | 2003-07-10 | secondary copy |
| `mines-minerals/` | The Mines and Minerals Act, 2009 | Act No. 12 of 2009 | 2010-01-07 | official print |
| `mines-minerals-amendment/` | The Mines and Minerals (Amendment Act, 1999), 1999 | Act No. 1 of 1999 | 1999-07-22 | secondary copy, OCR |
| `mines-minerals-amendment-2004/` | The Mines and Minerals (Amendment) Act, 2004 | Act No. 7 of 2004 | 2004-07-01 | official print |
| `national-commission-social-action-amendment-2008/` | The National Commission for Social Action (Amendment) Act, 2008 | Act No. 8 of 2008 | 2008-07-31 | official print |
| `national-communications-authority/` | The National Communications Authority Act, 2022 | Act No. 16 of 2022 | 2022-09-16 | official print |
| `national-development-induced-resettlement/` | The National Development-Induced Resettlement Act, 2023 | Act No. 20 of 2023 | 2023-06-08 | official print, OCR |
| `national-electoral-commission/` | The National Electoral Commission Act, 2002 | Act No. 1 of 2002 | 2002-02-07 | secondary copy |
| `national-electricity/` | The National Electricity Act, 2011 | Act No. 16 of 2011 | 2012-02-09 | official print |
| `national-hiv-aids-commission/` | The National HIV and AIDS Commission Act, 2011 | Act No. 11 of 2011 | 2011-11-03 | official print, OCR |
| `national-monitoring-evaluation-agency/` | The National Monitoring and Evaluation Agency Act, 2024 | Act No. 3 of 2024 | 2024-05-02 | official print, OCR |
| `non-citizens-interests-land/` | The Non-citizens (Interests in Land) Act, 1966 | Act No. 30 of 1966 | 1966-09-22 | official print, OCR |
| `ombudsman/` | The Ombudsman Act, 1997 | Act No. 2 of 1997 | 1997-05-08 | official print, OCR |
| `other-financial-services-amendment/` | The Other Financial Services (Amendment) Act, 2007 | Act No. 4 of 2007 | 2007-05-17 | official print |
| `overseas-employment-migrant-workers/` | The Overseas Employment and Migrant Workers Act, 2023 | Act No. 12 of 2023 | 2023-04-28 | official print, OCR |
| `passports-amendment/` | The Passports (Amendment) Act, 1974 | Act No. 15 of 1974 | 1974-06-30 | official print, OCR |
| `pay-roll-tax-amendment/` | The Pay-Roll Tax (Amendment) Act, 1974 | Act No. 16 of 1974 | 1974-12-12 | official print, OCR |
| `petroleum-exploration-production/` | The Petroleum (Exploration and Production) Act, 2011 | Act No. 7 of 2011 | 2011-09-08 | official print, OCR |
| `petroleum-regulatory-agency/` | The Petroleum Regulatory Agency Act, 2014 | Act No. 3 of 2014 | 2014-06-26 | official print |
| `pharmacy-drugs/` | The Pharmacy and Drugs Act, 2001 | Act No. 12 of 2001 | 2001-12-13 | secondary copy, OCR |
| `political-parties/` | The Political Parties Act, 2002 | Act No. 3 of 2002 | 2002-02-21 | official print, OCR |
| `political-parties-amendment/` | The Political Parties (Amendment) Act, 2002 | Act No. 6 of 2002 | 2002-02-21 | official print, OCR |
| `presidential-elections-amendment-decree/` | The Presidential Elections (Amendment) Decree 1996 | NPRC Decree No. 5 of 1996 | 1996-03-14 | official print, OCR |
| `public-debt-management/` | The Public Debt Management Act, 2011 | Act No. 2 of 2011 | 2011-03-24 | official print |
| `public-health/` | The Public Health Act, 2022 | Act No. 17 of 2023 | 2023-05-12 | official print, OCR |
| `public-health-amendment/` | The Public Health Amendment Act, 2014 | Act No. 10 of 2014 | 2014-10-16 | secondary copy |
| `public-order/` | The Public Order Act, 1965 | Act No. 46 of 1965 | 1965-12-31 | secondary copy |
| `public-private-partnership/` | The Public Private Partnership Act, 2014 | Act No. 11 of 2014 | 2014-10-30 | official print |
| `registration-customary-marriage-divorce/` | The Registration of Customary Marriage and Divorce Act, 2009 | Act No. 1 of 2009 | 2009-01-22 | secondary copy |
| `residual-special-court-sierra-leone-agreement-ratification/` | The Residual Special Court for Sierra Leone Agreement (Ratification) Act, 2011 | Act No. 1 of 2012 | 2012-02-09 | official print |
| `revolutionary-united-front-sierra-leone-participation-political-democr/` | The Revolutionary United Front of Sierra Leone (Participation in Political and Democratic Process) Act, 1999 | Act No. 4 of 1999 | 1999-07-23 | secondary copy, OCR |
| `road-maintenance-fund-administration/` | The Road Maintenance Fund Administration Act, 2010 | Act No. 3 of 2010 | 2010-04-15 | official print |
| `road-transport-authority-amendment/` | The Road Transport Authority (Amendment) Act, 2003 | Act No. 5 of 2003 | 2003-09-11 | secondary copy, OCR |
| `road-transport-authority-amendment-2014/` | The Road Transport Authority (Amendment) Act, 2014 | Act No. 16 of 2014 | 2014-12-30 | secondary copy |
| `sierra-leone-nursing-midwifery-council/` | The Sierra Leone Nursing and Midwifery Council Act, 2023 | Act No. 9 of 2023 | 2023-04-28 | official print, OCR |
| `sierra-leone-peace-keeping-law-enforcement-academy/` | The Sierra Leone Peace Keeping and Law Enforcement Academy Act, 2017 | Act No. 7 of 2017 | 2017-08-31 | official print |
| `sierra-leone-ports-harbours-authority/` | The Sierra Leone Ports and Harbours Authority Act, 2023 | Act No. 29 of 2023 | 2023-10-19 | official print, OCR |
| `sierra-leone-produce-marketing-repeal/` | The Sierra Leone Produce Marketing Act (Repeal) Act, 2013 | Act No. 1 of 2013 | 2013-08-01 | official print |
| `sierra-leone-public-transport-authority/` | The Sierra Leone Public Transport Authority Act, 2023 | Act No. 21 of 2023 | 2023-06-15 | official print, OCR |
| `sierra-leone-roads-authority-amendment/` | The Sierra Leone Roads Authority (Amendment) Act, 2010 | Act No. 4 of 2010 | 2010-04-15 | official print |
| `sierra-leone-students-loan-scheme/` | The Sierra Leone Students' Loan Scheme Act, 2021 | Act No. 8 of 2021 | 2021-12-30 | official print, OCR |
| `sierra-rutile-agreement-ratification/` | The Sierra Rutile Agreement (Ratification) Act, 2002 | Act No. 4 of 2002 | 2002-03-21 | secondary copy, OCR |
| `special-court-agreement-ratification/` | The Special Court Agreement, 2002 (Ratification) Act, 2002 | Act No. 9 of 2002 | 2002-04-25 | secondary copy, OCR |
| `state-salaries-pensions-gratuities-other-benefits-2001/` | The State Salaries, Pensions, Gratuities and Other Benefits Act, 2001 | Act No. 1 of 2001 | 2001-05-03 | secondary copy |
| `summary-ejectment-amendment/` | The Summary Ejectment (Amendment) Act, 2006 | Act No. 1 of 2006 | 2006-02-09 | official print |
| `supplementary-appropiation/` | The Supplementary Appropiation Act, 2022 | Act No. 1 of 2022 | 2022-01-07 | official print |
| `supplementary-appropriation/` | The Supplementary Appropriation Act, 2014 | Act No. 12 of 2014 | 2014-12-30 | official print |
| `supplementary-appropriation-2018/` | The Supplementary Appropriation Act, 2018 | Act No. 13 of 2018 | 2018-07-19 | official print |
| `supplementary-appropriation-2023/` | The Supplementary Appropriation Act, 2023 | Act No. 30 of 2023 | 2023-10-19 | official print, OCR |
| `tax-duty-exemption/` | The Tax and Duty Exemption Act, 2023 | Act No. 25 of 2023 | 2023-06-22 | official print, OCR |
| `telecommunications/` | The Telecommunications Act, 2006 | Act No. 9 of 2006 | 2006-08-03 | official print |
| `telecommunications-amendment-2009/` | The Telecommunications (Amendment) Act, 2009 | Act No. 8 of 2009 | 2009-09-03 | official print, OCR |
| `transfer-defence-lands/` | The Transfer of Defence Lands Ordinance, 1961 | Ordinance No. 8 of 1961 | 1961-04-02 | secondary copy |
| `universities-amendment/` | The Universities (Amendment) Act, 2014 | Act No. 6 of 2014 | 2014-09-25 | secondary copy |
| `wages-compensation-commission/` | The Wages and Compensation Commission Act, 2023 | Act No. 19 of 2023 | 2023-06-08 | official print, OCR |
| `work-permit/` | The Work Permit Act, 2023 | Act No. 11 of 2023 | 2023-04-28 | official print, OCR |
