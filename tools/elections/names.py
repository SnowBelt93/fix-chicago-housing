"""Who is on the Feb. 23, 2027 ballot besides the mayor, as printed on the Board of Elections' list of Dec. 22, 2026: names and status only, never the home addresses the list prints.
! = the board lists the filing as challenged. People the board lists as removed or withdrawn are left out. One line an office, in ballot order. The owner OK’d showing these names on Dec. 28, 2026."""
LIST_DATE = '2026-12-22'
CLERK = 'Anna M. Valencia'
TREAS = 'Melissa Conyears-Ervin; Bruce Leon'
W = '''1 Daniel La Spata; Laura Yepez; Bill Thanoukos
2 Brian Hopkins!; Richard Omoniyi-Shoyoola!
3 Pat Dowell; Raheem Uqdah
4 Lamont J. Robinson
5 Desmon C. Yancy; Ryan Greenlaw
6 Allyson Renee Scrutchens; William E. Hall!
7 Gregory I. Mitchell; Nathaniel A. Pendleton!; Samuel C. Sparks!; Cher Phillips!
8 Michelle A. Harris; Ruthie Moore; Brittney Bee Gault
9 Anthony A. Beale!; Kenny Williams
10 Peter Chico
11 Nicole Lee
12 Julia M. Ramirez; Claudia L. Zuno; Carlos Sanchez!
13 Al Cacciottolo
14 Jeylu B. Gutierrez; Raul Reyes
15 Raymond A. Lopez
16 Shenina Fletcher; Stephanie D. Coleman
17 David H. Moore; Timothy “Tim” Thomas, Jr.; Raynetta Greenleaf; James “Baldie” Steward!
18 Derrick G. Curtis; Joshua Barksdale; M. Artemiza “Tammy” Chavez!; Glenford Flowers Jr.!; Nicole Allison!
19 Erin Healy Ross; Jillian Robinson!; Bob Murphy
20 Jeanette B. Taylor; Andre Smith!; Jennifer O. Maddox; Jarquetta Egeston
21 Ronnie L. Mosley
22 Elianne “Ely” Bahena
23 Leonardo Rojas-Banda; Silvana Tabares
24 Monique L. Scott; Kiisha Smith!
25 Leonardo “Leo” Quintero; Aida Flores; Miguel Chacon; Byron Sigcho-Lopez; Nubia Batista Willman
26 Jessica “Jessie” Fuentes; Angee Gonzalez Rodriguez
27 Walter “Red” Burnett; Mary Eason!; Nate Cornell; Dan Olas
28 Jason C. Ervin
29 Chris Taliaferro; James Morgan!
30 Ruth Cruz; Juritzy “Judy” Velez
31 Felix Cardona Jr.; Alonso Zaragoza!
32 Scott Waguespack; Patrick Gilsenan
33 Rossana Rodríguez Sánchez; Maria Gordils; Michael Mogan!
34 Bill Conway; Nathan Bean!
35 Daniel Tobon; Anthony Joel Quezada; Omari Bektemba
36 Gilbert “Gil” Villegas
37 Emma M. Mitts; Carmelita P. Earls!; Howard Ray
38 Agnieszka Kozielska; Nicholas Sposato
39 Samantha “Sam” Nugent
40 Andre Vasquez
41 Anthony V. Napolitano
42 Brendan Reilly; Deborah Lane!
43 Timmy Knudsen
44 Bennett R. Lawson; Dennis “DJ” Doran; Kalen Luciano
45 James “Jim” Gardiner; S. Gronkiewicz-Doran; Leah Cunningham Pouw
46 Abdallah J. Alkodah; Angela Clay; Onita Patricias Ann Mack; Nicole A. Edelman
47 Matt Martin
48 Leni Manaa-Hoppenworth; Troy McMillan; Justin Carmien
49 Maria Hadden; William “Bill” Morton; Peter Normand; Dongbo Mark Su
50 Debra Silverstein'''
D = '''1 Adrienne Johnson; Sarah Kammerer; Paul Jacobs; Lesley Skousen
2 Ephraim Lee; Dartavous Dorsey; Alexander Perez; Coston Plummer; Sandie A. Norman
3 Kenya Franklin; Anthony Michael Williams; Craig T. Carrington
4 Brenda D. Waters; Gloria Jenkins; Lovie Bernard
5 Pauline W. Sylvain; Ponchita Moore
6 Brian K. Metcalf; Robert E. Pincham Jr.; Ciera Whitaker
7 Teresa R. Chandler; Joseph G. Williams; Dion McGill; Robert Walker; Patricia Williams
8 Mark Hamberlin; Jason Huff; Rosaura “Ro” Bocanegra
9 Maximilian Esterhammer-Fic; Evelyn Aguayo; Jennifer Alvares
10 Robbie Johnson; Alexia Luna; Ken Alvarado; Crystal Redditt; Manuel Andrés Beltrán; Kiisha Smith
11 Jocelyn A. Woodards; Bryan J. Ramson, Jr.; Alees Edwards
12 Guadalupe “Lupe” Puga; Rolando Cabrera; Andres Guzman
14 Christopher M. Laurent; Steve Jensen; Hector Villafuerte; Nia-Blessing S. Armstrong; David Canario; Siobhan Peterson-Quinn
15 Rebecca Cook; Arewa Najm Ekua; Deondre’ Rutues (Dr. Dre’); Oddis “OJ” Johnson
16 Colleen Murphy; Goran Davidovac; Amelia Kabat
17 Elizabeth “Beth” Rochford; Lisa Levy; Patrick “Paddy” Lindley; John Murphy; Christina Pilto
18 Karen Kane; Brad Kessler; Joe Vietri; Saleshea M. Peterson
19 Sam Schoenburg; Jennifer Schaffer; Ridge Knapp
20 Nassir Faulkner; Rebecca Kling; Eric Smith; Timothy Kennedy
22 Lee Bielecki; Paul Mulchrone; Douglas Crowley; Donald J. McAvoy III; Americia Huckabee; Andre Pate
24 Michael J. Harrington; Keola Jean-Joseph; Ishmael Rufus
25 Carlos J. Vasquez, Jr.; Gumersindo “David” Rivera; Angelica Green; Geary Yonker; Allyssa Bujdoso; Patrick J. Gibbons II'''
split = lambda t: {int(l.split(' ', 1)[0]): [[n.strip().rstrip('!'), int(n.strip().endswith('!'))] for n in l.split(' ', 1)[1].split(';')] for l in t.split('\n')}
W, D = split(W), split(D); CLERK, TREAS = [[[n.strip().rstrip('!'), int(n.strip().endswith('!'))] for n in x.split(';')] for x in (CLERK, TREAS)]
