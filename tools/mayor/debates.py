"""Debates and forums (owner, Dec. 26, 2026: what each person said, side by side). UP = what's coming, from each host's own page. PAST = what people said, from news reports; paraphrased, one short quote a story.
After a debate: move it from UP to PAST and add what each person said, by topic, in ballot order. Say who wasn't there. Never who "won".   Times are Chicago time (UTC-6 in winter)."""
SRC = {
 'jan14': ('North Branch Works', 'https://events.humanitix.com/a-mayoral-forum-on-the-future-of-urban-manufacturing'),
 'jan21': ('UChicago Institute of Politics', 'https://politics.uchicago.edu/events/speaker-series/25978'),
 'jan25': ('WTTW News', 'https://news.wttw.com/2026/12/17/wttw-news-host-chicago-mayoral-forum-featuring-all-candidates'),
 'jan28': ('WCPT and Columbia College Chicago', 'https://luma.com/s2w752qx'),
}
# id, day, start and end (24-hour Chicago time), time in words, short name, who's invited, place, how to watch, button
UP = [
 dict(id='jan14', day='2027-01-14', a='10:00', b='12:00', t='10 a.m. to noon', n='Manufacturing forum', who='Candidates not named yet', at='mHUB, 1623 W. Fulton St.', see='In person, with a ticket', go='Get tickets', cal='Mayoral forum on manufacturing'),
 dict(id='jan21', day='2027-01-21', a='18:00', b='19:30', t='6 to 7:30 p.m.', n='UChicago, WBEZ and Sun-Times debate', who='Five invited: Kelly, Giannoulias, Quigley, Johnson and Mendoza. The hosts picked them mostly by money raised.', at='International House, 1414 E. 59th St. Seats are full.', loc='International House, 1414 E. 59th St., Chicago', see='WBEZ 91.5 FM, or the Sun-Times on YouTube', go='See the event', cal='Chicago mayoral debate (WBEZ 91.5 FM and YouTube)'),
 dict(id='jan25', day='2027-01-25', a='20:00', b='22:00', t='8 to 10 p.m.', n='WTTW forum', who='Everyone on the ballot', at='WTTW’s studio', see='WTTW, wttw.com, YouTube or Facebook', go='See the event', cal='WTTW mayoral forum'),
 dict(id='jan28', day='2027-01-28', a='13:00', b='15:00', t='1 to 3 p.m.', n='WCPT and Columbia College forum', who='Candidates not named yet', at='Columbia College, 754 S. Wabash Ave.', see='Free with a sign-up, or WCPT 820 AM', go='Sign up', cal='WCPT and Columbia College mayoral forum'),
]
SHORTWHO = dict(jan14='', jan21='Five invited', jan25='All candidates', jan28='')
PAST = [dict(id='nov12', day='2026-11-12', n='Temple Sholom forum', src='forum',
  lede='Ten of the candidates met at Temple Sholom in Lake View. The Sun-Times reported what these nine said.',
  out='<span translate="no">Johnson</span> was at a town hall on the budget. <span translate="no">Giannoulias</span> wasn’t there either.',
  said=[('schools', 'Schools', 'm_school', [('quigley', 'Keep them open. “I want to fill the schools.”'), ('quinlan', 'Close schools with few students. Renovate or build others that also work like rec centers.'), ('carter', 'More school choice, with more public money for private schools.')]),
        ('police', 'Crime', 'm_police', [('kelly', 'Add 1,000 police officers.'), ('quinlan', 'There’s no simple fix, such as hiring more officers.')]),
        ('housing', 'Housing', 'build', [('quigley', 'Build 50,000 affordable homes in neighborhoods that need them.'), ('holberg', 'Build 100,000 homes.')]),
        ('taxes', 'City money', 'b_spend', [('quigley', 'Give the City Council its own budget office, like the one Congress has.'), ('ma', 'Start a basic income for the city.')]),
        ('', 'Antisemitism', 'b_people', [('mendoza', 'Redo the city’s report on it, which she called incomplete.')]),
        ('', 'Reasons to vote for them', 'm_vs', [('kelly', 'Years as a lobbyist taught him to bring sides together.'), ('brewer', 'Two mayors, Emanuel and Lightfoot, gave him city jobs.'), ('cardenas', 'He spent 20 years on the City Council.')])])]
