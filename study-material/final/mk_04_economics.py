# -*- coding: utf-8 -*-
"""04 - ECONOMICS."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import *

OUT = os.path.join(HERE, "pdf")
S = "economics"


def main():
    os.makedirs(OUT, exist_ok=True)
    pdf = make_pdf("Economics", "High-priority questions by marks")
    cover(pdf, S, "ECONOMICS", "Ten units, arranged as the paper asks them: ten-mark essays, five-mark answers and two-mark definitions, with every number you must not lose.",
          ["Ten 10-mark essays in the 40-line structure",
           "Eight 5-mark answers",
           "Thirty-five 2-mark definitions",
           "Every formula and every figure in one place"],
          ["National income (10M)", "Poverty and unemployment (10M)",
           "Planning and NITI Aayog (10M)", "Agriculture (10M)",
           "Industry and MSME (10M)", "Tertiary sector (10M)",
           "Balance of payments (10M)", "Environment (10M)",
           "Telangana economy (10M)", "Five-mark answers",
           "Two-mark questions and formulas"])

    subject_page(pdf, S, "01", "NATIONAL INCOME, POVERTY AND UNEMPLOYMENT",
                 "Unit 3. One essay is almost certain from this unit, and the two-mark questions are always definitions from the same vocabulary.")

    question(pdf, "1", "10", "Explain the concepts of national income and the methods of measuring it.", S)
    para(pdf, "**Introduction.** National income is the money value of all goods and services produced by a country in one year. It measures the economic performance of a nation "
              "and is the basis for comparing countries and for planning.")
    para(pdf, "**1. Gross Domestic Product.** The market value of all final goods and services produced within the domestic territory of a country in a year, "
              "regardless of who produces them. It excludes intermediate goods to avoid double counting.")
    para(pdf, "**2. Gross National Product.** GDP plus net factor income from abroad - the income of Indians working abroad minus the income of foreigners working in India. "
              "GNP = GDP + NFIA.")
    para(pdf, "**3. Net National Product at factor cost, or national income.** GNP minus depreciation. When indirect taxes are deducted and subsidies added, it becomes national income at factor cost. "
              "NNP at factor cost is what is usually meant by national income.")
    para(pdf, "**4. Per capita income and personal income.** Per capita income is national income divided by population; it is the average income of one person and says nothing about distribution. "
              "Personal income is the income actually received by households before direct taxes; disposable income is personal income minus direct taxes.")
    para(pdf, "**5. The three methods.** The product method adds the value added by every producing unit. The income method adds rent, wages, interest and profit. "
              "The expenditure method adds consumption, investment, government spending and net exports. All three should give the same total.")
    para(pdf, "**6. Difficulties of measurement.** Double counting, the problem of imputing the value of self-consumed output, the unorganised and informal sector, "
              "non-monetary transactions, the treatment of illegal income, and the understatement of services in a poor country. In India the Central Statistical Office compiles the estimates.")
    table(pdf, ["Concept", "Formula"],
          [["GDP at market price", "value of final goods and services within the country"],
           ["GNP", "GDP + net factor income from abroad"],
           ["NNP at factor cost (national income)", "GNP - depreciation - indirect taxes + subsidies"],
           ["Per capita income", "national income / population"],
           ["Disposable income", "personal income - direct taxes"]],
          [70, 110])
    para(pdf, "**Conclusion.** National income is a rough but indispensable measure. It tells us how much a nation produces, not how fairly it is shared - "
              "which is why it must always be read together with distribution and with the human development index.")
    trick(pdf, "The ladder: **GDP - GNP - NNP - PI - DI**. Add NFIA to go from domestic to national, subtract depreciation to go from gross to net. "
               "Methods: **P-I-E** - Product, Income, Expenditure.")

    question(pdf, "2", "10", "Explain the causes of poverty in India and the measures taken to reduce it.", S)
    para(pdf, "**Introduction.** Poverty is a condition in which a person is unable to satisfy the minimum needs of life. India measures it by a poverty line based on a minimum calorie requirement, "
              "and the Tendulkar and Rangarajan committees have fixed different lines since 2009.")
    para(pdf, "**1. Poverty and its types.** Absolute poverty is income below the minimum needed for food, clothing and shelter. Relative poverty is a comparison of incomes within a society. "
              "The two official categories are the below poverty line and the above poverty line households.")
    para(pdf, "**2. Causes - population and unemployment.** A rapidly growing population divides a slow-growing output among more people, and unemployment and underemployment keep incomes low. "
              "Disguised unemployment in agriculture holds down productivity.")
    para(pdf, "**3. Causes - agriculture and inequality.** Low agricultural productivity, dependence on the monsoon, small holdings, and the absence of irrigation keep rural incomes low. "
              "An unequal distribution of land, assets and education keeps the gains of growth in a few hands.")
    para(pdf, "**4. Causes - inflation and social infrastructure.** Rising prices of food reduce the real income of the poor first. Poor health, illiteracy and a lack of skills keep families in poverty across generations.")
    para(pdf, "**5. Measures - growth and employment.** Rapid growth of national income, the green revolution, and employment programmes such as the Mahatma Gandhi National Rural Employment Guarantee Act of 2005, "
              "which guarantees a hundred days of work to a rural household.")
    para(pdf, "**6. Measures - direct anti-poverty programmes and in Telangana.** The public distribution system, the Antyodaya Anna Yojana, the National Food Security Act, old-age pensions, and the Pradhan Mantri Awas Yojana. "
              "Telangana's Rythu Bandhu investment support, Rythu Bima insurance, Kalyana Lakshmi, the KCR Kit, double-bedroom housing, Mission Bhagiratha for drinking water, and Aasara pensions are examples of the same approach: "
              "transfer income to the poor, build their assets, and insure them against shocks.")
    para(pdf, "**Conclusion.** Poverty has fallen in India, from about 45 per cent in 1993-94 to about 22 per cent by 2011-12 on the Tendulkar line, but it has not disappeared. "
              "Growth is necessary but not sufficient; the state must also build capability through health, education and skills.")
    trick(pdf, "Causes: **PUAIIS** - Population, Unemployment, Agriculture, Inequality, Inflation, Social infrastructure. "
               "Measures: **G-E-L-F-H-D-S** - Growth, Employment, Land reform, Food security, Health, Direct transfer, Skills.")

    question(pdf, "3", "10", "Explain the types of unemployment in India and the remedies.", S)
    para(pdf, "**Introduction.** Unemployment exists when a person who is able and willing to work at the going wage cannot find work. India's unemployment is mostly rural, "
              "mostly informal, and mostly invisible in the official figures.")
    para(pdf, "**1. Disguised unemployment.** More people work on a job than are needed; in a family farm of two acres, five people may work where three would produce the same output. "
              "Removing the extra two would not reduce output, so their marginal productivity is zero. India has this on a large scale in agriculture.")
    para(pdf, "**2. Seasonal unemployment.** Farm work is seasonal, so a cultivator may be busy for six months and idle for six. It is characteristic of agriculture and of seasonal industries such as sugar.")
    para(pdf, "**3. Structural and technological unemployment.** Structural unemployment arises from a change in the structure of the economy - a declining industry throws its workers out. "
              "Technological unemployment arises when machines replace workers.")
    para(pdf, "**4. Frictional and cyclical unemployment.** Frictional unemployment is the short gap between one job and the next, and is normal in any economy. "
              "Cyclical unemployment arises in a recession, when demand falls and firms cut jobs.")
    para(pdf, "**5. Educated and casual unemployment.** Educated unemployment is unemployment among degree-holders whose qualifications do not match the available jobs. "
              "Casual unemployment refers to daily-wage workers who find work only on some days. India's Periodic Labour Force Survey reports both.")
    para(pdf, "**6. Remedies.** Rapid growth with an emphasis on labour-intensive manufacturing, the development of small and medium enterprises, irrigation and multiple cropping to reduce seasonal idleness, "
              "skill development, the expansion of rural non-farm employment, employment guarantee schemes, and population control. In Telangana, industrial parks, IT and pharma clusters, and the T-Hub start-up ecosystem "
              "are attempts to create non-farm jobs.")
    para(pdf, "**Conclusion.** India's unemployment is not only a shortage of jobs but a mismatch between the work people have and the work the economy needs. "
              "Growth must therefore be complemented by skills, and skills by jobs.")
    trick(pdf, "Types: **D-S-S-T-F-C-E-C** - Disguised, Seasonal, Structural, Technological, Frictional, Cyclical, Educated, Casual. "
               "One line to write first: disguised unemployment means **zero marginal productivity**.")

    subject_page(pdf, S, "02", "PLANNING AND THE REAL SECTORS",
                 "Planning, agriculture, industry and services - four essays that cover units 4 to 7.")

    question(pdf, "4", "10", "Explain economic planning in India. Compare the Planning Commission with NITI Aayog.", S)
    para(pdf, "**Introduction.** India adopted economic planning to achieve rapid growth with social justice. The Planning Commission was set up on 15 March 1950 by a cabinet resolution; "
              "it was replaced by NITI Aayog on 1 January 2015. Both are non-constitutional and non-statutory bodies.")
    para(pdf, "**1. Why India planned.** A newly independent economy needed to break the vicious circle of poverty, raise saving and investment, and develop agriculture and industry together. "
              "Planning allocated scarce resources by priority instead of leaving everything to the market.")
    para(pdf, "**2. The Planning Commission.** Chaired by the Prime Minister with a Deputy Chairman, it prepared the five-year plans from 1951 to 2017, allocated funds to states and approved schemes. "
              "It worked from the top down and was criticised as a super cabinet.")
    para(pdf, "**3. The plans.** The first plan of 1951-56 concentrated on agriculture; the second of 1956-61 on heavy industry under the Mahalanobis model; the fifth introduced Garibi Hatao; "
              "and the twelfth of 2012-17 was the last, after which planning was replaced by NITI Aayog's vision and strategy documents.")
    para(pdf, "**4. Structure of NITI Aayog.** The Prime Minister is the chairperson; the Vice-Chairperson, appointed by the Prime Minister, runs it; a CEO is appointed for a fixed term; "
              "and the Governing Council includes all chief ministers and lieutenant governors. It has full-time and part-time members and regional councils.")
    para(pdf, "**5. Functions of NITI Aayog.** It is a policy think tank. It prepares a fifteen-year vision, a seven-year strategy and a three-year action agenda; it promotes cooperative federalism through the Governing Council; "
              "it runs the Aspirational Districts Programme; it publishes indices on health, education, innovation and the sustainable development goals; and it monitors schemes through the Development Monitoring and Evaluation Office.")
    para(pdf, "**6. The differences.** The Commission allocated funds; NITI Aayog does not - allocation lies with the Finance Ministry. The Commission was top-down; NITI Aayog is bottom-up. "
              "The Commission treated states as subordinates; NITI Aayog treats them as partners. The Commission made plans; NITI Aayog makes policy. The Commission measured input; NITI Aayog measures outcome.")
    table(pdf, ["Basis", "Planning Commission, 1950", "NITI Aayog, 2015"],
          [["Nature", "Allocator of funds", "Think tank, advisory"],
           ["Approach", "Top-down", "Bottom-up, consultative"],
           ["Output", "Five-year plans", "Vision, strategy, indices"],
           ["States", "Limited role", "Governing Council of all CMs"],
           ["Funds", "Allocated to states", "No allocation power"]],
          [34, 72, 74])
    para(pdf, "**Conclusion.** Planning in India moved from a centralised allocator to a policy laboratory. NITI Aayog's value lies in ideas, indices and consensus rather than in money - "
              "which is also its weakness, since its advice is not binding.")
    trick(pdf, "Two dates: **15 March 1950** and **1 January 2015**. Two contrasts: the Commission **allocated funds**, NITI Aayog **does not**; the Commission was **top-down**, "
               "NITI Aayog is **bottom-up**. Structure: PM, Vice-Chair, CEO, Governing Council.")

    question(pdf, "5", "10", "Explain the role of agriculture in the Indian economy and its main problems.", S)
    para(pdf, "**Introduction.** Agriculture is the largest source of livelihood in India. It provides food, employment, raw material and export earnings, and it is the backbone of the rural economy, "
              "although its share of national income has fallen sharply.")
    para(pdf, "**1. Employment and food security.** Agriculture supports nearly 45 per cent of the workforce although its share of gross value added has fallen to about 15 to 18 per cent. "
              "That gap is itself the problem: too many people share too little output. It feeds a population of 1.4 billion.")
    para(pdf, "**2. Raw material and market.** It supplies cotton, sugarcane, jute, oilseeds and milk to industry, and it buys fertiliser, tractors, pumps and pesticides from industry. "
              "Agricultural exports of rice, spices, cotton, tea and meat earn foreign exchange, and food prices drive inflation.")
    para(pdf, "**3. The green revolution.** From 1966-67 India adopted high-yielding varieties, irrigation, fertilisers and machinery, associated with M.S. Swaminathan. "
              "Wheat output rose sharply in Punjab, Haryana and western Uttar Pradesh, and India moved from import dependence to self-sufficiency - but unevenly, by region and by crop.")
    para(pdf, "**4. Structural problems.** Small and fragmented holdings, with over 85 per cent of farmers holding less than two hectares; dependence on the monsoon with about half the cropped area unirrigated; "
              "low productivity per hectare and per worker; poor storage and marketing, with middlemen taking a large share; and soil degradation with falling groundwater.")
    para(pdf, "**5. Economic problems.** Indebtedness, because institutional credit is inadequate and moneylenders charge high interest; volatile prices, because a good harvest can cause a price crash; "
              "a low share in the consumer's rupee; inadequate public investment in irrigation and research; and climate risk from drought, flood and unseasonal rain.")
    para(pdf, "**6. Measures.** The minimum support price recommended by the Commission for Agricultural Costs and Prices; irrigation through the Pradhan Mantri Krishi Sinchayee Yojana; "
              "credit through Kisan Credit Cards; the Pradhan Mantri Fasal Bima Yojana for insurance; the electronic National Agriculture Market of 2016 for marketing; soil health cards; crop diversification; "
              "food processing; and Telangana's Rythu Bandhu investment support and Mission Kakatiya tank restoration.")
    para(pdf, "**Conclusion.** Agriculture must grow faster while employing fewer people: productivity must rise and workers must move to industry and services. Investment in irrigation, credit, insurance and markets is the way.")
    trick(pdf, "Role: **3 R's** - Revenue, Raw material, Rural employment. Problems: **SMALL-FARM** - Small holdings, Monsoon, Adequate credit missing, Low productivity, Land and markets, "
               "Fragile climate, Addiction to debt.")

    question(pdf, "6", "10", "Explain the role of the industrial sector and the problems of small-scale industries.", S)
    para(pdf, "**Introduction.** Industry transforms raw material into goods of higher value. It creates employment, raises income and supplies inputs to agriculture, and in India the industrial sector includes "
              "large factories as well as the micro, small and medium enterprises that employ the largest number of people after farming.")
    para(pdf, "**1. Value addition.** Industry turns cotton into cloth, iron into machines and milk into powder. Each step raises the price of the final product and allows the economy to grow beyond what the land can produce.")
    para(pdf, "**2. Employment and entrepreneurship.** MSMEs contribute roughly thirty per cent of gross domestic product and about forty-five per cent of exports, and employ more people than large factories. "
              "They are the seedbed of entrepreneurship and the ladder by which a worker becomes an owner.")
    para(pdf, "**3. Modernisation and self-reliance.** Industry produces machines, fertilisers, steel, cement, medicines and electronics, and supplies defence equipment. Make in India, launched in 2014, "
              "aims to raise the share of manufacturing and create jobs; Atmanirbhar Bharat, 2020, aims to reduce import dependence.")
    para(pdf, "**4. Problems of finance and inputs.** Scarcity of capital, because banks hesitate to lend without collateral; high cost of raw material; obsolete machinery; irregular power; and poor infrastructure.")
    para(pdf, "**5. Problems of marketing and labour.** Weak marketing and dependence on middlemen; competition from large firms and cheap imports; delayed payments from buyers; shortage of skilled labour; "
              "and a heavy burden of licences and inspections.")
    para(pdf, "**6. Measures.** Credit through the credit guarantee scheme and the Mudra Yojana, with its Shishu, Kishor and Tarun tiers; technology support through tool rooms and technology centres; "
              "marketing support through the public procurement policy reserving twenty-five per cent of government purchases for micro and small enterprises and through the GeM portal; industrial estates and clusters; "
              "Skill India; and simplification of registration through Udyam.")
    para(pdf, "**Conclusion.** Small industry is the spine of employment: big plants are few, small units are everywhere. Its problems are of finance, technology and market access, so policy must feed it, upgrade it and link it to the national market.")
    trick(pdf, "Problems: **FMTHS** - Finance, Material, Technology, Human skill, Selling. "
               "Measures: **CTSIS** - Credit, Technology, Selling, Infrastructure, Skill.")

    question(pdf, "7", "10", "Explain the importance and problems of the tertiary sector in India.", S)
    para(pdf, "**Introduction.** The tertiary or service sector provides services rather than goods - trade, transport, communication, banking, insurance, education, health, tourism and information technology. "
              "It is now the largest sector of the Indian economy and the fastest growing.")
    para(pdf, "**1. Composition.** Trade, hotels and restaurants; transport, storage and communication; banking and insurance; real estate and professional services; public administration and defence; education and health; and information technology.")
    para(pdf, "**2. Growth engine.** Services contribute more than half of gross value added and have grown faster than agriculture and industry; India's growth after 1991 was largely services-led, "
              "and services need less capital and more education than manufacturing.")
    para(pdf, "**3. Employment and exports.** Services employ a large and growing share of workers in trade, transport and information technology, and software exports are among India's largest foreign-exchange earners. "
              "Telecommunications, insurance and banking have attracted foreign investment.")
    para(pdf, "**4. Support to the other sectors.** Banks finance farmers, transport moves crops to markets, cold storage reduces waste, and information technology improves logistics. Agriculture and industry both run on services.")
    para(pdf, "**5. Problems.** Low productivity in informal services, where a large share of workers are in petty trade; shortage of skills for high-value services; a digital divide in broadband and smartphones; "
              "jobless growth, because services are capital- and skill-intensive; and the enclave character of Indian services, with the information technology boom concentrated in a few cities.")
    para(pdf, "**6. Measures.** Skill India and apprenticeships, Digital India and rural broadband, Startup India and ease of doing business, tourism development, the goods and services tax to create one market, "
              "and negotiated access to foreign markets through the World Trade Organisation.")
    para(pdf, "**Conclusion.** India's structure has shifted from agriculture to services, skipping the classic manufacturing stage. That brings growth but not enough jobs. "
              "The task now is to make services productive, inclusive and job-rich.")
    trick(pdf, "Importance: **G-E-S-S** - Growth, Employment and exports, Support to other sectors, Skill and soft power. "
               "One line: agriculture lost its share, industry missed the bus, services took the wheel - but the seats are few.")

    subject_page(pdf, S, "03", "FOREIGN SECTOR, ENVIRONMENT AND TELANGANA",
                 "Units 8, 9 and 10. One essay usually comes from here, and the Telangana essay is the most predictable of all.")

    question(pdf, "8", "10", "Explain the structure of India's balance of payments and the main features of its foreign trade.", S)
    para(pdf, "**Introduction.** The balance of payments is a systematic record of all economic transactions between a country and the rest of the world in one year. It has two accounts, the current account and the capital account, and it must always balance.")
    para(pdf, "**1. The current account.** It records visible trade in goods and invisible trade in services, income and transfers. The balance of trade is exports of goods minus imports of goods; India runs a large trade deficit because it imports crude oil, gold, electronics and coal.")
    para(pdf, "**2. The capital account.** It records foreign direct investment, foreign portfolio investment, external commercial borrowing, NRI deposits and changes in foreign exchange reserves. A surplus here finances a current account deficit.")
    para(pdf, "**3. India's trade - exports.** Petroleum products, gems and jewellery, engineering goods, pharmaceuticals, electronics, textiles, rice and meat. Services, especially software, earn more in net terms than goods.")
    para(pdf, "**4. India's trade - imports and partners.** Crude oil, gold, electronics, machinery, coal and edible oil. The main trading partners are the United States, the United Arab Emirates, China, Saudi Arabia and Singapore.")
    para(pdf, "**5. Policy.** The foreign trade policy is issued by the Directorate General of Foreign Trade; special economic zones under the 2005 Act give duty-free imports and tax holidays; incentives include advance authorisation and the export promotion capital goods scheme; "
              "and Make in India and the production-linked incentive schemes aim to cut import dependence.")
    para(pdf, "**6. Exchange rate and reserves.** India moved from a fixed to a managed float in 1993, after the crisis of 1991 and the liberalised exchange rate management system. The Reserve Bank intervenes to smooth volatility. "
              "Foreign exchange reserves give import cover and stability, and the Foreign Exchange Management Act of 1999 replaced FERA and made the rupee convertible on the current account.")
    para(pdf, "**Conclusion.** India's balance of payments moved from crisis in 1991 to comfort with large reserves. The task now is to grow exports of goods, keep the current account deficit manageable and attract stable direct investment rather than volatile flows.")
    trick(pdf, "**BoP = CA + KA**: Current Account (goods, services, income, transfers) and Capital Account (FDI, FPI, loans, reserves). "
               "Goods are visible and give the trade balance; services are invisible and give the invisibles balance.")

    question(pdf, "9", "10", "What is environmental economics? Explain pollution, its causes and the measures for sustainable development.", S)
    para(pdf, "**Introduction.** Environmental economics studies the economic causes of environmental damage and the economic instruments to control it. It treats clean air and water as scarce resources with a cost, "
              "and pollution as a market failure - a negative externality not paid for by the producer.")
    para(pdf, "**1. Negative externality.** When a factory pollutes a river, the cost falls on the fishermen and the people downstream, not on the factory. The social cost is not in the private cost, so the factory over-produces pollution.")
    para(pdf, "**2. Common property resources.** Air, rivers, forests and grazing land are common property. Each user takes the full benefit of over-use but shares the loss, which produces the tragedy of the commons.")
    para(pdf, "**3. Kinds of pollution.** Air pollution from vehicles and industry, water pollution from sewage and effluent, land pollution from solid waste and plastic, noise pollution and thermal pollution. "
              "In India urban air pollution and groundwater depletion are the most severe.")
    para(pdf, "**4. Economic instruments.** A Pigouvian tax equal to the pollution cost; cap and trade, a limit on total emissions with tradable permits; subsidies for clean technology; deposit and refund schemes; "
              "and liability rules, under which the polluter pays. The polluter pays principle and the precautionary principle are recognised in Indian law.")
    para(pdf, "**5. Administrative measures in India.** The Water Act of 1974, the Air Act of 1981, the Environment Protection Act of 1986 after Bhopal, the National Green Tribunal of 2010, and the Central and State Pollution Control Boards. "
              "Programmes include Swachh Bharat, Namami Gange and the National Clean Air Programme, and in Telangana Mission Kakatiya and Haritha Haram.")
    para(pdf, "**6. Sustainable development.** The Brundtland Commission of 1987 defined it as development that meets the needs of the present without compromising the ability of future generations to meet their own needs. "
              "It rests on three pillars - economic, social and environmental - and on the Rio declaration of 1992, the Paris Agreement of 2015 and the Sustainable Development Goals.")
    para(pdf, "**Conclusion.** Growth that destroys its own resource base is not growth at all. The answer is not to stop production but to price pollution properly. We have not inherited the earth from our ancestors; we have borrowed it from our children.")
    trick(pdf, "Instruments: **T-C-S-L** - Tax, Cap and trade, Subsidy, Liability. "
               "Definition to quote exactly: Brundtland, 1987 - needs of the present without compromising future generations.")

    question(pdf, "10", "10", "Describe the main features of the Telangana economy and its development programmes.", S)
    para(pdf, "**Introduction.** Telangana was formed on 2 June 2014 as the twenty-ninth state, a landlocked state on the Deccan plateau. Its economy is largely agrarian but its services and industry are growing fast, "
              "and its stated aim is a Bangaru Telangana.")
    para(pdf, "**1. Growth.** Telangana's gross state domestic product has grown faster than the national average since 2014, per capita income has risen, and own tax revenue from stamps, registration, excise and the goods and services tax is strong. "
              "Hyderabad contributes a large share of output.")
    para(pdf, "**2. Sectoral structure.** Agriculture employs a large share of the workforce but contributes a smaller share of output; industry includes pharmaceuticals, cement, textiles, automobiles and food processing; "
              "services include information technology, biotechnology, tourism, finance, health and education. The state is a major pharmaceutical hub.")
    para(pdf, "**3. Agriculture and irrigation.** Rice is the main crop, with cotton, maize, turmeric, chillies and mangoes. Mission Kakatiya restored tanks, Mission Bhagiratha supplies piped drinking water, "
              "and the Kaleshwaram and Palamuru-Ranga Reddy lift irrigation projects brought water to new areas. Rythu Bandhu gives investment support of ten thousand rupees an acre a year, and Rythu Bima gives life insurance.")
    para(pdf, "**4. Welfare programmes.** Kalyana Lakshmi and Shaadi Mubarak for marriage assistance, the KCR Kit for mothers and newborns, Aarogyasri health cover, two-bedroom housing for the poor, "
              "residential Gurukul schools, fee reimbursement and Aasara pensions. Haritha Haram is a large tree-plantation programme.")
    para(pdf, "**5. Industry and infrastructure.** The single-window clearance system TS-iPASS, the incubators T-Hub and WE-Hub, the prototyping centre T-Works, the Hyderabad Metro, the outer ring road, "
              "textile parks and food processing parks.")
    para(pdf, "**6. Challenges.** Dependence on rain-fed agriculture, rural unemployment, regional imbalance within the state, water disputes with Andhra Pradesh, urban congestion in Hyderabad, skill gaps, "
              "and the fiscal pressure of large welfare spending. The task is to convert welfare into capability through health, education and skills.")
    para(pdf, "**Conclusion.** Telangana has moved from a new state to a fast-growing state, on the strength of irrigation, welfare and an industry-friendly policy. "
              "Its test is whether growth reaches the farmer, the student and the worker, and not only the city.")
    trick(pdf, "Programmes: **M-K-B-R-K-K** - Mission Kakatiya, Kaleshwaram, Bhagiratha, Rythu Bandhu, Kalyana Lakshmi, KCR Kit. "
               "One line: water in the field, money in the hand, jobs in the town.")

    subject_page(pdf, S, "04", "FIVE-MARK ANSWERS",
                 "Eighteen to twenty lines. These cover the small units that rarely get a ten-mark question but always get a five-mark one.")
    qa5 = [
        ("Explain the difference between economic growth and economic development.",
         "Economic growth is a quantitative increase in national income or output; economic development is a qualitative improvement in the well-being of the people, including health, education, "
         "life expectancy and the reduction of poverty and inequality. Growth is measured by gross domestic product; development is measured by the human development index and similar measures. "
         "Growth is a means; development is the end. A country can grow without developing, if the gains go to a few."),
        ("Explain the theory of demographic transition.",
         "The theory describes the shift of a population from high birth and death rates to low birth and death rates in four stages. In the first stage both rates are high, so population is stable. "
         "In the second the death rate falls because of better medicine and food, while the birth rate stays high, so population grows fast. In the third the birth rate falls and growth slows. "
         "In the fourth both are low and the population is stable again. India is in the third stage."),
        ("What is human resource development? Why is it important?",
         "Human resource development is the process of improving the knowledge, skills, health and capabilities of people so that they can contribute to production and share its benefits. "
         "It includes education, training, health care and nutrition. It is important because a country's real wealth is its people; investment in people raises productivity, reduces poverty, "
         "improves the quality of life and is the surest route to development."),
        ("Explain the Mahalanobis model.",
         "The Mahalanobis model, adopted for the second five-year plan of 1956-61, gave priority to heavy industry - steel, machinery, power - because capital goods create the capacity to produce consumer goods "
         "in the future. It was based on the idea that a poor country must build its capital base first. It succeeded in creating industrial capacity but neglected agriculture and consumer goods in the short run, "
         "and it required large imports and foreign exchange."),
        ("Explain the green revolution and its effects.",
         "The green revolution, from 1966-67, introduced high-yielding varieties of wheat and rice, together with irrigation, fertilisers, pesticides, credit and mechanisation, and was associated with "
         "M.S. Swaminathan and Norman Borlaug. It made India self-sufficient in food grain and raised farm incomes in Punjab, Haryana and western Uttar Pradesh. Its weaknesses were regional imbalance, "
         "the neglect of coarse cereals and pulses, soil and water degradation, and a widening gap between rich and poor farmers."),
        ("What is the MSME sector? State its importance.",
         "Micro, small and medium enterprises are defined by their investment in plant and machinery and by turnover. They contribute about thirty per cent of gross domestic product and about forty-five per cent "
         "of exports, and employ more people than large factories. They are labour-intensive, adaptable, and a nursery of entrepreneurship and of skills, and they spread industry to small towns. "
         "Their problems are credit, technology and marketing."),
        ("Explain the importance of the service sector.",
         "Services contribute more than half of India's gross value added and have grown faster than agriculture and industry, so they have been the engine of growth since 1991. "
         "They employ a growing share of workers, earn foreign exchange through software exports, attract foreign investment, and support the other sectors through banking, transport, cold storage and logistics. "
         "Their weakness is jobless growth and the concentration of high-value services in a few cities."),
        ("Explain the special economic zones.",
         "A special economic zone is a defined area within a country that is treated as foreign territory for trade and tariff purposes. Goods enter and leave duty free, and units inside receive tax holidays, "
         "simplified procedures and better infrastructure. The aim is to attract foreign investment, boost exports and create employment. India's zones are governed by the SEZ Act of 2005. "
         "Critics point to revenue loss, the diversion of existing firms and land acquisition problems."),
    ]
    for i, (q, a) in enumerate(qa5, start=11):
        question(pdf, str(i), "5", q, S)
        para(pdf, a)

    subject_page(pdf, S, "05", "TWO-MARK QUESTIONS AND THE FORMULA SHEET",
                 "Definitions in one line, and every formula in one place.")
    one_liners(pdf, [
        ("What is national income?", "The money value of all final goods and services produced in a country in one year."),
        ("What is GDP?", "The market value of all final goods and services produced within the domestic territory of a country in a year."),
        ("What is GNP?", "Gross domestic product plus net factor income from abroad."),
        ("What is NNP?", "Gross national product minus depreciation."),
        ("What is per capita income?", "National income divided by population."),
        ("What is disposable income?", "Personal income minus direct taxes."),
        ("What is NFIA?", "Net factor income from abroad - income of residents from abroad minus income of foreigners at home."),
        ("What is depreciation?", "The fall in the value of fixed capital due to use and time."),
        ("What is double counting?", "Counting the value of intermediate goods twice in measuring national income."),
        ("What is the poverty line?", "The level of consumption expenditure needed to buy a minimum calorie requirement."),
        ("What is absolute poverty?", "A condition in which income is below the minimum needed for food, clothing and shelter."),
        ("What is the HDI?", "The human development index, which combines life expectancy, education and income."),
        ("What is disguised unemployment?", "More people working than are needed, with zero marginal productivity."),
        ("What is seasonal unemployment?", "Unemployment during part of the year because the work is seasonal."),
        ("What is structural unemployment?", "Unemployment caused by a change in the structure of the economy."),
        ("What is frictional unemployment?", "Short-term unemployment between one job and another."),
        ("What is the Planning Commission?", "The body set up on 15 March 1950 to prepare five-year plans; replaced by NITI Aayog in 2015."),
        ("What is NITI Aayog?", "The National Institution for Transforming India, established on 1 January 2015 as a policy think tank."),
        ("What is the Mahalanobis model?", "The model of the second plan, giving priority to heavy industry."),
        ("What is the green revolution?", "The increase in food production from high-yielding varieties and modern inputs from 1966-67."),
        ("What is MSP?", "Minimum support price - the price at which the government guarantees to buy a crop."),
        ("What is the CACP?", "The Commission for Agricultural Costs and Prices, which recommends the minimum support price."),
        ("What is e-NAM?", "The electronic National Agriculture Market, a pan-India electronic trading portal for agricultural produce."),
        ("What is an MSME?", "A micro, small or medium enterprise, defined by investment and turnover."),
        ("What is the tertiary sector?", "The sector that provides services rather than goods."),
        ("What is the balance of payments?", "A record of all economic transactions between a country and the rest of the world in a year."),
        ("What is the balance of trade?", "Exports of goods minus imports of goods."),
        ("What is a trade deficit?", "A situation in which imports of goods exceed exports of goods."),
        ("What is FDI?", "Foreign direct investment - investment that gives the investor control of a business."),
        ("What is an SEZ?", "A special economic zone with duty-free trade and tax concessions for export production."),
        ("What is sustainable development?", "Development that meets present needs without compromising the ability of future generations to meet theirs."),
        ("What is a negative externality?", "A cost imposed on others which the producer does not pay."),
        ("What is the polluter pays principle?", "The principle that the party causing pollution must bear the cost of controlling and cleaning it."),
        ("What is the tragedy of the commons?", "Over-use of a shared resource because each user takes the full benefit and shares the loss."),
        ("What is GSDP?", "Gross state domestic product - the value of goods and services produced within a state."),
    ], wq=64, size=8.3)

    h2(pdf, "The formula sheet", S)
    table(pdf, ["Item", "Formula"],
          [["GNP", "GDP + net factor income from abroad"],
           ["NNP at factor cost", "GNP - depreciation - indirect taxes + subsidies"],
           ["Per capita income", "national income / population"],
           ["Growth rate", "(current year - previous year) / previous year x 100"],
           ["Balance of trade", "exports of goods - imports of goods"],
           ["Current account balance", "trade balance + invisibles balance"],
           ["Balance of payments", "current account + capital account (must be zero)"],
           ["Contribution to GDP", "(sector output / total output) x 100"]],
          [58, 122])

    words(pdf, [("Per capita", "per person"),
                ("Externality", "a cost or benefit that falls on someone not party to the transaction"),
                ("Subsidy", "a payment by the government to reduce the cost of a good or service"),
                ("Imputing", "estimating a value for something that has no market price"),
                ("Invisible trade", "trade in services rather than goods"),
                ("Remittance", "money sent home by a worker abroad"),
                ("Managed float", "an exchange rate decided by the market but smoothed by the central bank"),
                ("Import cover", "the number of months of imports that reserves can pay for"),
                ("Depletion", "exhaustion of a natural resource"),
                ("Bifurcation", "a division into two parts")])

    pdf.output(os.path.join(OUT, "04_Economics.pdf"))
    print("economics ok")


if __name__ == "__main__":
    main()
