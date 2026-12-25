"""Which of the named givers also deal with City Hall (owner, Dec. 25: "Givers with business at City Hall"). Written by hand from tools/raw/mayor/cityhall.json (cityhall.py on main) and the city's own labor contracts; read Dec. 25, 2026.
Three kinds only, the same test for everyone:
  u  a union with a labor contract covering city workers (chicago.gov, Department of Law, Collective Bargaining Agreements)
  k  a company or group paid under a city contract since April 5, 2023 (city Payments and Contracts data)
  l  a client of a lobbyist registered with the city in 2023 or later (city Lobbyist Data; topics are the ones the lobbyists reported)
Left out on purpose: law firms the city paid without a contract (Salvi, Schostok & Pritchard got $40.1 million, which matches its clients' two police chase settlements; we couldn't check the others), dues the city passes to unions from paychecks, payments under a contract smaller than $20,000, and anything matched by name alone.
A gift and a contract side by side isn't evidence that one led to the other, and the page says so once."""
CBA = 'https://chicago.gov/city/en/depts/dol/supp_info/city_of_chicago_collectivebargainingagreements.html'
PAY, LOB = 'https://data.cityofchicago.org/Administration-Finance/Payments/s4vu-giwb', 'https://data.cityofchicago.org/browse?q=lobbyist'
END = 'https://news.wttw.com/2025/10/07/key-city-panel-endorses-proposed-firefighters-union-contract'      # the firefighters' contract; the city's own files show the same end date for at least 11 others
U = {"LIUNA Chicago Laborers' District Council PAC": 'City laborers', 'IBEW Local 134': 'City electricians', 'Plumbers and Pipefitters Local 597': 'City pipefitters', 'Ironworkers Local 1': 'City ironworkers', 'Operating Engineers Local 399': 'City building engineers',
     'Sprinkler Fitters Local 281': 'City sprinkler fitters', 'Operating Engineers Local 150': 'Bridge and heavy equipment operators', 'SEIU Local 73': 'City custodians and other staff', 'Roofers & Waterproofers Local 11 PAC': 'City roofers', 'Teamsters Local 700': 'City truck drivers',
     'Painters District Council #14 Political Action Fund': 'City painters', 'AFSCME Council 31 PAC': 'Library, health and office workers', 'SEIU Local 1': 'City boiler and maintenance workers', 'Teamsters Local 743': 'City nurses', 'Ironworkers Local 63': 'City ornamental ironworkers', 'Sheet Metal Workers Local 73': 'City sheet metal workers',
     'International Union of Elevator Constructors Local No 2 PAC': 'City elevator mechanics', 'Chicago Fire Fighters Union Local 2': 'Firefighters and paramedics', 'Illinois Nurses Association PAC': 'City nurses', 'Mid-America Carpenters Regional Council PAC': 'City carpenters', 'Local 134 State & Municipal PAC': 'City electricians'}
K = {'Pan-Oceanic Engineering Co': 'water mains and street work', 'Wight & Company': 'design and construction management', 'Illinois Hospital Association PAC': 'health department programs', 'Tropical Optical': 'a school health program', 'GSG Consultants': 'street and sewer engineering', 'Truck Tire Sales': 'water department supplies'}
L = {'Chicago Teachers Union PAC': 'the school budget', 'JMB Realty': '', 'Illinois Realtors PAC': 'housing costs and the real estate transfer tax', 'Chicago Federation of Labor PAC': 'the city budget and labor rules', 'Illinois Road Builders PAC': '', 'United Working Families PAC': '', 'The Astor Company': '',
     'SEIU Illinois Council PAC Fund': 'a child care ballot question', 'JDL Development': 'zoning and Foundry Park', 'Heidner Property Management Co.': '', 'Ramco Healthcare Holdings': '', 'Illinois Pipe Trades PAC': 'plumbing rules', "Chicago's First Lady Cruises": 'permits for a boat launch', 'National Association of Promotional Retailers': '',
     'Associated Beer Distributors of Illinois PAC': 'alcohol taxes', 'Boka Restaurant Group': 'zoning', 'Lakewest': '', 'North Union Venture': 'moving parking meters', 'Spothero': 'the parking tax', 'UTA II': 'TIF money', 'GNP Realty Partners': '', 'ME Wentworth': '', 'Chicago Stagehands Local 2 PAC': '', 'Superior Air-Ground Ambulance Service': '',
     'Illinois Bankers PAC': 'the employer tax and where the city banks', 'Division Street Merchants Association': 'street repairs and its special tax district', 'The Prime Group': 'landmarks and a property tax break on LaSalle Street', 'Golub & Company': 'zoning and TIF money', 'Chicago Voice and Data Authority': '', 'Toro Construction': 'a development agreement',
     'MPI Contracting': 'planning approvals', 'BNSF Railway Company': '', 'Building Owners & Managers Association of Chicago PAC': 'office buildings', 'Alston Chicago': '',
     'AFSCME Council 31 PAC': 'the city budget', 'SEIU Local 1': 'airport and rideshare rules', 'SEIU Local 73': '', 'IBEW Local 134': '', 'Ironworkers Local 63': '', 'Illinois Nurses Association PAC': 'nurse staffing', 'Mid-America Carpenters Regional Council PAC': 'TIF money for The 78',
     'Pan-Oceanic Engineering Co': 'its contracts', 'Wight & Company': 'its contracts', 'Illinois Hospital Association PAC': 'hospital funding', 'Tropical Optical': 'its contracts', 'Truck Tire Sales': ''}
def facts(ch, named):
    """{giver: [kinds, one line]}. Stops if a hand-written entry no longer matches the city's data."""
    m = ch['m']; out = {}; usd = lambda v: f'${v / 1e6:.1f} million'.replace('.0 ', ' ') if v >= 1e6 else f'${round(v, -3):,}'
    for g in {**U, **K, **L}:
        if g not in named: print('no longer a named giver:', g); continue
        r = m.get(g, {}); t, s = '', []
        if g in U: t += 'u'; s.append(f'Represents {U[g][0].lower() + U[g][1:]}.')
        if g in K:
            assert r['paid'][0] >= 20000 and r['contracts'], g
            t += 'k'; s.append(f"{usd(r['paid'][0])} from the city since 2023 for {K[g]}.")
        if g in L:
            y = r['lobby'][0]; assert y, g
            yr = y[0] if len(y) == 1 else f'{y[0]}–{y[-1][2:]}'; t += 'l'
            if t == 'l' or L[g] and not (L[g] == 'its contracts'): s.append((f'Lobbied on {L[g]}, {yr}.' if L[g] else f'Had a registered city lobbyist, {yr}.'))
        out[g] = [t, ' '.join(s)]
    miss = [g for g, r in m.items() if g in named and r.get('lobby') and g not in L] + [g for g, r in m.items() if g in named and r.get('contracts') and r.get('paid', [0])[0] >= 20000 and g not in K]
    if miss: print('new at City Hall, not on the page yet:', miss)
    return out
