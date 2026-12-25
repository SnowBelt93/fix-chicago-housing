"""Who has to say yes to each promise in data.py. One rule for each kind of promise, the same for all 14 (owner, Dec. 25: "Can a mayor do that?"). It is about who decides, never about whether the idea is good.
  M  the mayor alone      how departments run: who works where, what gets signed, how fast permits move, plans, reviews and management savings with no amount
  C  the City Council     anything with new money or a savings amount to fit in a budget, a tax, a fee, borrowing, zoning, a city law, a new office, or a sale of city land (26 of 50 votes)
  S  Springfield          pensions, the income tax, TIF law, criminal law, state school money, and decisions that belong to the governor
  V  the voters           changes to the state constitution, after lawmakers pass them
  B  another board        the elected school board; the CTA board (the mayor picks three of seven members); the pension funds' boards
  G  no step named        a goal that doesn't say how, so there is nothing to sort
  -  not a promise        something already done, or a view on someone else's plan
One entry per line of data.py, in the same order; two letters when both have to agree. page.py stops if a line is missing. NOTE adds one plain fact, with its source."""
RULE = [('M', 'The mayor alone', 'How departments run: who works where, what gets signed, how fast permits move.', 'w_mayor'),
        ('C', 'City Council', 'New money, taxes, fees, zoning, city laws and sales of city land. It takes 26 of 50 votes.', 'w_council'),
        ('S', 'Springfield', 'Pensions, the income tax, TIF rules, criminal law and anything that’s the governor’s call.', 'w_state'),
        ('B', 'Another board', 'The elected school board, the pension funds, and the CTA board, where the mayor picks three of seven members.', 'w_board'),
        ('G', 'No step named', 'A goal that doesn’t say how, so we can’t sort it.', 'w_none')]
WHO = dict(M='Mayor alone', C='Council', S='Springfield', V='Voters', B='Another board', G='No step named')
P = {
 'housing': dict(kelly='C C', giannoulias='C C C', brewer='C M', wilson='C C', quigley='G C C', johnson='- - -', mendoza='M G', nee='M G', quinlan='G C', holberg='G M', ma='G', carter='C C', cardenas='C C'),
 'taxes': dict(kelly='C C', giannoulias='C SV M', brewer='G -', wilson='C C', quigley='C C', johnson='- C -', mendoza='C M C', nee='G -', quinlan='M C', pappas='S M', holberg='C C C', ma='C', carter='C C', cardenas='C M'),
 'pensions': dict(giannoulias='S S', wilson='SV S', quigley='C S', johnson='C -', mendoza='C S', nee='S', holberg='S B', carter='G', cardenas='C'),
 'police': dict(kelly='M M C', giannoulias='C M C', brewer='M', wilson='C M C', quigley='M M CS', johnson='- C -', mendoza='M M S', nee='-', quinlan='- M', holberg='M M', carter='G M S', cardenas='C C'),
 'care': dict(giannoulias='C M', brewer='M', wilson='C', quigley='C C C', johnson='- -', nee='M', quinlan='C', holberg='C', carter='C C', cardenas='C'),
 'cta': dict(kelly='M', giannoulias='M B', brewer='G', wilson='B', quigley='-', johnson='- - -', mendoza='M B B', holberg='B B M', cardenas='M'),
 'schools': dict(kelly='B', giannoulias='S B', brewer='B', wilson='B B B', quigley='B', johnson='- - -', mendoza='C S', nee='M', quinlan='B B', holberg='B B', ma='B', carter='S', cardenas='B G'),
 'immigration': dict(giannoulias='-', wilson='M', quigley='-', johnson='- -', mendoza='-', ma='-', carter='CS'),
 'jobs': dict(kelly='- M', giannoulias='C C', brewer='M G', wilson='C C', quigley='C', johnson='- -', mendoza='- C', quinlan='C', holberg='M G', ma='C', carter='C', cardenas='-'),
 'water': dict(wilson='C', giannoulias='M', johnson='- -', mendoza='C', holberg='C G', cardenas='C'),
}
SRC = {'curfew': ('CBS Chicago on the veto, July 2025', 'https://www.cbsnews.com/chicago/news/chicago-city-council-snap-curfew-ordinance-veto-override-attempt/'),
       'shot': ('Sun-Times, Nov. 18, 2026', 'https://chicago.suntimes.com/city-hall/2026/11/18/shotspotter-gunshot-detection-technology-council-mandate-mayor-brandon-johnson-police-crime'),
       'credit': ('WTTW, Nov. 25, 2026', 'https://news.wttw.com/2026/11/25/illinois-will-not-participate-federal-scholarship-tax-credit-program-pritzker-announces'),
       'flat': ('Ballotpedia on the 2020 vote', 'https://ballotpedia.org/Illinois_Allow_for_Graduated_Income_Tax_Amendment_(2020)'),
       'cta3': ('Metropolitan Planning Council', 'https://metroplanning.org/wp-content/uploads/2025/11/NITA-SB2111-Overview-1.pdf')}
CUR, SHOT, GATE = ('The Council passed one in 2025, the Mayor vetoed it, and the Council didn’t override him.', 'curfew'), ('In November the Council voted 43–7 to make City Hall sign a contract.', 'shot'), ('The mayor picks three of the CTA board’s seven members.', 'cta3')
NOTE = {('police', 'kelly', 2): CUR, ('police', 'giannoulias', 2): CUR, ('police', 'kelly', 1): SHOT, ('police', 'giannoulias', 1): SHOT, ('police', 'wilson', 1): SHOT, ('police', 'mendoza', 1): SHOT, ('police', 'carter', 1): SHOT,
        ('schools', 'mendoza', 1): ('The governor decides each year. He said no for 2027.', 'credit'), ('taxes', 'giannoulias', 1): ('Voters statewide would have to change the constitution. They turned down a broader change in 2020.', 'flat'),
        ('cta', 'giannoulias', 1): GATE, ('cta', 'wilson', 0): GATE, ('cta', 'mendoza', 1): GATE, ('cta', 'mendoza', 2): GATE, ('cta', 'holberg', 0): GATE, ('cta', 'holberg', 1): GATE}
