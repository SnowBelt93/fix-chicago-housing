"""Who the 14 are and who backs them. Read Dec. 26, 2026.
Background: the same three lines for everyone (from, school, work), from their own site or a news profile. Left out for everyone: age, family, health, religion, where they live now.
Record: what they did in office or at work, for better or worse, and elections they ran in. A claim only their own site makes says so.
Backers: a campaign's own list of endorsements, or a news report. Never a donor (that's money), never a private person. "None found" means we looked on Dec. 26 and found none."""
SRC = {
 'about_jk': ('His campaign site', 'https://johnkellyforchi.com/about/'), 'about_ag': ('His campaign site', 'https://alexiforchi.com/about/'), 'about_mb': ('His campaign site', 'https://www.mattbrewer.com/about'),
 'about_mq': ('His campaign site', 'https://www.quigleyforchicago.com/about'), 'about_bj': ('His campaign site', 'https://www.brandonforchicago.com/about'), 'about_sm': ('Her campaign site', 'https://susanamendoza.com/bio/'),
 'about_ln': ('Her campaign site', 'https://www.lisaneeforchicago.com/about'), 'about_bq': ('His campaign site', 'https://www.quinlanforchicago.com/about'), 'about_zm': ('Her campaign site', 'https://zoemaformayor.com/meet-zoe'),
 'about_jh': ('His campaign site', 'https://www.joeforchicago.com/'), 'about_gc': ('His campaign site', 'https://cardenas4chicago.com/'), 'about_ww': ('His campaign site', 'https://williewilson2027.com/'), 'about_cw': ('Her campaign site', 'https://dannicformayor.com/'),
 'cpl': ('Chicago Public Library', 'https://www.chipublib.org/mayor-brandon-johnson-biography/'), 'sm_st': ('Sun-Times, 2018', 'https://chicago.suntimes.com/politics/susana-mendoza-illinois-comptroller-democratic-candidate-2018-general-election/'), 'sm_w': ('WTTW, Nov. 14, 2018', 'https://news.wttw.com/2018/11/14/state-comptroller-susana-mendoza-running-chicago-mayor'),
 'mp_c': ('Loyola University archive', 'https://citizennewspapergroup.com/news/2024/jun/11/treasurer-maria-pappas-featured-in-women-and-leadership-archives-at-loyola-university-chicago'), 'mp_cv': ('Her office’s résumé', 'https://cookcountytreasurer.com/treasurersresume.aspx'),
 'gc_k': ('Wikipedia', 'https://en.wikipedia.org/wiki/George_Cardenas'), 'mq_k': ('Wikipedia', 'https://en.wikipedia.org/wiki/Mike_Quigley'), 'mq_c': ('CBS Chicago', 'https://www.cbsnews.com/chicago/news/rep-mike-quigley-political-committee-mayoral-bid'),
 'bq_sl': ('Super Lawyers profile', 'https://www.superlawyers.com/articles/illinois/going-public'), 'bq_j': ('Sun-Times, Oct. 14, 2026', 'https://chicago.suntimes.com/elections/2026/10/14/william-quinlan-lawsuit-giannoulias-quigley-pappas-mayoral-ballot-challenge'),
 'e_ag': ('His campaign’s list', 'https://alexiforchi.com/endorsements'), 'e_cfl': ('ABC7, Dec. 2, 2026', 'https://abc7chicago.com/post/chicago-federation-labor-endorses-illinois-secretary-state-alexi-giannoulias-mayor/20111574/'), 'e_ald': ('WTTW, Aug. 2, 2026', 'https://news.wttw.com/2026/08/02/backed-trade-unions-alexi-giannoulias-launches-campaign-chicago-mayor'),
 'e_bj': ('His campaign’s list', 'https://brandonforchicago.com/endorsements'), 'e_fox': ('FOX 32, Dec. 2026', 'https://www.fox32chicago.com/news/johnson-giannoulias-compete-labor-support-chicago-mayors-race'),
 'e_sm': ('Tribune, June 3, 2026, on her site', 'https://susanamendoza.com/illinois-comptroller-susana-mendoza-announces-another-run-for-chicago-mayor/'), 'e_ls': ('CBS Chicago, Aug. 10, 2026', 'https://www.cbsnews.com/chicago/news/chicago-mayoral-candidate-liam-stanton-withdraws-endorses-alexi-giannoulias/'), 'e_bl': ('Block Club, June 27, 2026', 'https://blockclubchicago.org/2026/06/27/u-s-rep-mike-quigley-uses-state-of-uptown-theatre-as-metaphor-in-mayoral-campaign-kickoff/'),
}
# who: (one line for the list, [(from, source)], [(school, source)], [(work, oldest first, source)])
BG = {
 'kelly': ('Has lobbied in Chicago and Springfield for nearly 30 years', ('Chicago', 'about_jk'), ('Mount Carmel High School; Illinois Wesleyan University, political science', 'about_jk'),
  [('Worked for the state attorney general, then ran a winning campaign for county assessor in 1998.', 'about_jk'), ('Has run All-Circo, a lobbying firm, since then.', 'about_jk'), ('Co-founded a private security company.', 'about_jk')]),
 'giannoulias': ('State treasurer from 2007 to 2011', ('Chicago', 'about_ag'), ('Boston University, economics; Tulane University, law', 'about_ag'),
  [('Played professional basketball in Greece for two years.', 'about_ag'), ('Vice president of Broadway Bank in Chicago.', 'about_ag'), ('State treasurer from 2007 to 2011, then founded a company that invests in start-ups.', 'wttw about_ag'), ('Secretary of state since 2023.', 'wttw')]),
 'brewer': ('Ran the housing authority until this April', ('The South Side', 'about_mb'), ('Mount Carmel High School; Stanford University; Yale, law; Harvard, business', 'about_mb'),
  [('Worked in the music business in Beijing on a fellowship.', 'about_mb'), ('Partner at a law firm.', 'wttw'), ('Co-owns the Wiener’s Circle and a marijuana dispensary.', 'wttw')]),
 'wilson': ('This is his fourth run for mayor', ('Louisiana', 'about_ww'), ('Left school after seventh grade', 'about_ww'),
  [('Grew up a sharecropper’s son, in the cotton fields.', 'about_ww'), ('Owned McDonald’s restaurants and hosted a gospel show on TV.', 'about_ww'), ('Founded Omar Supplies, a medical supply company.', 'wttw')]),
 'quigley': ('Started out as an aide to a Lakeview alderperson', ('Has lived in Lakeview since 1982', 'mq_k'), ('Roosevelt University; University of Chicago, public policy; Loyola University, law', 'about_mq'),
  [('Aide to Ald. Bernard Hansen (44th) from 1983 to 1989.', 'mq_c'), ('Cook County commissioner for 11 years.', 'mq_c'), ('In Congress since 2009.', 'wttw')]),
 'johnson': ('Taught school and organized for the teachers union before politics', ('Elgin', 'cpl'), ('Aurora University, youth development and teaching', 'cpl'),
  [('Taught social studies at two Chicago public schools, starting in 2007.', 'cpl about_bj'), ('Organizer for the Chicago Teachers Union from 2011.', 'cpl'), ('Cook County commissioner from 2018 to 2023, then mayor.', 'cpl')]),
 'mendoza': ('This is her second run for mayor', ('Little Village, then Bolingbrook', 'sm_w'), ('Truman State University, business', 'sm_st'),
  [('State representative for six terms.', 'about_sm'), ('City clerk from 2011 to 2016.', 'sm_a'), ('State comptroller since 2016.', 'wttw')]),
 'nee': ('Reported unread heart tests at a veterans hospital', ('Humboldt Park', 'about_ln'), ('Loyola University Chicago; Northwestern University, business', 'about_ln'),
  [('Started as a nurse, then became a heart doctor.', 'about_ln'), ('Worked at the Hines VA hospital.', 'roster'), ('Now advises health care organizations.', 'about_ln')]),
 'quinlan': ('Was general counsel to Gov. Rod Blagojevich', ('Sauganash, on the Northwest Side', 'about_bq'), ('University of Illinois; Georgetown University, law', 'bq_sl'),
  [('General counsel to Gov. Rod Blagojevich for three years. Left after the governor’s arrest.', 'roster wttw'), ('Runs his own law firm.', 'bq_sl'), ('Election lawyer for Democrats, including Barack Obama’s 2012 campaign.', 'bq_j')]),
 'pappas': ('Trained as a psychologist and a lawyer', ('West Virginia', 'wttw'), ('West Liberty State; West Virginia University; Loyola University, doctorate in counseling and psychology; Chicago-Kent, law', 'mp_c'),
  [('Lawyer in private practice since 1982.', 'mp_cv'), ('Cook County commissioner from 1990 to 1998.', 'mp_cv'), ('County treasurer since 1998.', 'mp_cv')]),
 'holberg': ('Taught math on the West Side', ('Michigan', 'wttw'), ('University of Michigan', 'roster'),
  [('AmeriCorps member, then a math teacher on the West Side.', 'roster about_jh'), ('Started a financial advice company in 2015. A larger firm bought it.', 'roster'), ('Wrote a guide to personal finance.', 'roster')]),
 'ma': ('Came from China in 1994 to study at UIC', ('Shenyang, China', 'about_zm'), ('University of Illinois Chicago, sociology and business', 'about_zm nbc'),
  [('Worked for nonprofits, then in mortgage lending.', 'about_zm'), ('Has developed real estate since 2008, including an assisted-living building in Wisconsin.', 'about_zm'), ('Manages affordable apartments.', 'about_zm')]),
 'carter': ('Ran a personal training business', ('Chicago', 'wttw'), None,
  [('Fitness trainer who started her own personal training business.', 'roster wttw')]),
 'cardenas': ('Alderperson for the 12th Ward for nearly 20 years', ('Santiago Papasquiaro, Mexico, then Chicago from 1978', 'gc_k'), ('Lane Tech High School; Northeastern Illinois University', 'gc_k'),
  [('Served in the U.S. Navy.', 'about_gc'), ('Accountant, auditor and management consultant.', 'about_gc'), ('Alderperson from 2003 to 2022, then a commissioner on the county board that hears property tax appeals.', 'gc_k wttw')]),
}
REC = {
 'kelly': [('Negotiated the deal that brought Bally’s, the city’s first casino.', 'wttw'), ('Lobbied for the White Sox and the United Center.', 'roster'), ('Hasn’t held elected office, as far as we found.', '')],
 'giannoulias': [('Pushed a state law that protects public libraries from book bans, his campaign says.', 'about_ag'), ('Added appointments and moved more driver services online, his campaign says.', 'about_ag'), ('Lost the 2010 race for U.S. Senate.', 'wttw')],
 'brewer': [('On the Chicago Housing Authority’s board since 2013. Ran the agency from September 2025 until a new CEO took over in April 2026.', 'cha1'), ('Led the board when it voted 7–2 to hire that CEO over the Mayor’s objections.', 'cha3'), ('Hasn’t held elected office, as far as we found.', '')],
 'wilson': [('Ran for mayor in 2015, 2019 and 2023. In 2019 he finished fourth, with 10.6%.', 'roster'), ('Ran for president in 2016 and U.S. Senate in 2020.', 'wttw'), ('Hasn’t held elected office, as far as we found.', '')],
 'quigley': [('Top Democrat on the House panel that writes transportation and housing spending in 2023 and 2024. Announced $200 million for new CTA rail cars with Illinois’ senators.', 'cars'), ('Announced $210 million in federal money to fix freight and rail bottlenecks.', 'create')],
 'johnson': [('Got a $1.25 billion bond for housing and jobs passed.', 'bj'), ('Proposed a $300 million property tax increase for 2025. The Council voted it down 50–0, then passed his budget 27–23 without it.', 'x50 b25'), ('For 2026 the Council passed its own budget, without his tax on large companies. He let it become law.', 'b26')],
 'mendoza': [('The state’s unpaid bills fell from a high of $16.7 billion to about $2.9 billion by early 2022.', 'bill'), ('Her 2022 opponent said federal pandemic money did much of that.', 'bill2'), ('As city clerk, spread city sticker sales across the year.', 'sm_a'), ('Ran for mayor in 2019 and finished fifth, with about 9%.', 'roster')],
 'nee': [('Reported heart tests that no one had read at the Hines VA hospital, and testified to a U.S. Senate panel.', 'roster'), ('Hasn’t held elected office, as far as we found.', '')],
 'quinlan': [('Represented Pedro Martinez, the former schools CEO.', 'wttw'), ('Chairs the board of Lawrence Hall, which serves children who have been through trauma.', 'nbc'), ('Sued to make three rivals choose between two offices. A judge threw it out in October.', 'bq_j'), ('Hasn’t held elected office, as far as we found.', '')],
 'pappas': [('Put property tax payments online in 2001.', 'mp_w'), ('Publishes studies on who pays property taxes and where the money goes.', 'mp_s'), ('In spring 2026, $186 million in refunds was held up. The county blamed a contractor’s computer system, and the contractor blamed missing county data. Refunds started going out in May.', 'mp_r mp_r2')],
 'holberg': [('His students gained three years of learning in one, his campaign says.', 'about_jh'), ('Hasn’t held elected office, as far as we found.', '')],
 'ma': [('Chairs the Cook County Green Party.', 'roster'), ('Hasn’t held elected office, as far as we found.', '')],
 'carter': [('Co-founded Chicago Flips Red and testified in Congress against the city’s immigration law.', 'roster'), ('Hasn’t held elected office, as far as we found.', '')],
 'cardenas': [('Chaired the Council’s environment committee.', 'wttw'), ('Voted for a $94 million property tax increase in 2020. It passed 28–22.', 'gc_v'), ('Abstained when the Council leased out the parking meters under Mayor Daley.', 'roster')],
}
# who: [(kind, source, [names])]. ald = Chicago alderpeople as (name, ward). Read Dec. 26, 2026.
BACK = {
 'giannoulias': [('ald', 'e_ald', [('Brian Hopkins', 2), ('Michelle Harris', 8), ('Emma Mitts', 37)]),
  ('Unions', 'e_ag e_cfl', ['Chicago Federation of Labor', 'Boilermakers Local 1', 'Bricklayers Local 21', 'Chicago Laborers’ District Council', 'Heat and Frost Insulators Local 17', 'IATSE Local 2', 'IBEW Local 9', 'IBEW Local 21', 'IBEW Local 134', 'Ironworkers District Council', 'Ironworkers Local 1', 'Ironworkers Local 63', 'International Association of Machinists', 'Mid-America Carpenters Regional Council', 'Operating Engineers Local 150', 'Painters District Council 14', 'Painters District Council 30', 'Pipefitters Local 597', 'Plasterers and Cement Masons Local 502', 'Plumbers Local 130', 'Roofers Local 11', 'SEIU Local 1', 'SEIU Local 73', 'Sheet Metal Workers Local 73', 'Sprinkler Fitters Local 281', 'Teamsters Joint Council 25', 'Teamsters Local 700', 'Teamsters Local 705', 'Teamsters Local 916', 'UFCW Local 881', 'UFCW Local 1546', 'Unite Here Local 1', 'United Steelworkers', 'United Steelworkers District 7', 'United Steelworkers Local 17']),
  ('Others', 'e_ls', ['Liam Stanton (left the race in August)'])],
 'quigley': [('ald', 'e_bl', [('Bennett Lawson', 44)])],
 'johnson': [('ald', 'e_bj', [('Lamont Robinson', 4), ('William Hall', 6), ('Jeanette Taylor', 20), ('Byron Sigcho-Lopez', 25), ('Jessie Fuentes', 26), ('Walter “Red” Burnett', 27), ('Jason Ervin', 28), ('Chris Taliaferro', 29), ('Rossana Rodríguez Sánchez', 33), ('Anthony Quezada', 35), ('Angela Clay', 46)]),
  ('Unions', 'e_bj e_fox', ['Chicago Teachers Union', 'Illinois Federation of Teachers', 'Cook County College Teachers Union', 'North Suburban Teachers Union', 'West Suburban Teachers Union', 'American Federation of Government Employees', 'American Postal Workers Union (Chicago)', 'Teamsters Local 743', 'United Electrical Workers (Western Region)', 'Workers United (Chicago and Midwest)']),
  ('Groups', 'e_bj', ['Working Families Party', 'United Working Families', 'United Working Families (50th Ward)', '33rd Ward Working Families', 'United Neighbors of the 35th Ward', 'The People’s Lobby', 'Hana Action']),
  ('Members of Congress', 'e_bj', ['Danny Davis', 'LaShawn Ford (starts in January)', 'Delia Ramirez', 'Ayanna Pressley (Massachusetts)']),
  ('State lawmakers', 'e_bj', ['Miguel Alvelo-Rivera (starts in January)', 'Kim DuBuclet', 'Graciela Guzmán', 'Sonya Harper', 'Lilian Jiménez', 'Camille Lilly', 'Omar Williams']),
  ('County and city officials', 'e_bj', ['Bill Lowry', 'Stanley Moore', 'Tara Stamps', 'Jessica Vásquez', 'Larry Rogers Jr. (Board of Review)', 'Kari Steele (water district)', 'Melissa Conyears-Ervin (city treasurer)']),
  ('Mayors elsewhere', 'e_bj', ['Andre Dickens (Atlanta)', 'Ras Baraka (Newark)', 'Van Johnson (Savannah)', 'Barbara Lee (Oakland)', 'Quinton Lucas (Kansas City)', 'Steven Reed (Montgomery)', 'Mondale Robinson (Enfield, N.C.)', 'Brandon Scott (Baltimore)', 'Randall Woodfin (Birmingham)']),
  ('Former members of Congress', 'e_bj', ['Jamaal Bowman (New York)', 'Carol Moseley Braun'])],
 'mendoza': [('ald', 'e_sm', [('Raymond Lopez', 15), ('Silvana Tabares', 23)])],
}

# People running as write-ins: their names aren't printed. Listed when their own site, their campaign or a news report says they're running as one, in ABC order, all four the same way (name and campaign site, nothing else).
# Only the elections board can say whose write-in votes count, and its lists of Dec. 17 and Dec. 22 leave the write-in line blank: when it posts who filed, keep only those people and say so.
WI_CHECKED = 'Dec. 29, 2026'
WI = [('Ehab Allababidi', 'https://ehabformayor.com/'), ('John Kitover', 'https://chicagomayorvote.com/'), ('Johnny Logalbo', 'https://logalboformayor.com/'), ('Jessica “Jesse” Maronto', 'https://marontoforchicago.com/')]
