"""The yes-or-no questions on the Feb. 23, 2027 ballot, from the Board of Elections' list of Dec. 22, 2026. Our short version of each; `yes` = what a yes vote says. where: {ward: [precincts] or None for the whole ward}; {} = the whole city.
`go` = the tool or page on this site that covers the same thing."""
Q = [
 dict(id='monument', t='A monument to Chicago’s music and arts', yes='The city should build a permanent monument to what Chicago has given the world in music and the arts.', where={}),
 dict(id='counsel', t='The City Council’s own lawyers', yes='The Council should have its own lawyers, separate from the city’s Law Department, and pay for them in full.', where={}),
 dict(id='debts', t='City workers’ debts to the city', yes='The city should hold back money from the CTA, public schools, Park District, City Colleges and Chicago Housing Authority if they don’t make their workers repay debts to the city.', where={}),
 dict(id='housing', t='A housing law with limits on rent', yes='Officials should back a law with limits on rent, money for home repairs, property tax relief, local hiring, and a ban on splitting a building’s utility bill among tenants.', where={5: None, 7: [5, 6, 7], 20: [15, 16]}),
 dict(id='western', t='Bus rapid transit on Western Avenue', yes='Western Avenue should get faster buses from Howard to 79th, with their own lanes, better stops and changes to the traffic lights.', where={26: None, 40: None}, go=('/transit/', 'See it in the transit simulator')),
 dict(id='ranked', t='Ranked-choice voting', yes='Voters should rank the candidates for city offices, which would end runoffs.', where={30: None, 40: None}),
 dict(id='dlsd', t='The future of DuSable Lake Shore Drive', yes='The state should hold an open public process on the north half of the drive, looking at transit, safety, pollution, parks and getting to the lake.', where={43: None, 44: None, 46: None, 48: None}),
 dict(id='mars', t='The old Mars Wrigley factory site', yes='The site at 2019 N. Oak Park Ave. should follow a neighborhood plan: a library, job training, sports, parking, a Mars museum and shops, with no high-density housing.', where={29: [4, 5, 6, 7, 8]}),
 dict(id='woodlawn', t='A public mental health center in Woodlawn', yes='The city should reopen a public mental health center in Woodlawn, run by its own health department.', where={5: [14, 21, 25], 20: [16, 17]}),
 dict(id='park', t='A national park on the lakefront', yes='The parks and public land along Lake Michigan should be nominated as a national park.', where={5: [23], 8: [21], 49: [5]}),
 dict(id='bears', t='Public money for a Bears stadium', yes="The state, county and city should give public money to a new Bears stadium on contaminated land.", where={7: [7]}, go=('/bears/', 'Compare the stadium sites')),
 dict(id='sheridan', t='A lakefront high-rise at Sheridan and Thorndale', yes='The land should be rezoned for about 600 homes with a 30-year tax break, even though the building is over Sheridan Road’s height and density limits.', where={48: [8, 18, 22, 33]}),
 dict(id='granville', t='Barriers on Granville Avenue', yes='The city should take out the barriers and signs put up in 2025 that keep cars off Granville from Broadway and Clark.', where={48: [25, 30, 34, 35]}),
 dict(id='corp', t='A tax on large companies', yes='The alderperson should back a tax on companies with 500 or more workers, except grocery stores and nonprofits, to pay for youth jobs, mental health care and violence prevention.', where={50: [6, 7, 8, 13, 15, 19, 20, 21]}),
]
