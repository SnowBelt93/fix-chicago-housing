"""What each promise would save or cost the city in a year, and what each person has done. Edit here, then run  python3 tools/mayor/page.py
Rules (printed on the page): the same promise gets the same price for everyone; a promise with no amount, number or date gets no price; never a total score, never a verdict.
  M[candidate] = [(kind, words, low, high, whose number, note, [sources], tag)]     $ millions a year
  kind: in = saves or raises money every year · one = one time only · out = costs money every year · np = can't be priced
  whose: me = the candidate's own number, not checked · city = a city study or budget estimate · us = our estimate
  tag: 'issue:n' puts the price beside that line in the comparison (n counts from 0 in data.py)"""
GAP = 942.7; GAP_YEAR = 2028          # 2027 Budget Forecast, base outlook
NEW, AVG, DET, CLERK = 65862, 111782, 137982, 61690      # 2027 budget: a new officer's pay, the average officer, a detective, a police civilian clerk (city positions data, t952-rj49)
BEN = 1.4                             # benefits on top of pay; an assumption, the same one the budget tool uses
def off(n): return round(n * NEW * BEN / 1e6), round(n * AVG * BEN / 1e6)
SRC = {
 'termstart': ('WTTW on the 2027 city elections', 'https://news.wttw.com/node/54511'),
 'trades30': ('Chicago Sun-Times on the trades contract', 'https://chicago.suntimes.com/2023/9/7/23863160/city-workers-labor-contracts-approved-committee-sick-parental-leave'),
 'fopcba': ('The city’s contract with police officers', 'https://www.chicago.gov/content/dam/city/depts/dol/Collective%20Bargaining%20Agreements/BU-91-Chicago-John-Dineen-Lodge-No.-7-CBA-2017-2027-Final.pdf'),
 'jh_5': ('His book, chapter 5', 'https://joeforchicago.com/the-holberg-plan/read/chapter-5-the-fiscal-flywheel'),
 'fc': ('City of Chicago 2027 budget forecast', 'https://news.wttw.com/sites/default/files/article/file-attachments/2027%20Chicago%20Budget%20Forecast.pdf'),
 'pos': ('City budget, every job and its pay', 'https://data.cityofchicago.org/d/t952-rj49'),
 'ss': ('CBS Chicago on the ShotSpotter contract', 'https://www.cbsnews.com/chicago/news/chicagos-short-term-deal-crime-database-company-shotspotter'),
 'ey': ('Ernst & Young study for the city', 'https://news.wttw.com/sites/default/files/article/file-attachments/ErnstYoungReport.pdf'),
 'tifs': ('WTTW on the 2027 forecast', 'https://news.wttw.com/2026/09/03/chicago-faces-882m-budget-gap-2027-johnson-touts-smaller-expected-election-year'),
 'crisis': ('MindSite News on the crisis teams', 'https://mindsitenews.org/?p=12299'), 'clin': ('CBS Chicago on the clinic plan', 'https://www.cbsnews.com/chicago/news/mayor-johnson-public-mental-health-center'),
 'rich': ('WTTW on a study of the tax, Apr. 8, 2026', 'https://news.wttw.com/2026/04/08/millionaire-s-tax-could-raise-billions-annual-revenue-illinois-study'),
 'x50': ('Axios Chicago, Nov. 14, 2024', 'https://www.axios.com/local/chicago/2024/11/14/city-council-mayor-brandon-johnson-property-tax-hike'), 'b25': ('FOX 32, Dec. 2024', 'https://www.fox32chicago.com/news/city-council-budget-meeting-monday'),
 'b26': ('Better Government Association', 'https://www.bettergov.org/?p=17381'), 'dec24': ('ABC7, Dec. 24, 2026', 'https://abc7chicago.com/post/mayor-brandon-johnson-shares-amended-budget-proposal-chicago-city-council-christmas-eve-deadline-looms/20194472/'),
 'bill': ('Capitol News Illinois, Feb. 2022', 'https://capitolnewsillinois.com/news/comptroller-says-proposed-budget-could-lead-state-to-another-credit-upgrade/'), 'bill2': ('NPR Illinois, Oct. 2022', 'https://www.nprillinois.org/illinois/2022-10-04/comptrollers-race-mendoza-touts-states-fiscal-progress-teresi-focuses-on-recent-corruption'), 'sm_a': ('Campaign site', 'https://susanamendoza.com/accomplishments'),
 'cars': ('His House office, Sept. 2023', 'https://quigley.house.gov/issue/transportation?page=1'), 'create': ('His House office, Sept. 20, 2024', 'https://quigley.house.gov/media-center/press-releases/quigley-announces-more-200-million-federal-funding-chicago'),
 'mp_w': ('Her office’s press list, 2001', 'https://www.cookcountytreasurer.com/archivednews.aspx?year=2001'), 'mp_r': ('ABC7, spring 2026', 'https://abc7chicago.com/post/ahead-cook-county-property-tax-bill-deadline-thousands-waiting-186m-refunds-tyler-technologies-upgrade/18817640/'), 'mp_r2': ('ABC7, May 21, 2026', 'https://abc7chicago.com/post/cook-county-treasurers-office-sending-millions-property-tax-refunds-year-long-delay-thanks-ai-experts/19146165/'), 'mp_s': ('Her office’s studies', 'https://cookcountytreasurer.com/pappasstudies.aspx'),
 'gc_v': ('Block Club, Nov. 24, 2020', 'https://blockclubchicago.org/2020/11/24/94-million-property-tax-hike-is-coming-after-divided-council-votes-yes/'),
 'cha1': ('Tribune, Sept. 2025, via AOL', 'https://www.aol.com/interim-chicago-housing-authority-ceo-155200076.html'), 'cha2': ('WTTW, March 17, 2026', 'https://news.wttw.com/2026/03/17/cha-board-picks-head-washington-dc-public-housing-agency-ceo-over-mayor-s-objections'), 'cha3': ('FOX 32, April 2026', 'https://www.fox32chicago.com/news/cha-board-chair-speaks-out-against-attempted-firing-i-remain-operating-chair'),
}
ss = lambda tag: ('out', 'Bring back ShotSpotter', 9, 9, 'us', 'About what the city paid for it each year.', ['ss'], tag)
FREEZE = 'The city’s forecast already assumes no property tax increase, so this doesn’t change the gap.'
M = {
 'kelly': [
  ('one', 'Sell office space the city doesn’t use', 29.5, 29.5, 'city', 'The city study’s first-year figure. It adds up to more over ten years.', ['ey'], 'taxes:1'),
  ('out', 'Fill nearly 2,000 open police jobs', *off(2000), 'us', 'Some of these jobs are already in the budget, so the added cost would be lower. His 400 train officers are counted here.', ['pos'], 'police:0'),
  ss('police:1'),
  ('np', 'Cancel contracts he can’t justify')],
 'giannoulias': [
  ('in', 'Cut middle managers', 18.5, 37, 'city', 'The city study’s number, reached over a few years. The low end is our guess at halfway.', ['ey'], 'taxes:2'),
  ('in', 'Combine contracts', 55, 111, 'city', 'The city study doesn’t say how much of this repeats each year.', ['ey'], ''),
  ('in', 'Shrink the vehicle fleet', 16.5, 30.9, 'city', 'Part of this is a one-time sale of vehicles.', ['ey'], ''),
  ('out', 'Hire 1,000 more officers', *off(1000), 'us', 'His 100 officers for the L are counted here.', ['pos'], 'police:0'),
  ('out', 'Bring back gunshot detection', 9, 9, 'us', 'Priced like ShotSpotter, the system the city had.', ['ss'], 'police:1'),
  ('out', 'Raise violence prevention spending', 8, 8, 'me', '', ['ag'], 'care:0'),
  ('np', 'Improve mental health crisis teams'), ('np', 'Offer pension buyouts'), ('np', 'Put starter homes on 10,000 city lots')],
 'brewer': [('np', 'Focus city services on the most violent neighborhoods'), ('np', 'More police training and supervision'), ('np', 'Grow the tax base'), ('np', 'Recruit employers')],
 'wilson': [
  ('in', 'Cut spending', 1000, 1000, 'me', 'His target. The city study found $530 million to $1.4 billion, but that mixes yearly, one-time and ten-year amounts.', ['ww_b', 'ey'], 'taxes:1'),
  ('in', 'More revenue from economic growth', 500, 500, 'me', 'His target, without raising tax rates.', ['ww_b'], ''),
  ('out', 'Hire 1,000 more officers', *off(1000), 'us', '', ['pos'], 'police:0'), ss('police:1'),
  ('out', 'Train 5,000 residents a year', 30, 30, 'me', '', ['ww_b'], 'jobs:1'),
  ('np', 'Expand affordable housing and end homelessness'), ('np', 'Put mental health services first'), ('np', 'Cut business taxes and license rules'), ('np', 'Replace lead pipes faster')],
 'quigley': [
  ('in', 'Carry out a city study’s savings', 530, 1300, 'me', 'He counts all of it as yearly. The study mixes yearly, one-time and ten-year amounts.', ['mq_b', 'ey'], 'taxes:0'),
  ('out', 'Move 600 officers off desks', 0, round(600 * CLERK * BEN / 1e6), 'us', 'The high end hires a civilian for every desk job. The low end leaves them empty.', ['pos'], 'police:0'),
  ('out', 'Send crisis teams at all hours', 7, 16.8, 'city', 'Rough figures from the Mayor’s office.', ['crisis'], 'care:1'),
  ('out', 'Reopen mental health clinics', 19.8, 19.8, 'city', 'What a city plan to keep opening clinics was short for 2027.', ['clin'], 'care:0'),
  ('np', 'Set a hard limit on police overtime'), ('np', 'Fund violence prevention that shows results'), ('np', 'Pay more into pensions when possible'), ('np', 'Train 10,000 construction workers')],
 'johnson': [('nt', 'We found no plan for the 2028 gap. His 2027 budget is before the Council now, and lasting fixes in it would shrink the gap.')],
 'mendoza': [
  ('out', 'Stop using TIF money for operating costs', 77, 77, 'us', 'The city’s share, about 23%, of the $340 million it expected to take from these districts for 2027.', ['tifs'], 'taxes:2'),
  ss('police:1'),
  ('np', 'Curb spending and administrative costs'), ('np', 'Fill police vacancies'), ('np', 'Cut fees on small businesses'), ('np', 'Offer early pension buyouts'), ('np', 'Replace lead water pipes')],
 'nee': [('np', 'Bring in more revenue and lower costs'), ('np', 'Hold safety programs to clear measures')],
 'quinlan': [('np', 'Write a 10-year budget plan'), ('np', 'End TIF districts that have done their job'), ('np', 'Put mentoring first and expand trauma care')],
 'pappas': [('np', 'Change the state’s TIF law'), ('np', 'Go through the budget with a team of experts')],
 'holberg': [
  ('in', 'Shrink the main budget 5% a year', 300, 300, 'me', 'He’d cut 10% of old spending each year and allow 5% in new. That’s 5% of a budget of about $6 billion. He doesn’t say which services.', ['jh_5'], 'taxes:2'),
  ('in', 'Borrow at lower rates after credit upgrades', 100, 200, 'me', '', ['jh_5'], ''),
  ('np', 'Lower property taxes. Each 1% off costs the city about $19 million a year'), ('np', 'Carry out more than 145 savings ideas'), ('np', 'Fund violence prevention, youth programs and crisis teams'), ('np', 'Lead-free water citywide'), ('np', 'Move to clean energy faster')],
 'ma': [('out', 'Start a guaranteed income program', 6, 6, 'me', 'Her example: 1,000 people for a year.', ['zm'], 'jobs:0'), ('np', 'Lower property taxes. Each 1% off costs the city about $19 million a year'), ('np', 'Renovate affordable homes'), ('np', 'Offer free career tutoring')],
 'carter': [ss('police:1'), ('np', 'Pay for an outside audit and an office to expose waste'), ('np', 'Build more treatment and recovery services'), ('np', 'Lower taxes on businesses'), ('np', 'A stronger police department')],
 'cardenas': [
  ('in', 'His list of budget cuts', 255.7, 255.7, 'me', '', ['gc_f'], 'taxes:0'),
  ('out', 'Add 575 officers and 50 detectives', round((575 * NEW + 50 * DET) * BEN / 1e6), round((575 * AVG + 50 * DET) * BEN / 1e6), 'us', 'He’d pay for 500 of them by cutting overtime. The other 75 would ride the L.', ['pos', 'gc_p'], 'police:0'),
  ('out', 'Violence prevention', 15, 15, 'me', '', ['gc_p'], 'care:0'),
  ('np', 'A crime center with cameras watched around the clock'), ('np', 'Support child care and early learning'), ('np', 'Charge the largest power users a fee')],
}
FLAT = {   # promises that don't move the gap, and why
 'kelly': [FREEZE], 'giannoulias': [FREEZE, 'The 3% tax on income above $1 million would go to the state. The state hasn’t said what Chicago would get.', 'He says state money would pay for preschool.'],
 'wilson': [FREEZE, 'The $100 million from combining schools would go to the school district, which has its own budget.'], 'johnson': [FREEZE, 'The extra pension payment he plans is already in the city’s 2027 numbers.'],
 'holberg': ['He says cheaper investing would earn the pension funds about $110 million a year. That money stays in the funds.', 'A freeze doesn’t change the gap. The city’s forecast already assumes no property tax increase.'], 'carter': ['A freeze doesn’t change the gap. A 2% increase after the audit would raise up to $37 million a year.'],
 'cardenas': [FREEZE, 'The extra $350 million for pensions is about what the city already plans to pay.'], 'mendoza': ['She’d raise property taxes only as a last resort. The city’s forecast assumes no increase.'],
}
# what they've done: (issue or '', words, source). The jobs they've held, their votes and results on record. At most four each; same plain wording for everyone.
DID = {
 'kelly': [('', 'Lobbyist in Chicago and Springfield for nearly 30 years. Clients include the White Sox and the United Center.', 'roster'), ('taxes', 'Negotiated the deal that brought Bally’s, the city’s first casino.', 'wttw'), ('', 'Owns All-Circo, a lobbying firm, and co-owns a security company.', 'wttw')],
 'giannoulias': [('', 'Secretary of state since 2023.', 'wttw'), ('', 'Illinois treasurer from 2007 to 2011. Lost the 2010 race for U.S. Senate.', 'wttw')],
 'brewer': [('housing', 'On the Chicago Housing Authority’s board since 2013, and ran the agency from September 2025 until a new CEO took over in April 2026.', 'cha1'), ('housing', 'Led the board when it voted 7–2 to hire that CEO over the Mayor’s objections.', 'cha3'), ('jobs', 'Partner at a law firm. Co-owns the Wiener’s Circle and a marijuana dispensary.', 'wttw')],
 'wilson': [('jobs', 'Founded Omar Supplies, a medical supply company.', 'wttw'), ('', 'Ran for mayor in 2015, 2019 and 2023. In 2019 he finished fourth, with 10.6%.', 'roster'), ('', 'Ran for president in 2016 and U.S. Senate in 2020.', 'wttw')],
 'quigley': [('', 'Cook County commissioner before he went to Congress in 2009.', 'roster'), ('cta', 'Top Democrat on the House panel that writes transportation and housing spending in 2023 and 2024. Announced $200 million for new CTA rail cars with Illinois’ senators.', 'cars'), ('cta', 'Announced $210 million in federal money to fix freight and rail bottlenecks.', 'create')],
 'johnson': [('', 'Cook County commissioner and teachers union organizer before he was mayor.', 'wttw'), ('housing', 'Got a $1.25 billion bond for housing and jobs passed.', 'bj'), ('taxes', 'Proposed a $300 million property tax increase for 2025. The Council voted it down 50–0, then passed his budget 27–23 without it.', 'x50 b25'), ('taxes', 'For 2026 the Council passed its own budget, without his tax on large companies. He let it become law.', 'b26')],
 'mendoza': [('taxes', 'Comptroller since 2016. The state’s unpaid bills fell from a high of $16.7 billion to about $2.9 billion by early 2022.', 'bill'), ('taxes', 'Her 2022 opponent said federal pandemic money did much of that.', 'bill2'), ('', 'City clerk from 2011 to 2016. Spread city sticker sales across the year.', 'sm_a'), ('', 'Ran for mayor in 2019 and finished fifth, with about 9%.', 'roster')],
 'nee': [('care', 'Heart doctor at the Hines VA hospital. Reported heart tests that no one had read, and testified to a U.S. Senate panel.', 'roster')],
 'quinlan': [('', 'Governor Blagojevich’s general counsel for three years. Left after the governor’s arrest.', 'roster'), ('schools', 'Represented Pedro Martinez, the former schools CEO.', 'wttw'), ('care', 'Chairs the board of Lawrence Hall, which serves children who have been through trauma.', 'nbc')],
 'pappas': [('taxes', 'County treasurer since 1998. Put property tax payments online in 2001.', 'mp_w'), ('taxes', 'Publishes studies on who pays property taxes and where the money goes.', 'mp_s'), ('taxes', 'In spring 2026, $186 million in refunds was held up. The county blamed a contractor’s computer system, and the contractor blamed missing county data. Refunds started going out in May.', 'mp_r mp_r2')],
 'holberg': [('schools', 'Taught on the West Side.', 'roster'), ('jobs', 'Started a financial advice company in 2015. A larger firm bought it.', 'roster'), ('', 'Wrote a guide to personal finance.', 'roster')],
 'ma': [('housing', 'Develops and manages real estate. Worked for nonprofits before that.', 'roster'), ('', 'Chairs the Cook County Green Party.', 'roster')],
 'carter': [('jobs', 'Started a personal training business.', 'roster'), ('immigration', 'Co-founded Chicago Flips Red and testified in Congress against the city’s immigration law.', 'roster')],
 'cardenas': [('', 'Alderperson for the 12th Ward for nearly 20 years. Chaired the environment committee.', 'wttw'), ('taxes', 'Voted for a $94 million property tax increase in 2020. It passed 28–22.', 'gc_v'), ('taxes', 'Abstained when the Council leased out the parking meters under Mayor Daley.', 'roster'), ('taxes', 'Now sits on the county board that hears property tax appeals.', 'wttw')],
}
# what changed: (date, candidate, what, source). A new or reversed position only. Newest first.
CH = [('2026-12-24', 'johnson', 'Scaled back his proposed tax increase on cloud software and equipment leases, in a new offer to the Council.', 'dec24'),
 ('2026-12-11', 'johnson', 'Dropped his proposed tax on large companies for each worker.', 'bj_d')]
