# -*- coding: utf-8 -*-
"""02 - COMMERCE THEORY."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import *

OUT = os.path.join(HERE, "pdf")
S = "commerce"


def main():
    os.makedirs(OUT, exist_ok=True)
    pdf = make_pdf("Commerce", "High-priority questions by marks")
    cover(pdf, S, "COMMERCE\nTHEORY", "The ten chapters that repeat, arranged exactly as the paper asks them: ten marks, five marks, two marks.",
          ["Eight 10-mark essays written to the 40-line structure",
           "Twelve 5-mark answers in the 18-20 line format",
           "Thirty-one 2-mark questions with one-line answers",
           "A memory trick and a difficult-word list in every section"],
          ["Financial markets and stock exchange (10M)",
           "Banking and insurance (10M)",
           "Management: Fayol, Taylor and POSDCORB (10M)",
           "Entrepreneurship and setting up a business (10M)",
           "Internal and international trade (10M)",
           "Five-mark answers",
           "Two-mark questions",
           "Difficult words"])

    # ---------------- 10 mark ----------------
    subject_page(pdf, S, "01", "FINANCIAL MARKETS AND THE STOCK EXCHANGE",
                 "Two chapters that almost always appear as a ten-mark question, separately or together.")

    question(pdf, "1", "10", "Explain the structure of the Indian financial market. Distinguish between the money market and the capital market.", S)
    para(pdf, "**Introduction.** A financial market is a market in which money and financial assets are bought and sold, "
              "converting the savings of households into the investment of industry. It is divided into the money market, for short-term funds, "
              "and the capital market, for long-term funds. Both are regulated by the RBI and SEBI respectively.")
    para(pdf, "**1. The money market.** It deals in funds for up to one year. Its instruments are call money (borrowed overnight and repayable on demand), "
              "treasury bills of 91, 182 and 364 days, commercial paper issued by companies, certificates of deposit issued by banks, and commercial bills. "
              "The participants are the RBI, banks, financial institutions, mutual funds and large corporates. It supplies working capital.")
    para(pdf, "**2. The capital market.** It deals in funds for more than one year: equity shares, preference shares, debentures, bonds and derivatives. "
              "It has two segments. The primary market is where new securities are issued - an initial public offer, a rights issue, a private placement. "
              "The secondary market is the stock exchange, where existing securities are bought and sold and liquidity and price discovery are provided.")
    para(pdf, "**3. Difference in instruments.** The money market uses instruments of not more than a year and they are close substitutes for money. "
              "The capital market uses instruments with long or no maturity, and their prices move with profits and interest rates.")
    para(pdf, "**4. Difference in institutions and risk.** Money market participants are institutions rather than individuals, and the risk is low because "
              "the issuers are highly rated. In the capital market individuals also participate, and the risk is higher because equity income is uncertain.")
    para(pdf, "**5. Difference in purpose.** The money market balances the day-to-day liquidity of institutions. The capital market finances fixed capital - "
              "a new factory, a new port. One keeps the economy liquid, the other makes it grow.")
    para(pdf, "**6. Regulation and reform.** The money market is regulated by the RBI, the capital market by SEBI, which was set up in 1988 and given statutory "
              "powers in 1992. Reforms include screen-based trading, dematerialised shares, rolling settlement, and the shortening of the settlement cycle to T+1.")
    table(pdf, ["Basis", "Money market", "Capital market"],
          [["Period", "Up to one year", "More than one year"],
           ["Instruments", "Call money, treasury bills, commercial paper, certificates of deposit", "Shares, debentures, bonds"],
           ["Institutions", "RBI, banks, financial institutions", "Stock exchanges, merchant bankers, mutual funds"],
           ["Purpose", "Working capital and liquidity", "Fixed capital and long-term investment"],
           ["Regulator", "RBI", "SEBI"]],
          [30, 78, 72])
    para(pdf, "**Conclusion.** The two markets are the two lungs of the economy: one breathes daily liquidity, the other long-term capital. "
              "A country grows when both are deep, honest and well regulated.")
    trick(pdf, "**Money market = one year or less, RBI. Capital market = one year or more, SEBI.** "
               "Money: **C-T-C-C** - Call money, Treasury bills, Commercial paper, Certificate of deposit.")

    question(pdf, "2", "10", "What is a stock exchange? Explain its functions and the role of SEBI.", S)
    para(pdf, "**Introduction.** A stock exchange is an organised market in which existing shares, debentures and other securities are bought and sold. "
              "It is the secondary market: it does not raise new capital, it transfers ownership. The two main exchanges in India are the BSE, established in 1875 "
              "and the oldest in Asia, and the NSE, established in 1992.")
    para(pdf, "**1. Liquidity.** An investor who wants his money back can sell his shares in minutes. Without this, nobody would lock money into shares at all.")
    para(pdf, "**2. Price discovery.** Continuous buying and selling by thousands of participants fixes a fair market price for each security, "
              "which is the single most useful signal in a market economy.")
    para(pdf, "**3. Mobilisation of savings.** Because shares can be sold easily, households are willing to buy them, and the savings flow to industry.")
    para(pdf, "**4. Safety of transactions.** Listing requirements, disclosure rules, clearing corporations and investor-protection funds make the market credible.")
    para(pdf, "**5. Capital formation and spread of risk.** Company ownership is spread over many investors, so risk is shared, and the primary market can raise capital because the secondary market gives exit.")
    para(pdf, "**6. The regulator - SEBI.** The Securities and Exchange Board of India was set up in 1988 and given statutory powers by the SEBI Act, 1992. "
              "It protects investors, regulates intermediaries such as brokers and merchant bankers, prohibits insider trading and price manipulation, and develops the market. "
              "Its headquarters are in Mumbai.")
    table(pdf, ["Function", "What it does"],
          [["Liquidity", "Turns shares into cash quickly"],
           ["Price discovery", "Buyers and sellers fix a fair price"],
           ["Safety", "Listing, disclosure, clearing houses"],
           ["Capital formation", "Primary market issues are possible because the secondary market exists"],
           ["Barometer", "Sensex and Nifty show the market's mood"]],
          [40, 140])
    para(pdf, "**Conclusion.** The stock exchange is the barometer of the economy: a rising index signals confidence, a falling one signals fear. "
              "SEBI is what keeps the barometer honest.")
    trick(pdf, "Functions: **L-P-S-S-C** - Liquidity, Price discovery, Savings, Safety, Capital formation. "
               "Say it as **Let's Pick Safe Shares Carefully**.")

    # ---------------- banking + insurance ----------------
    subject_page(pdf, S, "02", "BANKING AND INSURANCE",
                 "Chapter 3 and Chapter 4 of the commerce text. Usually one ten-mark question comes from these two together.")

    question(pdf, "3", "10", "Define banking. Explain the primary and secondary functions of a commercial bank.", S)
    para(pdf, "**Introduction.** The word bank comes from the Italian banca, a bench on which money-changers worked. "
              "The Banking Regulation Act, 1949 defines banking as accepting, for the purpose of lending or investment, deposits of money from the public, "
              "repayable on demand or otherwise, and withdrawable by cheque, draft or order. Commercial banks are regulated by the RBI under this Act.")
    para(pdf, "**1. Primary function - accepting deposits.** Banks accept savings deposits from households, current deposits from traders, "
              "fixed deposits for a fixed period at a higher rate, and recurring deposits of a fixed monthly amount. Deposits are the raw material of a bank.")
    para(pdf, "**2. Primary function - lending.** Banks lend against personal security, gold, stock or property. The forms are loans, cash credit, "
              "overdraft, discounting of bills and term loans. The margin between the interest paid on deposits and the interest charged on loans is the bank's income.")
    para(pdf, "**3. Secondary function - agency services.** Banks collect cheques and bills, make payments under standing instructions, buy and sell securities "
              "for customers, act as trustee and executor, and remit funds from place to place.")
    para(pdf, "**4. Secondary function - general utility services.** Banks provide lockers, traveller's cheques, letters of credit, foreign exchange, "
              "guarantees, debit and credit cards, and safe custody of documents. These earn fee income without using depositors' money.")
    para(pdf, "**5. Credit creation.** When a bank sanctions a loan, it does not have to hand over cash; it credits the borrower's account, and a new deposit "
              "is born. That is how the banking system creates credit, in a multiple of the original deposit, subject to the cash reserve ratio.")
    para(pdf, "**6. Modern services.** Electronic banking, mobile banking, RTGS and NEFT transfers, point of sale terminals and internet payment of taxes "
              "have made the branch less important than the account. The bank has become a payment system as much as a lender.")
    para(pdf, "**Conclusion.** A commercial bank performs three roles at once: it collects the economy's savings, it finances its investment, "
              "and it runs its payments. When banks fail, everything else stops.")
    trick(pdf, "Functions: **D-L-A-G-C** - Deposits, Loans, Agency, General utility, Credit creation. "
               "Deposits: **S-C-F-R** - Savings, Current, Fixed, Recurring.")

    question(pdf, "4", "10", "What is insurance? Explain the principles of insurance and its main types.", S)
    para(pdf, "**Introduction.** Insurance is a contract in which the insurer, in return for a premium, agrees to compensate the insured for a specified loss "
              "caused by an uncertain event. It transfers risk from one person to a large group. Insurance in India is regulated by the IRDAI, set up in 1999.")
    para(pdf, "**1. Insurable interest.** The insured must have a legal and financial interest in the thing insured - he must gain from its safety and lose from its loss. "
              "You may insure your own house, not your neighbour's.")
    para(pdf, "**2. Utmost good faith.** Both parties must disclose every material fact honestly. If a disease or a previous claim is concealed, the contract is void. "
              "Insurance is a contract of trust more than an ordinary contract.")
    para(pdf, "**3. Indemnity and subrogation.** The insured is restored to the same financial position as before the loss, and never profits from it. "
              "After paying, the insurer steps into the insured's shoes and can recover from the person who caused the loss.")
    para(pdf, "**4. Contribution and proximate cause.** If the same property is insured with two insurers, they share the loss proportionately. "
              "Liability is decided by the nearest, most direct cause of the loss, not by a remote cause.")
    para(pdf, "**5. Types of insurance.** Life insurance, which is both protection and savings - term, endowment, whole life, money back and unit-linked plans. "
              "General insurance, which covers fire and marine, the oldest branches, and health, motor, accident and crop insurance. Social security schemes include "
              "the Pradhan Mantri Jeevan Jyoti Bima Yojana and the Atal Pension Yojana.")
    para(pdf, "**6. Importance.** Insurance gives security, encourages savings, protects business from shocks, supports credit and foreign trade, and mobilises "
              "long-term funds for infrastructure. In India life insurance was nationalised in 1956 and general insurance in 1972, and the sector was opened to private "
              "and foreign insurers in 2000.")
    table(pdf, ["Principle", "One-line meaning"],
          [["Insurable interest", "You must stand to lose money if the thing is lost"],
           ["Utmost good faith", "Disclose everything material, honestly"],
           ["Indemnity", "Compensation restores the position, never profits"],
           ["Subrogation", "The insurer inherits the insured's right to recover"],
           ["Contribution", "Two insurers share the same loss"],
           ["Proximate cause", "The nearest cause decides liability"],
           ["Mitigation", "The insured must try to reduce the loss"]],
          [46, 134])
    para(pdf, "**Conclusion.** Insurance is the business of spreading risk. Its principles protect the insured from loss and the insurer from fraud. "
              "An insured economy is willing to take the risks that growth requires.")
    trick(pdf, "Principles: **I-U-I-S-C-P-M** - **I Use Insurance So Claims Pay Me.**")

    # ---------------- management ----------------
    subject_page(pdf, S, "03", "MANAGEMENT - THE TWO GUARANTEED CHAPTERS",
                 "Principles of Management and Functions of Management give one essay nearly every year. "
                 "Both are pure memory and both are easy full marks.")

    question(pdf, "5", "10", "Explain Fayol's fourteen principles of management.", S)
    para(pdf, "**Introduction.** Henri Fayol, a French industrialist, is called the father of administrative management. In his book General and Industrial "
              "Management he set out fourteen principles which, he said, are not rigid laws but flexible guides that must be applied according to circumstances.")
    para(pdf, "**1. Division of labour.** Work should be divided into specialised tasks, because specialisation produces more and better work with the same effort.")
    para(pdf, "**2. Authority and responsibility.** Authority is the right to give orders; responsibility is the obligation to perform. The two must be equal - "
              "nobody should be held responsible for what he has no power to do.")
    para(pdf, "**3. Discipline.** Employees must respect the rules of the organisation. It depends on good superiors at every level, clear agreements and fair penalties.")
    para(pdf, "**4. Unity of command.** An employee should receive orders from one superior only. Two bosses produce confusion, and confusion produces paralysis.")
    para(pdf, "**5. Unity of direction.** One head and one plan for a group of activities having the same objective. Unity of command is about people; "
              "unity of direction is about activities.")
    para(pdf, "**6. Subordination of individual interest to general interest.** The interest of one person or group must not prevail over the interest of the organisation.")
    para(pdf, "**7. Remuneration.** Pay should be fair, should give satisfaction to both employee and employer, and should not exceed what the firm can afford.")
    para(pdf, "**8. Centralisation.** The degree to which decision-making is concentrated at the top. It is always present to some extent; the question is its proportion.")
    para(pdf, "**9. Scalar chain.** The line of authority from the highest to the lowest. Fayol allowed a gang plank - a shortcut between two equals in an emergency, with the superiors informed.")
    para(pdf, "**10. Order.** A place for everything and everything in its place - material order for goods, social order for people.")
    para(pdf, "**11. Equity.** Kindliness and justice towards employees. Equity produces loyalty and devotion.")
    para(pdf, "**12. Stability of tenure.** Employees need time to learn their work; high turnover is both a cause and an effect of bad management.")
    para(pdf, "**13. Initiative.** Encouraging employees to suggest and to act on their own. It is one of the most valuable satisfactions a manager can give.")
    para(pdf, "**14. Esprit de corps.** Union is strength. Team spirit in the organisation is a source of great strength, and it is built by unity of command and by face-to-face communication.")
    para(pdf, "**Conclusion.** The fourteen principles are not a checklist to be imposed blindly but a vocabulary with which management problems can be described. "
              "That is why they are still taught a century after Fayol wrote them.")
    trick(pdf, "Four rooms: **WORK (3)** division of labour, authority and responsibility, discipline. **COMMAND (3)** unity of command, unity of direction, "
               "general interest. **PEOPLE (4)** remuneration, centralisation, scalar chain, order. **SPIRIT (4)** equity, stability, initiative, esprit de corps. "
               "3 + 3 + 4 + 4 = 14.")

    question(pdf, "6", "10", "Explain POSDCORB and the functions of management.", S)
    para(pdf, "**Introduction.** Luther Gulick condensed the functions of management into the word POSDCORB: planning, organising, staffing, directing, "
              "co-ordinating, reporting and budgeting. It is the classic description of what a manager actually does.")
    para(pdf, "**1. Planning.** Deciding in advance what to do, how to do it, when to do it and who is to do it. Planning bridges the gap between where we are and where we want to be.")
    para(pdf, "**2. Organising.** Identifying and grouping work, defining responsibility and authority, and creating a structure in which people can work together.")
    para(pdf, "**3. Staffing.** Filling the positions in the structure: manpower planning, recruitment, selection, training, appraisal and remuneration.")
    para(pdf, "**4. Directing.** Instructing, guiding, motivating and supervising subordinates to achieve the objectives. It includes leadership and communication.")
    para(pdf, "**5. Co-ordinating.** Bringing the activities of different departments into harmony, so that the effort of each reinforces the others instead of fighting them.")
    para(pdf, "**6. Reporting.** Keeping those to whom the manager is responsible informed, through records, research and inspection. Information is what makes control possible.")
    para(pdf, "**7. Budgeting.** Preparing budgets, and controlling expenditure against them - fiscal planning, accounting and control. It is the money form of the plan.")
    table(pdf, ["Letter", "Function", "Where it is studied"],
          [["P", "Planning", "Deciding objectives and means"],
           ["O", "Organising", "Structure, authority, departmentation"],
           ["S", "Staffing", "Recruitment to appraisal"],
           ["D", "Directing", "Leadership, motivation, supervision"],
           ["CO", "Co-ordinating", "Harmony between departments"],
           ["R", "Reporting", "Records and information"],
           ["B", "Budgeting", "Budgets and control"]],
          [18, 44, 118])
    para(pdf, "**Conclusion.** Management is not one act but a cycle of acts, and the cycle repeats. Plan, organise, staff, direct, co-ordinate, report, budget - "
              "and then plan again, with the information that reporting has produced.")
    trick(pdf, "**Please Order Some Daily Coffee, Ready Breakfast** - Planning, Organising, Staffing, Directing, Co-ordinating, Reporting, Budgeting.")

    # ---------------- entrepreneurship + trade ----------------
    subject_page(pdf, S, "04", "ENTREPRENEURSHIP, BUSINESS SET-UP AND TRADE",
                 "The remaining chapters, in exactly the shapes the paper asks for.")

    question(pdf, "7", "10", "Define entrepreneurship. Explain the qualities and functions of an entrepreneur and his role in economic development.", S)
    para(pdf, "**Introduction.** The word entrepreneur comes from the French entreprendre, to undertake. An entrepreneur is a person who perceives an opportunity, "
              "arranges the resources, takes the risk and creates an enterprise. Peter Drucker defined him as one who searches for change, responds to it and exploits it as an opportunity.")
    para(pdf, "**1. Risk bearing.** The entrepreneur invests his own or borrowed money and produces for a market that may not buy. Profit is his reward for risk; loss is his penalty.")
    para(pdf, "**2. Innovation.** Joseph Schumpeter placed innovation at the centre: a new product, a new method, a new market, a new source of supply, a new form of organisation. "
              "He called the process creative destruction, because the new destroys the old.")
    para(pdf, "**3. Qualities.** Self-confidence, initiative, decision-making ability, foresight, perseverance, leadership, knowledge of the market, hard work and the capacity to learn from failure. "
              "Honesty and social responsibility are increasingly expected.")
    para(pdf, "**4. Functions at the start.** Generating the idea, conducting a market survey, preparing a feasibility study and project report, arranging finance, "
              "choosing the form of organisation, selecting the location, and obtaining licences.")
    para(pdf, "**5. Functions in running.** Organising men, material, money and machinery, managing production, marketing and industrial relations, complying with law, "
              "and handling risk through insurance and diversification.")
    para(pdf, "**6. Role in the economy.** Entrepreneurs create employment, commercialise inventions, raise productivity, add to national income, reduce regional imbalance "
              "by setting up units in backward areas, and earn foreign exchange. Government support includes Startup India, Stand-up India, MUDRA, and in Telangana "
              "T-Hub, WE-Hub and TSIC.")
    para(pdf, "**Conclusion.** Capital and labour are necessary but passive; somebody must combine them and carry the risk. Developing entrepreneurs is therefore "
              "a national task, not merely a personal ambition.")
    trick(pdf, "Qualities: **S-C-I-P-L-I-K** - Self-confidence, Courage, Innovation, Perseverance, Leadership, Initiative, Knowledge. "
               "Functions: **IDEA - FUND - FORM - RUN - RISK.**")

    question(pdf, "8", "10", "Explain the steps involved in setting up a new business and the documents required for export trade.", S)
    para(pdf, "**Introduction.** Setting up a business moves through stages - idea, investigation, decision, formation and launch. In export trade, the same stages "
              "are crossed with more documents, because of customs, currencies and distance.")
    para(pdf, "**1. The idea and the feasibility study.** Ideas come from observing needs, from one's own skill, from government schemes or from products seen elsewhere. "
              "A feasibility study tests the idea on three counts: marketing, technical and financial. The result is the project report.")
    para(pdf, "**2. Finance and form.** Estimate fixed capital and working capital, and decide the sources - own savings, bank loans, MUDRA, venture capital. "
              "Choose the form: sole proprietorship, partnership, company, cooperative or joint Hindu family business, weighing liability and control.")
    para(pdf, "**3. Location and licences.** Choose a site near raw material, market, transport, power and labour. Register with the Registrar of Companies or Udyam, "
              "obtain GST registration, a trade licence, and special licences such as pollution control or food safety.")
    para(pdf, "**4. Launch.** Obtain power and water connections, install the plant, recruit and train staff, do trial production and then launch commercially. "
              "Most failures happen not on the idea but on cash flow.")
    para(pdf, "**5. Export - the enquiry and the order.** The foreign buyer sends an enquiry; the exporter replies with a proforma invoice quoting a price on an Incoterm - "
              "FOB, free on board, where the exporter's duty ends at the port of shipment, or CIF, cost, insurance and freight, where he pays freight and insurance to the destination.")
    para(pdf, "**6. Export - documents and payment.** The exporter needs an Importer-Exporter Code from the DGFT. The documents are the commercial invoice, packing list, "
              "shipping bill, bill of lading or airway bill, certificate of origin, insurance policy and inspection certificate. Payment comes through a letter of credit "
              "or a documentary bill, and incentives such as duty drawback and RoDTEP are claimed.")
    table(pdf, ["Stage", "Key output"],
          [["Idea", "A need that can be served at a profit"],
           ["Feasibility", "Market, technical and financial report"],
           ["Finance and form", "Capital plan and legal structure"],
           ["Location and licence", "Site, registrations, clearances"],
           ["Launch", "Trial production and commercial sale"],
           ["Export", "IEC, documents, L/C, realisation"]],
          [44, 136])
    para(pdf, "**Conclusion.** A business is built before the first sale, in the idea, the plan and the paper. In international trade the paperwork is the product: "
              "one missing document stops the cargo.")
    trick(pdf, "Set-up: **I-F-F-F-L-L** - Idea, Feasibility, Finance, Form, Location, Launch. "
               "Export documents: **I-P-B-B-C-I** - Invoice, Packing list, Bill of lading, Bill of exchange, Certificate of origin, Insurance.")

    # ---------------- 5 marks ----------------
    subject_page(pdf, S, "05", "FIVE-MARK ANSWERS",
                 "About eighteen to twenty lines each. Three or four of these appear in every paper.")

    qa5 = [
        ("What is e-banking? State its advantages and limitations.",
         "E-banking is banking carried out with electronic tools through electronic delivery channels. Advantages: lower cost, prompt service, "
         "anywhere and anytime access, global coverage, less paper, reduced branch workload, NRIs can operate accounts from abroad, and online payment of taxes and bills. "
         "Limitations: problems of security and reliability, the cost of training staff, poor internet bandwidth in rural areas, high illiteracy, "
         "and customer resistance to paperless transactions because people want paper evidence."),
        ("Explain the different types of deposit accounts.",
         "Current deposits are meant for traders, can be withdrawn any time, carry no interest and usually require a minimum balance. "
         "Savings deposits suit households, earn a modest rate of interest and allow limited withdrawals. Fixed deposits are kept for a fixed period "
         "from seven days to five years at a higher rate, with a penalty for early withdrawal. Recurring deposits accept a fixed monthly amount and repay "
         "the total with interest at maturity. Together these four accounts give a bank its raw material."),
        ("What is a stock exchange? State any four of its functions.",
         "A stock exchange is an organised market for buying and selling existing securities; the BSE and NSE are the main Indian exchanges. "
         "It provides liquidity by letting investors convert shares into cash, discovers prices through continuous trading, mobilises savings into industry, "
         "and provides safety through listing rules, disclosure and clearing corporations. It is described as the barometer of the economy."),
        ("Explain the different types of partners in a partnership firm.",
         "An active or working partner takes part in management. A sleeping or dormant partner contributes capital but takes no part in management. "
         "A nominal partner lends only his name and has no capital or share in profits. A partner in profits only shares profits but not losses. "
         "A minor can be admitted only to the benefits of partnership. A secret partner is a member but is not known publicly. "
         "Each kind carries a different liability and a different role."),
        ("What is a mutual fund? State its advantages.",
         "A mutual fund collects money from many small investors and invests it in a diversified portfolio of shares and bonds, managed by a professional fund manager "
         "and regulated by SEBI. Advantages: professional management, diversification of risk, small minimum investment, easy liquidity, tax benefits in some schemes, "
         "and convenience. The disadvantage is the cost of management fees and the fact that the investor cannot choose the individual securities."),
        ("State any five differences between internal trade and international trade.",
         "Internal trade takes place within one country; international trade takes place between countries. Internal trade uses one currency; "
         "international trade involves exchange rates. Internal trade has no customs duty; international trade faces tariffs. Movement inside a country is free, "
         "while across borders goods pass through customs. Documents and procedures are simple internally and complex externally. Risks of transport and payment are "
         "higher across borders."),
        ("What are the services of a wholesaler?",
         "To manufacturers: he buys in bulk, provides finance by paying promptly, stores goods in warehouses, distributes through many retailers, "
         "bears the risk of price changes and damage, and gives market information that guides production. To retailers: he supplies a variety of goods in small quantities, "
         "grants credit, offers advice on what sells, and holds stock so retailers need not."),
        ("Explain the principles of scientific management given by Taylor.",
         "Taylor insisted on science instead of rule of thumb, on harmony instead of discord, on co-operation instead of individualism, on maximum output instead of "
         "restricted output, and on the development of each man to his greatest efficiency. His techniques included time study, motion study, differential piece rates, "
         "standardisation, and functional foremanship with eight specialist foremen."),
        ("What is the difference between a departmental store and a multiple shop?",
         "A departmental store has many departments under one roof, each dealing in a different line, and is located at the centre of a city; "
         "a multiple shop or chain store has many branches, each selling the same line of goods, spread over the city or the country. "
         "The departmental store offers variety and attracts customers from far; the chain store offers low prices and standard service near the customer."),
        ("Explain the objectives of the World Trade Organisation.",
         "The WTO, created in 1995 to succeed GATT, aims to raise living standards and income, ensure full employment, expand production and trade, "
         "reduce tariffs and other barriers, eliminate discrimination through the most-favoured-nation rule and the national-treatment rule, "
         "settle trade disputes, and help developing countries adjust to liberal trade."),
        ("State the advantages of electronic commerce.",
         "E-commerce reduces the cost of the shop and the transaction, widens the market beyond the neighbourhood, works all day, gives buyers comparison "
         "and choice, cuts inventories for firms, gives the seller data on the buyer's behaviour, and allows small producers to reach national and global customers. "
         "This explains its spread into retail, travel, services, and even agricultural markets."),
        ("What are the characteristics of management?",
         "Management is goal-directed, because it exists to achieve objectives; it is universal, since it is needed in every organisation; "
         "it is a continuous and dynamic process; it is a group activity rather than one person's work; it is intangible, since it is judged by results; "
         "and it is both a science and an art, with a body of knowledge applied with skill."),
    ]
    for i, (q, a) in enumerate(qa5, start=9):
        question(pdf, str(i), "5", q, S)
        para(pdf, a)

    # ---------------- 2 marks ----------------
    subject_page(pdf, S, "06", "TWO-MARK QUESTIONS - THIRTY THAT REPEAT",
                 "One line each. These are the cheapest marks in the paper: seven or eight of them appear every year.")
    one_liners(pdf, [
        ("What is a financial market?", "A market where money and financial assets are bought and sold, channelling savings into investment."),
        ("What is call money?", "Money borrowed between banks for one day, repayable on demand."),
        ("What is a treasury bill?", "A short-term instrument issued by the government for 91, 182 or 364 days."),
        ("What is commercial paper?", "An unsecured short-term promissory note issued by a large company to raise working capital."),
        ("What is a certificate of deposit?", "A short-term deposit certificate issued by a bank, negotiable in the market."),
        ("What is a lame duck?", "A member of the stock exchange who cannot meet his obligations and is declared a defaulter."),
        ("What is an IPO?", "An initial public offer - the first sale of shares by a company to the public."),
        ("What is dematerialisation?", "Converting physical share certificates into electronic form through a depository account."),
        ("What is SEBI?", "The regulator of the Indian securities market, set up in 1988 and given statutory powers in 1992."),
        ("What is cash credit?", "A loan in which the borrower may withdraw money up to a limit against security."),
        ("What is an overdraft?", "Withdrawal of more than the balance in a current account, up to an agreed limit."),
        ("What is an endowment policy?", "A life insurance policy that pays the sum assured plus bonus on maturity, or earlier on death."),
        ("What is a bridge loan?", "A short-term loan used to meet a temporary gap until longer-term finance is arranged."),
        ("What is a letter of credit?", "A bank's written guarantee, on the buyer's behalf, to pay the exporter against documents."),
        ("What is a bill of lading?", "The receipt issued by a shipping company for goods taken on board, and a document of title."),
        ("What is a multiple shop?", "A chain of shops owned by one firm, selling the same line in many locations."),
        ("What is a departmental store?", "A large shop at one location with many departments, each dealing in a different line."),
        ("What is a cooperative store?", "A retail store owned and managed by its members, selling at fair prices and sharing profit."),
        ("What is management?", "The process of planning, organising, staffing, directing and controlling to achieve objectives."),
        ("What is planning?", "Deciding in advance what to do, how, when and by whom."),
        ("What is staffing?", "Filling the positions in the organisation with the right people - recruitment, selection, training, appraisal."),
        ("What is controlling?", "Comparing actual performance with the plan and taking corrective action."),
        ("What is the scalar chain?", "The line of authority from the highest to the lowest level in the organisation."),
        ("What is esprit de corps?", "Team spirit - the principle that union is strength."),
        ("What is scientific management?", "Management based on observation, measurement and experiment rather than rule of thumb; associated with Taylor."),
        ("What is an entrepreneur?", "A person who perceives an opportunity, arranges resources, takes the risk and creates an enterprise."),
        ("What is working capital?", "The capital needed for day-to-day operations - raw material, wages, stock."),
        ("What is a feasibility study?", "A study of whether a proposed business is technically possible, commercially wanted and financially viable."),
        ("What is a balance of trade?", "The difference between the value of exports of goods and imports of goods."),
        ("What is SEZ?", "A special economic zone - a defined area with duty-free imports and tax concessions for export production."),
        ("What is e-commerce?", "Buying and selling of goods and services over electronic networks."),
    ], wq=64, size=8.4)

    words(pdf, [("Liquidity", "how quickly an asset can be turned into cash without loss"),
                ("Promissory note", "a written promise to pay a stated sum on a stated date"),
                ("Dematerialisation", "conversion of paper shares into electronic records"),
                ("Insurable interest", "a legal financial interest in the thing insured"),
                ("Subrogation", "the insurer's right to recover from the wrongdoer after paying the claim"),
                ("Esprit de corps", "team spirit, union is strength"),
                ("Scalar chain", "the formal line of authority from top to bottom"),
                ("Incoterm", "a standard trade term such as FOB or CIF defining who pays freight and insurance"),
                ("Bill of lading", "the ship's receipt and the document of title to the goods"),
                ("Most-favoured-nation", "a WTO rule that a trade advantage given to one country must be given to all")])

    pdf.output(os.path.join(OUT, "02_Commerce_Theory.pdf"))
    print("commerce ok")


if __name__ == "__main__":
    main()
