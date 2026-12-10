# -*- coding: utf-8 -*-
"""03 - CIVICS."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import *

OUT = os.path.join(HERE, "pdf")
S = "civics"


def main():
    os.makedirs(OUT, exist_ok=True)
    pdf = make_pdf("Civics", "High-priority questions by marks")
    cover(pdf, S, "CIVICS\nPOLITICAL SCIENCE", "Eleven essays that cover almost every ten-mark question the paper can ask, then the five-mark and two-mark layers.",
          ["Eleven 10-mark essays in the 40-line structure, with article numbers",
           "Eight 5-mark answers",
           "Thirty 2-mark questions, mostly definitions and article numbers",
           "Difficult words explained at the end of each section"],
          ["Constitution and Preamble (10M)", "Fundamental Rights (10M)",
           "Directive Principles (10M)", "President and Prime Minister (10M)",
           "Parliament (10M)", "Supreme Court (10M)",
           "Centre-State relations (10M)", "Local government (10M)",
           "Telangana movement and the 2014 Act (10M)", "Terrorism (10M)",
           "Five-mark answers", "Two-mark questions"])

    subject_page(pdf, S, "01", "THE CONSTITUTION AND THE PREAMBLE",
                 "The safest essay in the paper: it can be asked as salient features, as the Preamble, or as the sources of the Constitution.")

    question(pdf, "1", "10", "Explain the salient features of the Indian Constitution.", S)
    para(pdf, "**Introduction.** The Constitution of India was adopted by the Constituent Assembly on 26 November 1949 and came into force on 26 January 1950. "
              "It is the longest written constitution in the world, and it created a sovereign, socialist, secular, democratic republic with a parliamentary system.")
    para(pdf, "**1. The longest and most detailed constitution.** It originally contained 395 articles, 22 parts and 8 schedules; after amendments it has over 470 articles, "
              "25 parts and 12 schedules. The detail is deliberate: it was written for a country of great diversity, after a partition that had shown how fragile unity can be.")
    para(pdf, "**2. Drawn from many sources.** The parliamentary system from Britain, fundamental rights and judicial review from the United States, directive principles from Ireland, "
              "emergency provisions from the Weimar Constitution of Germany, and the concurrent list and freedom of trade from Australia. It is a borrowed but not an imitative document.")
    para(pdf, "**3. Parliamentary system of government.** The real executive is the Council of Ministers, responsible to the Lok Sabha. The President is the constitutional head who acts on advice. "
              "The government survives only while it holds the confidence of the House.")
    para(pdf, "**4. Federal structure with a strong centre.** Powers are divided between the Union and the states by the three lists of the Seventh Schedule, but the Union List is the largest, "
              "residuary powers rest with the Centre, and during an emergency the Constitution becomes effectively unitary.")
    para(pdf, "**5. Fundamental Rights and Directive Principles.** Part III guarantees six fundamental rights that can be enforced in the courts. Part IV lays down directive principles of policy "
              "that are not enforceable but are fundamental in governance. Together they are the conscience of the Constitution.")
    para(pdf, "**6. Other features.** Single citizenship, an independent judiciary with the power of judicial review, universal adult franchise, a secular state that has no official religion, "
              "an independent Election Commission, and a balance of rigidity and flexibility - some articles can be amended by a simple majority, others need a special majority and "
              "ratification by half the states under Article 368.")
    para(pdf, "**Conclusion.** The Constitution is not merely a legal document but a social charter, designed to turn a hierarchical society into a democratic one. "
              "Its flexibility has let it survive seventy-five years of change; its basic structure has kept it from being emptied.")
    trick(pdf, "**LBPRPFF** - Longest, Borrowed, Parliamentary, Republic-federal, Part III and IV, Fundamental duties, Flexible and rigid. "
               "Say it as **Let's Be Proud, Read Properly For Freedom**.")

    question(pdf, "2", "10", "Explain the Preamble to the Indian Constitution and its significance.", S)
    para(pdf, "**Introduction.** The Preamble is the introduction to the Constitution. It declares the source of authority, the nature of the state and the objectives the Constitution seeks.")
    para(pdf, "**The text, in parts.** We, the people of India, having solemnly resolved to constitute India into a Sovereign Socialist Secular Democratic Republic and to secure to all its citizens: "
              "Justice - social, economic and political; Liberty of thought, expression, belief, faith and worship; Equality of status and of opportunity; and to promote among them all "
              "Fraternity, assuring the dignity of the individual and the unity and integrity of the Nation.")
    para(pdf, "**1. Source of authority.** The words We, the people of India establish that sovereignty belongs to the people, not to Parliament, not to any prince, not to any deity.")
    para(pdf, "**2. Nature of the state.** Sovereign means free from external control. Socialist, added by the 42nd Amendment in 1976, means a commitment to a mixed economy with social justice. "
              "Secular means no state religion and equal respect for all faiths. Democratic means government by the will of the people. Republic means an elected head, not a hereditary one.")
    para(pdf, "**3. The four objectives.** Justice, liberty, equality and fraternity. They are listed in that order deliberately: liberty without equality produces privilege, "
              "and equality without liberty produces tyranny, so fraternity is needed to hold the two together.")
    para(pdf, "**4. Its legal status.** In Berubari Union (1960) the Supreme Court held that the Preamble is not a part of the Constitution and cannot by itself confer rights. "
              "In Kesavananda Bharati (1973) the Court reversed itself and held that the Preamble is a part of the Constitution and can be used to interpret its provisions.")
    para(pdf, "**5. Amendability.** The Preamble can be amended, but not so as to destroy its basic features. It has been amended once, by the 42nd Amendment of 1976, "
              "which added the words socialist, secular and integrity.")
    para(pdf, "**Conclusion.** The Preamble is the identity card of the Constitution: it tells us whose document it is, what kind of state it creates, and what it promises every citizen.")
    trick(pdf, "Preamble keywords: **S-S-S-D-R** - Sovereign, Socialist, Secular, Democratic, Republic. "
               "Objectives: **J-L-E-F** - Justice, Liberty, Equality, Fraternity. Two judgments: **Berubari 1960** (not a part) and **Kesavananda 1973** (is a part).")

    subject_page(pdf, S, "02", "RIGHTS AND PRINCIPLES",
                 "Fundamental Rights and Directive Principles are the two essays a Civics paper finds hardest to avoid.")

    question(pdf, "3", "10", "Explain the Fundamental Rights guaranteed by the Indian Constitution.", S)
    para(pdf, "**Introduction.** Fundamental Rights are contained in Part III, Articles 12 to 35. They are called fundamental because they are essential for the development of the personality "
              "and because they are enforceable in the courts, unlike ordinary legal rights.")
    para(pdf, "**1. Right to Equality, Articles 14 to 18.** Equality before the law and equal protection of the laws; no discrimination on grounds of religion, race, caste, sex or place of birth; "
              "equality of opportunity in public employment; abolition of untouchability; and abolition of titles.")
    para(pdf, "**2. Right to Freedom, Articles 19 to 22.** Six freedoms of speech and expression, assembly, association, movement, residence and profession, each subject to reasonable restrictions. "
              "Protection of life and personal liberty, protection in respect of arrest, and the right to education. Article 21 has become the source of the right to a clean environment, "
              "the right to health and the right to privacy.")
    para(pdf, "**3. Right against Exploitation, Articles 23 and 24.** Prohibition of trafficking in human beings and forced labour, and prohibition of employment of children below fourteen in factories and mines.")
    para(pdf, "**4. Right to Freedom of Religion, Articles 25 to 28.** Freedom of conscience and the freedom to profess, practise and propagate religion, with the state free to regulate secular matters "
              "and to make laws for social reform.")
    para(pdf, "**5. Cultural and Educational Rights, Articles 29 and 30.** Protection of the interests of minorities, including the right of a minority to establish and administer educational institutions of its choice.")
    para(pdf, "**6. Right to Constitutional Remedies, Article 32.** Dr Ambedkar called it the heart and soul of the Constitution. A citizen may move the Supreme Court directly for a writ - "
              "habeas corpus, mandamus, prohibition, certiorari or quo warranto. The High Courts have a similar power under Article 226.")
    para(pdf, "**Limits.** Rights are not absolute; reasonable restrictions are allowed. Article 20, protection in respect of conviction, and Article 21 cannot be suspended even during an emergency, "
              "after the 44th Amendment of 1978. The right to property was removed from Part III by the same amendment and became a legal right under Article 300A.")
    para(pdf, "**Conclusion.** Fundamental Rights are the fence between the citizen and the state. They are justiciable, they are mostly negative in form - telling the state what it may not do - "
              "and they are the reason an Indian can criticise his own government without fear.")
    trick(pdf, "**EFX-R-CE**: Equality 14-18, Freedom 19-22, against Exploitation 23-24, Religion 25-28, Culture 29-30, Enforcement 32. "
               "Two survivors of emergency: **Articles 20 and 21**. Property has moved to **Article 300A**.")

    question(pdf, "4", "10", "Explain the Directive Principles of State Policy and their importance.", S)
    para(pdf, "**Introduction.** Part IV of the Constitution, Articles 36 to 51, contains the Directive Principles of State Policy. They are instructions to the state about the goals it should pursue. "
              "Article 37 says they are not enforceable in any court, but are nevertheless fundamental in the governance of the country.")
    para(pdf, "**1. Socialist principles.** Articles 38 to 39 direct the state to promote the welfare of the people, to secure adequate means of livelihood, to distribute material resources for the common good, "
              "to prevent concentration of wealth, to secure equal pay for equal work, and to protect the health of workers and children. Article 39A directs free legal aid. "
              "Articles 41 to 43 direct the right to work, to education, to public assistance, and fair wages. Article 46 promotes the interests of the scheduled castes and tribes.")
    para(pdf, "**2. Gandhian principles.** Article 40 directs the organisation of village panchayats. Article 43 directs the promotion of cottage industries. Article 44 is the uniform civil code. "
              "Article 45 directs early childhood care and education. Article 47 directs the prohibition of intoxicating drinks and the improvement of public health. "
              "Article 48 directs the protection of cows and the improvement of agriculture.")
    para(pdf, "**3. Liberal principles.** Article 44, the uniform civil code, is also liberal in character. Article 48A directs the protection of the environment, forests and wildlife. "
              "Article 49 protects monuments and places of national importance. Article 50 separates the judiciary from the executive. Article 51 directs international peace and respect for treaties.")
    para(pdf, "**4. Importance.** The Directive Principles are a programme for social and economic democracy. They have guided legislation on land reform, minimum wages, bonded labour, "
              "child labour, panchayati raj and the environment. Courts use them to interpret fundamental rights, and a law made to implement them cannot be struck down merely because it violates "
              "the right to trade under Article 19(1)(g).")
    para(pdf, "**5. Criticism.** They have been called a cheque payable at the bank of the future, because they are not enforceable. Some critics say they create confusion between rights and goals. "
              "The answer is that a constitution must contain both the law that is and the society that ought to be.")
    para(pdf, "**6. Fundamental rights and directive principles.** The two are complementary, not opposed. The Supreme Court has held that the balance between them is part of the basic structure, "
              "and that neither can be used to destroy the other.")
    para(pdf, "**Conclusion.** Fundamental Rights protect the citizen from the state; Directive Principles press the state to serve the citizen. One is a shield, the other a compass.")
    trick(pdf, "**S-G-L** buckets: Socialist 38-39, 41-43, 46; Gandhian 40, 43-45, 47, 48; Liberal 44, 48A, 49-51. Span **Articles 36 to 51**. "
               "One line to keep: non-justiciable, but fundamental in governance.")

    subject_page(pdf, S, "03", "THE EXECUTIVE AND THE LEGISLATURE",
                 "President, Prime Minister and Parliament - the three essays that fill the middle of the paper.")

    question(pdf, "5", "10", "Explain the powers and functions of the President of India.", S)
    para(pdf, "**Introduction.** The President is the constitutional head of the Indian Union, the first citizen, and the supreme commander of the armed forces. "
              "He is elected indirectly by an electoral college under Article 54 and holds office for five years. He acts on the advice of the Council of Ministers, which is binding after the 42nd Amendment.")
    para(pdf, "**1. Executive powers.** All executive action of the Union is taken in his name. He appoints the Prime Minister, and on the Prime Minister's advice the other ministers, "
              "the governors, the Attorney General, the Comptroller and Auditor General, the Chief Election Commissioner and the judges of the Supreme Court and High Courts.")
    para(pdf, "**2. Legislative powers.** He summons and prorogues both Houses and dissolves the Lok Sabha. He nominates twelve members to the Rajya Sabha and, under the original scheme, two Anglo-Indians to the Lok Sabha. "
              "Every bill needs his assent; he may withhold assent to an ordinary bill, and he may return a non-money bill for reconsideration. He may promulgate ordinances under Article 123 when Parliament is not in session.")
    para(pdf, "**3. Financial powers.** A money bill can be introduced only on his recommendation. He causes the annual budget to be laid before Parliament and constitutes the Finance Commission every five years under Article 280.")
    para(pdf, "**4. Judicial powers.** He appoints the judges and can grant pardon, reprieve, respite or remission. Under Article 72 he may pardon a death sentence, and he may remit sentences on grounds of mercy.")
    para(pdf, "**5. Emergency powers.** National emergency under Article 352, President's rule in a state under Article 356, and financial emergency under Article 360. He can declare an emergency only on the written advice of the Cabinet.")
    para(pdf, "**6. Discretionary powers.** He may appoint a Prime Minister when no party has a clear majority, dismiss a government that has lost the majority in the House, and refuse a dissolution in exceptional cases. "
              "The office is largely ceremonial, but in a hung Parliament it becomes the hinge of the Constitution.")
    para(pdf, "**Conclusion.** The President is a symbol of the unity of the nation and the guardian of the Constitution. He reigns, and the Council of Ministers rules - until the rules themselves break down, "
              "and then the President's judgment matters enormously.")
    trick(pdf, "Five powers: **E-L-F-J-E** - Executive, Legislative, Financial, Judicial, Emergency, plus Discretion. "
               "Articles to carry: **54** election, **72** pardon, **123** ordinance, **352/356/360** emergencies.")

    question(pdf, "6", "10", "Describe the composition and powers of the Indian Parliament.", S)
    para(pdf, "**Introduction.** Parliament is the supreme legislative organ of the Union. Under Article 79 it consists of the President, the Rajya Sabha and the Lok Sabha. "
              "It makes laws, controls the executive, passes the budget and amends the Constitution.")
    para(pdf, "**1. Composition.** The Lok Sabha has a maximum of 552 members, at present 543, directly elected by adult franchise for five years. The Rajya Sabha has a maximum of 250 members, "
              "at present 245, elected indirectly by the elected members of the state legislative assemblies, with twelve nominated by the President. The Rajya Sabha is a permanent house, "
              "one third retiring every two years. The Speaker presides over the Lok Sabha, the Vice-President over the Rajya Sabha.")
    para(pdf, "**2. Legislative powers.** Parliament legislates on the Union List and, with the states, on the Concurrent List. Under Article 249 it can legislate on a state subject if the Rajya Sabha so resolves. "
              "Under Article 368 it can amend the Constitution.")
    para(pdf, "**3. Financial powers.** No tax can be levied and no money spent without Parliament's approval. The budget is laid before both Houses. A money bill under Article 110 can be introduced only in the Lok Sabha, "
              "and the Rajya Sabha may only recommend changes within fourteen days. Parliament controls the Consolidated Fund and the Contingency Fund of India.")
    para(pdf, "**4. Control of the executive.** The Council of Ministers is collectively responsible to the Lok Sabha. Parliament uses question hour, adjournment motions, calling attention, "
              "no-confidence motions and censure motions. A no-confidence motion can be moved only in the Lok Sabha.")
    para(pdf, "**5. Judicial and electoral powers.** Parliament can impeach the President, the Vice-President and the judges of the Supreme Court and High Courts. It decides questions of privilege, "
              "and it takes part in the election of the President and the Vice-President.")
    para(pdf, "**6. Other powers.** It can admit new states, alter boundaries, create or abolish legislative councils, and approve a proclamation of emergency. It also has the power to punish for contempt of itself.")
    table(pdf, ["Basis", "Lok Sabha", "Rajya Sabha"],
          [["Maximum strength", "552 (543 at present)", "250 (245 at present)"],
           ["Election", "Direct, adult franchise", "Indirect, by MLAs; 12 nominated"],
           ["Term", "Five years, can be dissolved", "Permanent; one third retires every two years"],
           ["Money bill", "Only here", "May only recommend within 14 days"],
           ["No-confidence motion", "Only here", "Cannot be moved"]],
          [38, 70, 72])
    para(pdf, "**Conclusion.** Parliament is the heart of Indian democracy: it represents the people, controls the executive and protects the Constitution. "
              "The Lok Sabha is more powerful in money and confidence, the Rajya Sabha gives continuity and a voice to the states.")
    trick(pdf, "Six heads: **Composition - Law - Money - Executive control - Judicial and electoral - Constitution.** "
               "**C-L-M-E-J-C** - Come, Let's Make Every Judge Care. Numbers: **552 and 250**.")

    subject_page(pdf, S, "04", "JUDICIARY, FEDERALISM AND LOCAL GOVERNMENT",
                 "Three essays in one section: the courts, the Centre-state balance, and the village.")

    question(pdf, "7", "10", "Explain the composition and jurisdiction of the Supreme Court of India.", S)
    para(pdf, "**Introduction.** The Supreme Court is the highest court of appeal and the guardian of the Constitution. It was established on 28 January 1950 under Article 124.")
    para(pdf, "**1. Composition.** The Chief Justice of India and, at present, thirty-three other judges. They are appointed by the President after consultation with the Chief Justice and senior judges. "
              "A judge must have been a High Court judge for five years, or an advocate of a High Court for ten years, or a distinguished jurist. A judge retires at sixty-five.")
    para(pdf, "**2. Independence.** A judge can be removed only for proved misbehaviour or incapacity, by impeachment under Article 124(4), passed by a special majority in both Houses. "
              "Salaries are charged on the Consolidated Fund and cannot be reduced during tenure; a retired Supreme Court judge cannot practise in any court.")
    para(pdf, "**3. Original jurisdiction.** Under Article 131 it decides disputes between the Union and a state or between two states. Under Article 32 it enforces fundamental rights directly by issuing writs. "
              "Under Article 143 it gives advisory opinions on questions referred by the President.")
    para(pdf, "**4. Appellate jurisdiction.** Constitutional appeals under Article 132, civil appeals under Article 133 and criminal appeals under Article 134 from the High Courts. "
              "Article 136, the special leave petition, gives the widest power: leave to appeal against any judgment of any court or tribunal.")
    para(pdf, "**5. Judicial review and public interest litigation.** The Court can declare a law or an executive act unconstitutional under Articles 13, 32 and 226, provided it does not violate the basic structure. "
              "Public interest litigation, from the 1980s, allows any citizen to approach the Court on behalf of the poor or on a public issue. Article 141 makes the Court's law binding on all courts.")
    para(pdf, "**6. Criticism.** Delays and a crowded docket, the absence of a statutory basis for the collegium, and occasional accusations of judicial overreach. "
              "The National Judicial Appointments Commission was struck down in 2015. Yet the Court remains the guarantor of rights and federalism.")
    para(pdf, "**Conclusion.** The Supreme Court is the sentinel on the qui vive. Without an independent and active Supreme Court, neither fundamental rights nor the federal balance would survive.")
    trick(pdf, "**C-I-O-A-J-C**: Composition, Independence, Original, Appellate, Judicial review, Criticism. "
               "Articles: **124** establishment, **131** centre-state, **32** writs, **136** SLP, **141** binding, **143** advisory.")

    question(pdf, "8", "10", "Explain the Centre-State relations in India.", S)
    para(pdf, "**Introduction.** India is a federal state with a strong centre. Articles 245 to 263 divide powers between the Union and the states, and the relations between them are legislative, administrative and financial.")
    para(pdf, "**1. Legislative relations.** The Seventh Schedule contains three lists: the Union List with 97 subjects, the State List with 66 subjects, and the Concurrent List with 47 subjects. "
              "On the Concurrent List both may legislate, but in a conflict the central law prevails under Article 254, unless the state law has received the President's assent.")
    para(pdf, "**2. Parliament's power over the state list.** Under Article 249 Parliament may legislate on a state subject if the Rajya Sabha resolves by a two-thirds majority. "
              "Under Article 250 during a national emergency, under Article 252 by the request of two or more states, and under Article 253 to implement international treaties.")
    para(pdf, "**3. Administrative relations.** Under Article 256 a state must exercise its executive power in compliance with central laws, and under Article 257 it must not impede the Union's executive power. "
              "The Governor, appointed by the President, is the link. Under Article 355 the Union must protect every state, and under Article 356 it may take over a state when constitutional machinery fails.")
    para(pdf, "**4. Financial relations.** The Union levies income tax, customs and excise; the states levy land revenue and sales tax; the Finance Commission under Article 280 recommends the share of central taxes. "
              "The fourteenth Finance Commission raised the states' share to 42 per cent. The GST Council under Article 279A is a joint body for indirect taxes.")
    para(pdf, "**5. Tensions.** States complain of fiscal imbalance, of centrally sponsored schemes that reduce their discretion, and of the misuse of Article 356 before the S.R. Bommai judgment of 1994 made it reviewable. "
              "Water disputes such as the Krishna and Cauvery disputes, and disputes over the Governor's discretion, recur. Under Article 131 a state may sue the Union in the Supreme Court.")
    para(pdf, "**6. Reform.** The Sarkaria Commission of 1983 and the Punchhi Commission of 2007 recommended consultation with states, restraint in using Article 356, and a larger share of taxes. "
              "NITI Aayog's Governing Council and the GST Council have institutionalised cooperative federalism; competitive federalism now makes states rivals for investment as well as partners.")
    para(pdf, "**Conclusion.** Indian federalism is cooperative and bargaining rather than rigidly divided. The Centre is strong, but the states are not weak. The aim must be unity in diversity - one nation, many units.")
    trick(pdf, "Three buckets: **L-A-F** - Legislative, Administrative, Financial. "
               "Memory line: lists decide the law, Articles 256 and 257 decide the order, Article 280 decides the money. Lists: **97 / 66 / 47**.")

    question(pdf, "9", "10", "Explain local government in India with reference to the 73rd and 74th Amendments.", S)
    para(pdf, "**Introduction.** Local government is the level of government closest to the citizen. India gave it constitutional status through the 73rd Amendment for rural bodies and the 74th Amendment for urban bodies, both of 1992 and effective from 1 June 1993.")
    para(pdf, "**1. Background.** Lord Ripon in 1882 is called the father of local self-government. The Balwant Rai Mehta Committee of 1957 recommended a three-tier structure, the Ashok Mehta Committee of 1977 a two-tier structure, "
              "and the L.M. Singhvi Committee of 1986 constitutional status. The 64th and 65th amendment bills failed; the 73rd and 74th succeeded.")
    para(pdf, "**2. Structure.** The Gram Panchayat at the village level, the Mandal or Panchayat Samiti at the intermediate level and the Zilla Parishad at the district level. "
              "Part IX of the Constitution, Articles 243 to 243O, governs them. Elections are held every five years, and if a body is dissolved, fresh elections must be held within six months.")
    para(pdf, "**3. Mandatory provisions.** A three-tier structure in states with a population above twenty lakh, reservation for scheduled castes and tribes in proportion to population, "
              "one third reservation for women - Telangana provides fifty per cent - a State Election Commission, a State Finance Commission every five years, and the Gram Sabha as the base.")
    para(pdf, "**4. Powers.** The Eleventh Schedule lists 29 subjects for panchayats, including agriculture, minor irrigation, rural housing, drinking water, roads, education, health and women and child development. "
              "The Twelfth Schedule lists 18 subjects for municipalities, including urban planning, water supply, fire services and slums.")
    para(pdf, "**5. Urban local bodies.** Nagar Panchayat for a transitional area, Municipal Council for a smaller city, Municipal Corporation for a larger city, and Metropolitan Planning Committees for large urban areas, "
              "under Part IXA, Articles 243P to 243ZG.")
    para(pdf, "**6. Telangana Panchayat Raj Act, 2018.** It created a three-tier system of Gram Panchayat, Mandal Praja Parishad and Zilla Praja Parishad, with fifty per cent reservation for women and reservations for scheduled castes, "
              "scheduled tribes, backward classes and minorities. The Gram Sabha approves village plans, and the Palle Pragathi and Pattana Pragathi programmes gave funds for civic works. The three Fs - funds, functions and functionaries - "
              "remain the weak point.")
    para(pdf, "**Conclusion.** The amendments turned local bodies from creatures of state law into constitutional institutions. Local government is the school of democracy; strengthening it strengthens the whole system.")
    trick(pdf, "**73rd = rural, 74th = urban. 29 subjects rural, 18 urban.** One third women nationally, **fifty per cent in Telangana**. "
               "Three Fs: **Funds, Functions, Functionaries** - and the weak one is funds.")

    subject_page(pdf, S, "05", "TELANGANA AND CONTEMPORARY ISSUES",
                 "Two essays that are certain in any Telangana paper.")

    question(pdf, "10", "10", "Explain the Telangana movement and the main provisions of the Andhra Pradesh Reorganisation Act, 2014.", S)
    para(pdf, "**Introduction.** Telangana was merged with Andhra in 1956 on the recommendation of the States Reorganisation Commission, on the strength of the Gentlemen's Agreement. "
              "When the safeguards were not honoured, a movement began that ended with Telangana becoming the 29th state on 2 June 2014.")
    para(pdf, "**1. The Gentlemen's Agreement, 1956.** It promised that expenditure on Telangana would be proportionate to its revenue, that local candidates would be preferred for local posts, "
              "and that education and employment would be safeguarded. The Mulki rules protected local employment. In practice the safeguards were not implemented.")
    para(pdf, "**2. 1969 and 1973.** Students of Osmania University led the 1969 agitation; M. Chenna Reddy founded the Telangana Praja Samithi. The Mulki rules controversy produced the Jai Telangana agitation of 1972 "
              "and the counter Jai Andhra agitation of 1973, settled by the Six-Point Formula with a zonal system and a 150-point roster.")
    para(pdf, "**3. 2001 and 2009.** K. Chandrashekar Rao founded the Telangana Rashtra Samithi in 2001 and took the demand into electoral politics. His indefinite fast from 29 November 2009 forced the Centre to announce that the process of formation would begin.")
    para(pdf, "**4. The JAC and the mass movement.** The Telangana Joint Action Committee, led by Prof. M. Kodandaram, united students, employees, teachers and political groups; Osmania University was its centre. "
              "The Srikrishna Committee of 2010 examined the question, and in December 2013 the Cabinet decided to bifurcate.")
    para(pdf, "**5. The Act of 2014.** The Andhra Pradesh Reorganisation Act, passed in February 2014 and effective from 2 June 2014, formed Telangana from ten districts and provided for the division of assets and liabilities "
              "in the ratio 58.32 to 41.68, for Hyderabad as the common capital for up to ten years, for schedules listing joint, Andhra and Telangana institutions, and for boards to manage Krishna and Godavari waters.")
    para(pdf, "**6. Unfinished business.** The division of employees, assets and institutions took years; the common capital created friction; water sharing remains disputed. Telangana reorganised itself into 33 districts in 2016 "
              "and built new institutions from scratch.")
    para(pdf, "**Conclusion.** The Telangana movement was one of India's longest regional movements, from 1956 to 2014. It shows that peaceful, sustained, democratic mobilisation can create a state; "
              "its unfinished task is development with equity.")
    trick(pdf, "Five dates: **1956 - 1969 - 1973 - 2001 - 2014.** Say them aloud: fifty-six, sixty-nine, seventy-three, oh-one, fourteen. "
               "Ratio: **58.32 : 41.68**. Ten years of common capital.")

    question(pdf, "11", "10", "Discuss terrorism as a challenge to Indian democracy and the measures taken against it.", S)
    para(pdf, "**Introduction.** Terrorism is the unlawful use of violence and intimidation against civilians for a political, religious or ideological purpose. It attacks the very idea of democracy, "
              "that disputes are settled by debate and not by bombs.")
    para(pdf, "**1. Types.** Ethno-nationalist terrorism in Kashmir and Punjab, religious fundamentalist terrorism by groups such as Lashkar-e-Taiba and Jaish-e-Mohammed, left-wing extremism in the Red Corridor, "
              "narco-terrorism financed by the drug trade, and cyber terrorism.")
    para(pdf, "**2. Major attacks.** Punjab in the 1980s, Kashmir from 1989, the Mumbai blasts of 1993 and 2006, the attack on Parliament in 2001, the Mumbai attacks of 26 November 2008, Hyderabad in 2007 and 2013, and Pulwama in 2019.")
    para(pdf, "**3. Causes.** Poverty and unemployment, illiteracy, religious indoctrination, external sponsorship across the border, unresolved regional disputes, communal polarisation and weak border management.")
    para(pdf, "**4. The legal response.** The Unlawful Activities Prevention Act, the National Investigation Agency Act of 2008, the National Security Act, the National Intelligence Grid, and the Financial Action Task Force norms on terrorist financing. "
              "POTA of 2002 was repealed in 2004; TADA of 1987 was repealed in 1995.")
    para(pdf, "**5. The effect on democracy.** Security laws can curb civil liberties through preventive detention and surveillance; profiling of minorities and communal backlash damage the social fabric; "
              "resources are diverted from development; investment is frightened away. A democracy that abandons its freedoms to fight terror has already been defeated by it.")
    para(pdf, "**6. The way forward.** Better intelligence coordination, border management, de-radicalisation programmes, community policing, development of backward districts, a counter-narrative on social media, "
              "and international cooperation through the United Nations, the FATF and the Shanghai Cooperation Organisation. Zero tolerance to terror must be matched by zero tolerance to injustice.")
    para(pdf, "**Conclusion.** Terrorism is a threat to the many, committed by the few. The answer must be firm and lawful at the same time - firmness without law is another form of terror.")
    trick(pdf, "Types: **E-R-L-N-C** - Ethno-nationalist, Religious, Left-wing, Narco, Cyber. "
               "Response: **L-I-T-E-C** - Law, Intelligence, Training, Economic development, Community counter-narrative.")

    subject_page(pdf, S, "06", "FIVE-MARK ANSWERS",
                 "Eighteen to twenty lines each. The Governor, the Money Bill and the Election Commission are the three that appear most.")
    qa5 = [
        ("Explain the powers of the Governor.",
         "The Governor is the constitutional head of the state, appointed by the President for five years and acting on the advice of the Council of Ministers. "
         "Executive: he appoints the Chief Minister and ministers, the Advocate General and members of the State Public Service Commission. Legislative: he summons and prorogues the Assembly, "
         "may dissolve it, addresses the House, and gives or withholds assent to bills, and may reserve a bill for the President. Financial: a money bill needs his recommendation. "
         "Judicial: he may pardon, reprieve, respite or remit sentences under state law. Discretionary: he may recommend President's rule, appoint a Chief Minister in a hung Assembly, "
         "and reserve a bill for the President."),
        ("What is a money bill? Explain its procedure.",
         "A money bill deals only with taxation, borrowing, the Consolidated Fund or the Contingency Fund. Under Article 110 it can be introduced only in the Lok Sabha and only on the President's recommendation. "
         "The Speaker certifies whether a bill is a money bill. The Rajya Sabha cannot amend or reject it; it may only recommend changes within fourteen days, which the Lok Sabha may accept or reject. "
         "When a money bill is returned, the President cannot withhold assent."),
        ("Explain the powers and functions of the Election Commission.",
         "The Election Commission is a constitutional body under Article 324. It superintends, directs and controls the preparation of electoral rolls and the conduct of elections to Parliament, "
         "the state legislatures, the office of President and Vice-President. It registers political parties and allots symbols, recognises parties as national or state parties, "
         "prescribes the code of conduct, postpones or countermands a poll, and advises on the disqualification of members. The Chief Election Commissioner can be removed only by impeachment."),
        ("Explain judicial review and its importance.",
         "Judicial review is the power of the higher courts to examine whether a law or an executive action is consistent with the Constitution, and to declare it void if it is not. "
         "It rests on Articles 13, 32, 131, 132 and 226. It protects fundamental rights, maintains the federal balance, and upholds the basic structure. "
         "Its limits are that the court does not sit in appeal over the wisdom of a policy, and cannot review a matter of privilege or a constitutional amendment that does not destroy the basic structure."),
        ("What is the Finance Commission? Explain its functions.",
         "The Finance Commission is a constitutional body under Article 280, constituted by the President every five years. It recommends the distribution between the Union and the states of the net proceeds of taxes, "
         "the principles governing grants-in-aid to the states under Articles 275 and 282, and measures to augment the resources of local bodies. "
         "Its recommendations are advisory but are normally accepted. The fourteenth Finance Commission raised the states' share of central taxes to forty-two per cent."),
        ("Explain the salient features of the Telangana Panchayat Raj Act, 2018.",
         "The Act created a three-tier system of Gram Panchayat, Mandal Praja Parishad and Zilla Praja Parishad. It provides fifty per cent reservation for women and reservations for scheduled castes, scheduled tribes, "
         "backward classes and minorities. The Gram Sabha, consisting of all registered voters of the village, approves the village plan and the budget. The State Election Commission conducts elections, "
         "and the State Finance Commission reviews finances. Twenty per cent of funds are untied, meaning the panchayat may decide how to spend them."),
        ("What is the National Development Council? Or: what is the role of NITI Aayog's Governing Council?",
         "The National Development Council, set up in 1952, is chaired by the Prime Minister and includes all Chief Ministers, Union ministers and members of the Planning Commission; "
         "it approves the five-year plans. Its modern successor in style is the Governing Council of NITI Aayog, which includes all Chief Ministers and Lieutenant Governors and meets to discuss strategy and policy. "
         "Both are forums of cooperative federalism, giving the states a voice in national planning."),
        ("Explain the difference between fundamental rights and directive principles.",
         "Fundamental rights are in Part III, Articles 12 to 35, are justiciable, are mostly negative in form and protect the individual from the state. "
         "Directive principles are in Part IV, Articles 36 to 51, are not justiciable, are positive in form and instruct the state about social and economic goals. "
         "Rights establish political democracy; principles aim at social and economic democracy. The Supreme Court has held that the balance between them is part of the basic structure."),
    ]
    for i, (q, a) in enumerate(qa5, start=12):
        question(pdf, str(i), "5", q, S)
        para(pdf, a)

    subject_page(pdf, S, "07", "TWO-MARK QUESTIONS",
                 "Definitions, article numbers and one-line facts. Write two lines at most.")
    one_liners(pdf, [
        ("What is a constitution?", "The fundamental law of a country, which sets out the structure of government and the rights of citizens."),
        ("When did the Indian Constitution come into force?", "26 January 1950; adopted on 26 November 1949."),
        ("What is meant by secular?", "The state has no religion of its own and treats all religions equally."),
        ("What is a republic?", "A state whose head is elected, not hereditary."),
        ("What is the Preamble?", "The introduction to the Constitution, declaring the source of authority and the objectives of the state."),
        ("What are fundamental rights?", "Rights guaranteed in Part III and enforceable in the courts, essential for the development of the personality."),
        ("Which article is called the heart and soul of the Constitution?", "Article 32, the right to constitutional remedies."),
        ("What is a writ?", "A formal order of a court - habeas corpus, mandamus, prohibition, certiorari, quo warranto."),
        ("What is habeas corpus?", "An order to bring a detained person before the court and show lawful grounds for detention."),
        ("What is a directive principle?", "A policy guideline in Part IV which is not enforceable but is fundamental in governance."),
        ("What is a money bill?", "A bill dealing only with taxation or government funds, certified by the Speaker, introduced only in the Lok Sabha."),
        ("What is a no-confidence motion?", "A motion in the Lok Sabha expressing lack of confidence in the Council of Ministers."),
        ("What is collective responsibility?", "The Council of Ministers is jointly responsible to the Lok Sabha for all its acts."),
        ("What is the Rajya Sabha?", "The Council of States, the upper house, elected indirectly by MLAs, a permanent house."),
        ("What is the quorum in Parliament?", "One tenth of the total membership of a House is needed to conduct a sitting."),
        ("What is judicial review?", "The power of courts to declare a law or action void if it violates the Constitution."),
        ("What is a PIL?", "Public interest litigation, in which any citizen may approach the court on behalf of those who cannot."),
        ("What is the basic structure doctrine?", "The principle from Kesavananda Bharati that Parliament cannot amend the Constitution so as to destroy its basic features."),
        ("What is the Finance Commission?", "A constitutional body under Article 280, set up every five years to recommend the sharing of taxes with states."),
        ("What is the GST Council?", "A joint body under Article 279A that decides on indirect tax rates and slabs."),
        ("What is the Seventh Schedule?", "The schedule containing the Union, State and Concurrent lists."),
        ("How many subjects are in the Union List?", "Ninety-seven, including defence, foreign affairs and currency."),
        ("What is the purpose of the 73rd Amendment?", "To give constitutional status to rural local government - panchayati raj."),
        ("What is a Gram Sabha?", "The assembly of all registered voters of a village, the base of the panchayat system."),
        ("What is the Gentlemen's Agreement?", "The 1956 understanding that promised safeguards to Telangana on its merger with Andhra."),
        ("Who led the Telangana JAC?", "Prof. M. Kodandaram."),
        ("When was Telangana formed?", "2 June 2014, as the twenty-ninth state."),
        ("What is the ratio of asset division under the 2014 Act?", "58.32 per cent to Telangana and 41.68 per cent to Andhra Pradesh."),
        ("What is terrorism?", "The unlawful use of violence and intimidation against civilians for a political or ideological purpose."),
        ("What is the NIA?", "The National Investigation Agency, set up in 2008 to investigate terror offences across states."),
    ], wq=68, size=8.4)

    words(pdf, [("Justiciable", "capable of being enforced in a court of law"),
                ("Salient", "main, most noticeable"),
                ("Franchise", "the right to vote"),
                ("Quorum", "the minimum number of members needed to conduct business"),
                ("Impeachment", "formal removal of a high office-holder by a special majority"),
                ("Habeas corpus", "produce the body - a writ against unlawful detention"),
                ("Quo warranto", "by what authority - a writ questioning a claim to public office"),
                ("Prerogative", "a special right or power"),
                ("Cooperative federalism", "the Centre and states working as a team"),
                ("Competitive federalism", "states competing to attract investment and improve rankings")])

    pdf.output(os.path.join(OUT, "03_Civics.pdf"))
    print("civics ok")


if __name__ == "__main__":
    main()
