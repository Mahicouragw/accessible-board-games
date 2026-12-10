# -*- coding: utf-8 -*-
"""00 - MASTER PLANNER + marks map."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import *

OUT = os.path.join(HERE, "pdf")
FOOT = "TS Inter 2nd Year 2027  |  Planner and marks map"


def main():
    os.makedirs(OUT, exist_ok=True)
    pdf = make_pdf("Planner", "Day plan and marks map")
    cover(pdf, "planner", "PLANNER &\nMARKS MAP",
          "76 days from 10 December 2026 to the Telugu paper on 25 February 2027 - and where every mark in the paper comes from.",
          ["A six-block countdown with the exact job of each block",
           "Which chapter carries which marks, in all five papers",
           "The official Telugu paper design, question by question",
           "The 60-second list to read on the morning of each paper"],
          ["The countdown", "Day by day (20 days)", "Marks map: Accountancy", "Marks map: Commerce theory",
           "Marks map: Civics and Economics", "Marks map: Telugu (official design)",
           "Marks map: English", "The last seven days"])

    # ---------- countdown ----------
    subject_page(pdf, "planner", "01", "THE COUNTDOWN - SIX BLOCKS",
                 "Telugu is the first paper: 25 February 2027. That is 76 days. Each block has one job only.")
    table(pdf, ["Block", "Dates", "The one job of this block"],
          [["1", "10-20 Dec 2026", "The five high-priority answers in each subject. Read one section of these PDFs a day, then write it once. No revision, no memorising."],
           ["2", "21 Dec-5 Jan", "One model paper per subject, closed book, timed. Mark it yourself the same evening."],
           ["3", "6-20 Jan", "Only the big problems: admission and retirement of a partner, depreciation, consignment, not-for-profit. One problem a day."],
           ["4", "21 Jan-5 Feb", "The fixed marks: padyalu, chandassu, alankaras, sandhulu, letter, dialogue, annotations."],
           ["5", "6-20 Feb", "Rapid revision, one subject a day on a five-day wheel. Nothing new."],
           ["Final", "21-24 Feb", "Telugu only. Six poems, six prose lessons, chandassu, alankaras, sandhulu. Sleep by ten."]],
          [14, 34, 132])
    trick(pdf, "One page, one pen, one sitting. Reading five PDFs is not studying; writing one answer is. "
               "If you have only 20 minutes, do the **memory-trick boxes** only - they are the skeleton of every answer.")

    # ---------- day-by-day boot camp ----------
    subject_page(pdf, "planner", "01b", "DAY BY DAY - THE TWENTY-DAY CORE",
                 "One sitting a day, about three hours. Each day names the exact section of this set to open, write, and close.")
    table(pdf, ["Day", "Open", "Write this, closed book"],
          [["1", "Telugu 01-02", "The 16-question design from memory, then all six poets"],
           ["2", "Telugu 03", "Sri Krishna Rayabharam essay + both padyalu with pratipadartham"],
           ["3", "Telugu 04", "Bhageeratha essay + both padyalu; the six one-liners"],
           ["4", "Telugu 05", "Jnanabodha: the seven neetis + both padyalu"],
           ["5", "Telugu 06-07", "Dundubhi essay + two padyalu; Kokila seven beats"],
           ["6", "Telugu 08-09", "Aadapillalantene six points; the six prose summaries"],
           ["7", "Telugu 10-12", "Yatraarachana passport answer; chandassu table; eight alankaras"],
           ["8", "Telugu 13-16", "Sandhulu table, sankshiptikarana rules, bhashabhagalu; exam-day plan"],
           ["9", "English 01", "The four annotation steps, then six annotations from memory"],
           ["10", "English 02-04", "Two story essays, one poetry theme, one prose essay"],
           ["11", "English 05-06", "Letter format, CV format, one-word substitutes list"],
           ["12", "Accounts 01-03", "Admission capital accounts; goodwill three methods"],
           ["13", "Accounts 04-05", "Retirement three steps; depreciation three methods"],
           ["14", "Accounts 06-08", "Consignment, joint venture, final accounts of a company"],
           ["15", "Commerce 01-03", "Financial markets, stock exchange and SEBI, banking"],
           ["16", "Commerce 04-06", "Insurance, Fayol fourteen, POSDCORB"],
           ["17", "Civics 01-04", "Constitution, Preamble, Fundamental Rights, DPSP"],
           ["18", "Civics 05-08", "President, Parliament, Supreme Court, Centre-State"],
           ["19", "Economics 01-04", "National income, planning, agriculture, industry"],
           ["20", "Economics 05-08", "Poverty, population, foreign trade, Telangana economy"]],
          [12, 46, 122], size=8.0)
    para(pdf, "**How to run one day.** Ten minutes: read the memory-trick box and the headings only. Sixty minutes: write the answer with the "
              "PDF closed, in the marks the paper gives. Ten minutes: open the PDF and correct in a different colour. "
              "Thirty minutes: write the one-liners and the word list from memory. That is three hours and it is enough.", size=8.6)
    trick(pdf, "If a day is missed, do not push the whole plan forward - do that day and the next on the same evening. "
               "The plan survives one missed day; it does not survive a missed week.")

    # ---------- marks maps ----------
    subject_page(pdf, "accountancy", "02", "MARKS MAP - ACCOUNTANCY (50 of the Commerce paper)",
                 "Accountancy is half of the Commerce paper. Learn the shapes of these six items and you have 50 marks.")
    one_liners(pdf, [
        ("Partnership - admission or retirement problem (Section D)", "20 marks. Nearly always asked. One problem, one method."),
        ("Depreciation, consignment or not-for-profit problem (Section E)", "10 marks. Depreciation appears most often."),
        ("Four 5-mark theory answers (Section F)", "20 marks. Causes of depreciation, consignment vs sale, receipts vs income, partnership deed."),
        ("Five 2-mark questions (Section G)", "10 marks. Obsolescence, depletion, goodwill, sacrificing ratio, entrance fee."),
    ], wq=104)
    h2(pdf, "The four things you must be able to write blind", "accountancy")
    numbered(pdf, [
        "Straight-line depreciation: (Cost - Scrap) / Life. Diminishing balance: a fixed rate on the **book value** each year.",
        "Sacrificing ratio = Old ratio - New ratio. Gaining ratio = New ratio - Old ratio. Always take them over the same denominator.",
        "Admission: revaluation account first, then partners' capital, then the balance sheet. Goodwill is shared by the **old partners in the sacrificing ratio**.",
        "Consignment: the consignor's profit is calculated only on the **sale proceeds of the goods sold**, and unsold stock is valued at cost plus proportionate expenses of the consignor only.",
    ])
    trick(pdf, "For every partnership problem write the **same six headings** on the answer sheet before you calculate: "
               "Old ratio, New ratio, Sacrifice, Revaluation, Capital, Balance sheet. Marks come for the headings.")

    subject_page(pdf, "commerce", "03", "MARKS MAP - COMMERCE THEORY (50 marks)",
                 "Commerce always asks from the same few chapters. These are the ones that repeat.")
    table(pdf, ["Chapter", "What is asked", "Priority"],
          [["Financial Markets", "Money market vs capital market, primary vs secondary", "Very high"],
           ["Stock Exchange", "Functions, SEBI, listing, BSE and NSE", "Very high"],
           ["Banking Services", "Primary and secondary functions, types of deposits, e-banking", "Very high"],
           ["Insurance Services", "Principles of insurance, types, reinsurance", "Very high"],
           ["Principles of Management", "Fayol's fourteen, Taylor vs Fayol", "Very high"],
           ["Functions of Management", "POSDCORB, planning, organising, staffing, control", "Very high"],
           ["Entrepreneurship", "Qualities and functions of an entrepreneur, role in the economy", "High"],
           ["Setting up a Business", "Steps, feasibility, forms of organisation", "High"],
           ["Internal Trade", "Wholesaler and retailer services, types of retail", "High"],
           ["International Trade", "Export procedure, documents, Incoterms, balance of trade", "High"]],
          [44, 108, 28])
    trick(pdf, "The ten chapters collapse into **four boxes**: money, risk, management, trade. "
               "Ask yourself before each answer: which box is this question in?")

    subject_page(pdf, "civics", "04", "MARKS MAP - CIVICS AND ECONOMICS",
                 "Both papers run 10 + 5 + 2. The 10-mark essay list is shorter than it looks - about thirty possible questions in the whole syllabus, and eighteen are in this PDF.")
    h2(pdf, "Civics - the ten that matter most", "civics")
    numbered(pdf, [
        "Salient features of the Constitution and the Preamble.",
        "Fundamental Rights (Articles 12-35) and the writs.",
        "Directive Principles of State Policy.",
        "President and Prime Minister - powers.",
        "Parliament - composition and powers, Money Bill.",
        "Supreme Court - jurisdiction and judicial review.",
        "Centre-State relations and the Finance Commission.",
        "Local government - 73rd and 74th Amendments and the Telangana Panchayat Raj Act.",
        "The Telangana movement and the AP Reorganisation Act, 2014.",
        "Terrorism and contemporary challenges.",
    ], size=8.9)
    h2(pdf, "Economics - the ten that matter most", "economics")
    numbered(pdf, [
        "National income - concepts and methods.",
        "Poverty - causes and measures.",
        "Unemployment - types and remedies.",
        "Planning and NITI Aayog.",
        "Agriculture - role and problems.",
        "Industry - role, MSME problems.",
        "Tertiary sector - importance.",
        "Balance of payments and foreign trade.",
        "Environmental economics and sustainable development.",
        "Telangana economy and welfare programmes.",
    ], size=8.9)
    trick(pdf, "Civics answers are judged on **Articles**, Economics answers on **definitions and directions**. "
               "A Civics answer without an article number is a half answer.")

    subject_page(pdf, "telugu", "05", "MARKS MAP - TELUGU (official board design)",
                 "This is the board's own question-paper design for second language Telugu, Paper II. Sixteen questions, 100 marks.")
    one_liners(pdf, [
        ("I. Two verses given, one with word-meanings and sense", "8 marks"),
        ("II. Poetry essay question, about 20 lines", "6 marks"),
        ("III. Prose essay question, about 20 lines", "6 marks"),
        ("IV. Two answers of 15 lines from Yatrarachana (non-detail)", "8 marks"),
        ("V. Two context explanations from poetry", "6 marks"),
        ("VI. Two context explanations from Yatrarachana", "6 marks"),
        ("VII. Two short answers on poetry", "4 marks"),
        ("VIII. Two short answers on prose", "4 marks"),
        ("IX. Six one-sentence answers from poetry", "6 marks"),
        ("X. Six one-sentence answers from prose", "6 marks"),
        ("XI. Chandassu - analyse one verse", "6 marks"),
        ("XII. Six one-sentence answers on chandassu", "6 marks"),
        ("XIII. Alankaras - analyse one", "6 marks"),
        ("XIV. Six one-sentence answers on alankaras", "6 marks"),
        ("XV. Sankshiptikarana - condense a passage", "6 marks"),
        ("XVI. Dialogue writing (5) and bhashabhagalu (8)", "13 marks"),
    ], wq=118)
    trick(pdf, "**44 of the 100 marks** come from the six lessons you can memorise - verses, context, short answers. "
               "**42 marks** come from grammar and composition. Only 12 come from free essays. "
               "That is why the verse list comes first in your revision.")

    subject_page(pdf, "english", "06", "MARKS MAP - ENGLISH",
                 "English rewards the predictable items. Learn the format of each and never lose those marks.")
    table(pdf, ["Item", "Marks", "Where it comes from"],
          [["Annotation of a quoted line", "4 each", "Poems and prose - about 2 x 4 = 8 marks, always from the prescribed lessons"],
           ["Short answer, about 100 words", "4 each", "Lessons, characters, themes"],
           ["Longer answer, 10-15 lines", "4-5 each", "Themes and messages of the stories and poems"],
           ["Letter writing", "5", "Complaint, request, invitation, application"],
           ["Dialogue / description / CV / note-making", "5", "Composition section"],
           ["Grammar - punctuation, one-word substitutes, idioms, verb patterns", "1-2 each", "Certain marks if the lists are learnt"],
           ["Reading comprehension", "variable", "Unseen passage - practice only"]],
          [56, 22, 102])
    trick(pdf, "Every annotation has four moves: **author, context, explanation, significance**. "
               "Write them in that order and you never lose more than a mark.")

    subject_page(pdf, "planner", "07", "THE LAST SEVEN DAYS - READ THIS IN SIXTY SECONDS",
                 "Print this page. On the morning of each paper, read only this.")
    h2(pdf, "Six numbers")
    bullets(pdf, [
        "**15 March 1950** Planning Commission; **1 January 2015** NITI Aayog.",
        "**58.32 : 41.68** asset split, AP Reorganisation Act 2014; state formed **2 June 2014**.",
        "**97 / 66 / 47** Union, State and Concurrent List subjects.",
        "**552 / 250** maximum strength, Lok Sabha and Rajya Sabha.",
        "**$1.87** Della's savings, **$21** the price of her hair.",
        "**42 per cent** - the share of central taxes given to states by the 14th Finance Commission.",
    ])
    h2(pdf, "Five names")
    bullets(pdf, [
        "**Fayol** - fourteen principles, father of administrative management.",
        "**Luther Gulick** - POSDCORB.",
        "**Schumpeter** - innovation, creative destruction.",
        "**Brundtland** - sustainable development, 1987.",
        "**Kodandaram** - Telangana Joint Action Committee.",
    ])
    h2(pdf, "The Telugu spine")
    bullets(pdf, [
        "**తిక్కన** - శ్రీకృష్ణ రాయబారం - కవిబ్రహ్మ.",
        "**మోతుకూరి పండరీనాథరావు** - భగీరథ ప్రయత్నం - 18వ శతాబ్ది.",
        "**వరకవి సిద్ధప్ప** - జ్ఞానబోధ - నీతులు.",
        "**గంగాపురం హనుమచ్ఛర్మ** - దుందుభి - 1925-1996.",
        "**కనపర్తి రామచంద్రాచార్యులు** - కోకిలా! ఓ కోకిలా!! - నైమిశారణ్యం.",
        "**నిసార్** - ఆడపిల్లలంటేనే - సుద్దాల.",
    ], telugu=False)
    trick(pdf, "In the hall, write the **numbers of the questions you know** in the margin first, then answer in order. "
               "That one habit stops the panic that quietly costs fifteen marks.")

    n = pdf.page_count if hasattr(pdf, "page_count") else None
    pdf.output(os.path.join(OUT, "00_Planner_and_Marks_Map.pdf"))
    print("planner ok")


if __name__ == "__main__":
    main()
