"""The polls (owner, Dec. 26, 2026: every poll in one place, who paid, how many were asked, the margin of error; no average).
Only polls that asked Chicago voters whom they'd pick, after people had said they were running. The others are listed in OLD, with why they aren't drawn.
r = first choice, r2 = second choice, un / un2 = not sure, rest = the ones the write-up lumps together, gone = people who aren't on the ballot, all in percent.
moe = the pollster's published margin for the voters shown, or None when it wasn't published. Oldest to newest, so add a new poll at the end; open=True marks the one the page opens on (the newest with a published margin of error); polls.js sorts the rows."""
SRC = {
 'norc4': ('NORC and the Mansueto Institute, Q4 2026', 'https://bpb-us-w2.wpmucdn.com/voices.uchicago.edu/dist/1/1010/files/2026/12/ChicagoSpeaks-Q4-2026-final.pdf'),
 'norc3': ('NORC and the Mansueto Institute, Q3 2026', 'https://bpb-us-w2.wpmucdn.com/voices.uchicago.edu/dist/1/1010/files/2026/10/ChicagoSpeaks_2025Q3.pdf'),
 'pcheck': ('PollCheck’s list of polls', 'https://www.pollcheck.com/mayors/chicago-2027/'),
 'expl': ('Chicago Explainer on the polls', 'https://chicagoexplainer.com/mayors/2027-election/polls'),
 'zorn': ('Eric Zorn, Dec. 22', 'https://ericzorn.substack.com/p/new-polling-results-in-the-mayors'),
 'm3rep': ('Capitol Fax on M3 Strategies', 'https://capitolfax.com/2024/08/20/ipi-commisioned-poll-has-more-bad-news-for-mayor-johnson'),
}
P = [
 dict(id='sep', tab='Sept. 13–23', by='NORC, a University of Chicago research group', paid='UChicago’s Mansueto Institute', asked='935 likely voters', when='Sept. 13–23, 2026', margin='About 4 points for all 1,108 adults asked. Not given for voters alone.', src='norc3', moe=None,
      r=dict(giannoulias=24.9, johnson=13.6, mendoza=9.5, wilson=6.0, quigley=3.6, pappas=3.3, holberg=1.7, cardenas=.5, brewer=.1), un=33.9, gone=2.9),
 dict(id='nov', open=True, tab='Nov. 18–30', by='NORC, a University of Chicago research group', paid='UChicago’s Mansueto Institute', asked='986 likely voters', when='Nov. 18–30, 2026', margin='About 4 points either way', src='norc4 pcheck', moe=4.29,
      r=dict(giannoulias=26.9, johnson=16.3, wilson=7.4, mendoza=7.1, quigley=4.1, pappas=3.2, carter=1.6, kelly=1.4, nee=1.4, cardenas=1.3, ma=.4, quinlan=.4, brewer=.1, holberg=.1), un=28.3, gone=.2,
      r2=dict(giannoulias=21.8, mendoza=17.1, pappas=9.8, wilson=7.3, johnson=5.4, quigley=4.8), un2=23.5, src2='norc4 expl'),
 dict(id='dec', tab='Dec. 10–14', by='M3 Strategies, a Republican polling firm', paid='Chicago Policy Center', asked='413 or 488 voters. Two write-ups disagree.', when='Dec. 10–14, 2026', margin='We couldn’t find it. It’s usually 4 to 5 points for a poll this size.', src='pcheck zorn m3rep', moe=None,
      r=dict(giannoulias=31.5, johnson=20.9, mendoza=10.3, quigley=5.9, wilson=4.2, kelly=3.0, carter=2.6, pappas=1.7), un=17.4, rest=2.3),
]
OLD = [('Aug. 2026', 'M3 Strategies asked 475 public employees, not voters across the city.'),
       ('June 2026', 'NORC asked 1,194 adults how they feel about the candidates, not whom they’d pick.'),
       ('April 2026', 'Suffolk University and the Tribune asked 500 adults the same kind of question.'),
       ('Sept. 2025', 'Victory Research asked 800 likely voters about two people only. Maria Pappas’s campaign paid for it.'),
       ('Feb. 2025', 'M3 Strategies asked 696 likely voters, before anyone had filed to run.')]
THEN = ('Polls this early can miss. At this point in the 2023 race, one had Brandon Johnson at 3%. He won.', 'zorn')
for p in P: assert 99.5 < sum(p['r'].values()) + p['un'] + p.get('gone', 0) + p.get('rest', 0) < 100.5, p['id']
