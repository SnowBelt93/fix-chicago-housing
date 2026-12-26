"""The race for mayor page's questions, and what the 14 would do about each, sorted into plain groups (owner, Dec. 25: "Where they're split is also too specific"; he picked people + groups + big questions together).
Rules: a group is an idea in plain words, close to how the candidates put it. A person can be in more than one. Every line in data.py is either in a group or listed under "other ideas", so nothing is left out
(page.py works that out). An idea only one person has goes under "other ideas", unless it is the direct opposite of a group. Most people first. Never a verdict.
A reference is "who:line" (a line in that issue in data.py), "who:issue:line" (a line filed under another issue) or "who:x" (X below: answers given to a direct question that data.py has no line for)."""
QS = [  # id, question, issues under it, picture
 ('budget', 'How would they fix the budget?', ['taxes', 'pensions']),
 ('safety', 'How would they make the city safer?', ['police', 'care']),
 ('homes', 'How would they get more homes built?', ['housing']),
 ('getting', 'What would they do about schools and the CTA?', ['schools', 'cta']),
 ('rest', 'What about jobs, immigration and the environment?', ['jobs', 'immigration', 'water'])]
TAB = dict(taxes='Taxes', pensions='Pensions', police='Police', care='Prevention and care', housing='Housing', schools='Schools', cta='CTA', jobs='Jobs', immigration='Immigration', water='Water and air')
X = {  # issue: who: (what they said, source key)
 'taxes': {'giannoulias': ('Called a tax on companies for each worker “job-killing.”', 'ag_st'), 'wilson': ('Have no tax on companies for each worker.', 'ww_b'), 'holberg': ('Opposes a tax on companies for each worker.', 'jh_r'),
           'johnson': ('Has campaigned for a 3% state tax on income above $1 million.', 'ag_st'), 'mendoza': ('Said a 3% state tax on income above $1 million would hurt working-class residents.', 'sm_m')},
 'police': {'holberg': ('Didn’t say when asked about bringing back ShotSpotter. Proposed other sensors on trains.', 'jh_c')}}
G = {  # issue: (one-line answer; {0} is how many are in the first group, and so on), [(group, who)]
 'taxes': ('{0} would cut costs or comb through the budget. {1} would hold or lower property taxes.', [
  ('Cut costs or comb through the budget', 'kelly:1 giannoulias:2 wilson:1 quigley:0 mendoza:1 nee:0 pappas:1 holberg:1 holberg:2 carter:1 cardenas:0'),
  ('Hold or lower property taxes', 'kelly:0 giannoulias:0 wilson:0 johnson:1 holberg:0 ma:0 carter:0'),
  ('Oppose higher taxes on large companies or high earners', 'kelly:jobs:0 giannoulias:x brewer:1 wilson:x mendoza:jobs:0 mendoza:x holberg:x cardenas:jobs:0'),
  ('Use or change special taxing districts (TIFs)', 'johnson:2 mendoza:2 quinlan:1 pappas:0 cardenas:1'),
  ('Tax large companies or high earners more', 'giannoulias:1 johnson:0 johnson:x'),
  ('Raise property taxes only as a last resort', 'mendoza:0 nee:1')]),
 'pensions': ('{0} would pay more than state law requires.', [
  ('Pay more than the law requires', 'giannoulias:1 quigley:0 johnson:0 johnson:1 mendoza:0 cardenas:0'),
  ('Work it out with the state or the unions', 'wilson:0 wilson:1 quigley:1 nee:0 holberg:0'),
  ('Combine the funds or offer buyouts', 'giannoulias:0 giannoulias:1 mendoza:1')]),
 'housing': ('{0} would speed up permits. {1} would allow more kinds of homes.', [
  ('Speed up permits and approvals', 'kelly:1 giannoulias:2 brewer:1 mendoza:0 nee:0 holberg:1 carter:1 cardenas:0'),
  ('Allow more kinds of homes', 'kelly:0 giannoulias:0 quigley:1 johnson:2 quinlan:1 cardenas:1'),
  ('Use empty lots and buildings', 'giannoulias:1 brewer:0 wilson:1 nee:1 carter:0'),
  ('Pay for or require affordable homes', 'wilson:0 quigley:2 johnson:0 johnson:1 ma:0'),
  ('Promise a number of homes', 'giannoulias:0 quigley:0 quinlan:0 holberg:0')]),
 'police': ('{0} would hire more officers. {1} would bring back gunshot sensors.', [
  ('Hire more officers', 'kelly:0 giannoulias:0 wilson:0 mendoza:0 cardenas:0'),
  ('Bring back gunshot sensors', 'kelly:1 giannoulias:1 wilson:1 mendoza:1 carter:1'),
  ('Reform the police or expand community policing', 'brewer:0 quigley:2 quinlan:1 holberg:0'),
  ('Move officers off desk work', 'quigley:0 johnson:1 mendoza:0'),
  ('Use cameras or other technology', 'quinlan:1 holberg:1 cardenas:1'),
  ('Use snap curfews', 'kelly:2 giannoulias:2'),
  ('Keep gunshot sensors off', 'johnson:0')]),
 'care': ('{0} would fund violence prevention. {1} would open clinics or expand treatment.', [
  ('Fund violence prevention', 'giannoulias:0 quigley:2 johnson:1 quinlan:0 holberg:0 cardenas:0'),
  ('Open clinics or expand treatment', 'wilson:0 quigley:0 johnson:0 quinlan:0 carter:0'),
  ('Send mental health crisis teams', 'giannoulias:1 quigley:1 johnson:0 holberg:0'),
  ('Offer jobs and programs for young people', 'brewer:0 holberg:0 carter:1'),
  ('Make programs show results', 'quigley:2 nee:0')]),
 'schools': ('They split on schools with few students. {1} would close or combine some, and {2} would keep them open.', [
  ('Offer career or trade training', 'brewer:0 wilson:2 quinlan:1 ma:0'),
  ('Close or combine schools with few students', 'wilson:0 quinlan:0'),
  ('Keep schools with few students open', 'quigley:0 johnson:0'),
  ('Let neighbors help decide their school’s future', 'giannoulias:1 holberg:1'),
  ('Raise academic standards', 'kelly:0 wilson:1'),
  ('Expand preschool or child care', 'giannoulias:0 cardenas:1'),
  ('Help families pay for private schools', 'mendoza:1 carter:0')]),
 'cta': ('{0} would put more police on trains. {2} would replace the fare gates.', [
  ('Put more police on trains', 'kelly:0 giannoulias:0 mendoza:0 cardenas:0'),
  ('Improve service', 'wilson:0 johnson:1 mendoza:2'),
  ('Replace the fare gates', 'giannoulias:1 mendoza:1 holberg:0'),
  ('Extend the Red Line', 'quigley:0 johnson:0'),
  ('Make trains cleaner', 'wilson:0 holberg:1'),
  ('Add bike lanes', 'johnson:2 holberg:2')]),
 'jobs': ('{0} would keep business taxes, fees and rules down. {1} would help smaller businesses compete.', [
  ('Keep business taxes, fees and rules down', 'kelly:0 wilson:0 mendoza:0 mendoza:1 holberg:0 carter:0 cardenas:0'),
  ('Help smaller businesses compete', 'kelly:1 giannoulias:1 brewer:1 mendoza:1 quinlan:0 holberg:1'),
  ('Recruit employers', 'brewer:0 mendoza:1 holberg:0'),
  ('Train workers', 'wilson:1 quigley:0'),
  ('Raise pay or paid leave', 'giannoulias:0 johnson:0 johnson:1')]),
 'immigration': ('{0} have backed limits on immigration agents or pushed back on them. {1} would end the city’s limits on helping them.', [
  ('Limit or push back on immigration agents', 'giannoulias:0 quigley:0 johnson:0 johnson:1 mendoza:0'),
  ('End the city’s limits on helping them', 'carter:0')]),
 'water': ('{0} would replace lead pipes.', [
  ('Replace lead pipes', 'wilson:0 mendoza:0 holberg:0'),
  ('Use more clean energy', 'johnson:1 holberg:1')])}
