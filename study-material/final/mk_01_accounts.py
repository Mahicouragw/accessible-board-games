# -*- coding: utf-8 -*-
"""01 - ACCOUNTANCY: solved problems + theory."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import *

OUT = os.path.join(HERE, "pdf")
S = "accountancy"
FOOT = "TS Inter 2nd Year 2027  |  Accountancy - solved problems"


def main():
    os.makedirs(OUT, exist_ok=True)
    pdf = make_pdf("Accountancy", "High-priority solved problems and theory")
    cover(pdf, S, "ACCOUNTANCY\n50 MARKS", "Partnership, depreciation, consignment and not-for-profit - the four units that carry the whole Accountancy half of the Commerce paper.",
          ["Six fully worked problems with every working shown",
           "The theory answers the paper repeats: depreciation causes, consignment vs sale, receipts vs income",
           "Twenty two-mark questions with one-line answers",
           "Difficult words explained after each section"],
          ["1. How a partnership problem is marked (20 marks)",
           "2. Admission of a partner - full problem",
           "3. Retirement of a partner - full problem",
           "4. Goodwill - three methods with numbers",
           "5. Depreciation - theory and two problems",
           "6. Consignment - theory and a full problem",
           "7. Not-for-profit organisations - full problem",
           "8. Two-mark questions and difficult words"])

    # ================= 1. HOW IT IS MARKED =================
    subject_page(pdf, S, "01", "HOW A PARTNERSHIP PROBLEM IS MARKED",
                 "The examiner does not read your arithmetic first. He looks for the six headings below, then checks the totals. "
                 "Write them in this order every time and a slip in one figure costs you two marks, not twenty.")
    table(pdf, ["Step", "What you write", "Marks roughly"],
          [["1", "Old ratio, new ratio, sacrificing or gaining ratio - shown as fractions over a common denominator", "3"],
           ["2", "Revaluation account - Dr and Cr, then the profit or loss shared in the OLD ratio", "5"],
           ["3", "Goodwill - the treatment, and who receives it", "3"],
           ["4", "Partners' capital accounts - all adjustments in one place", "4"],
           ["5", "Balance sheet of the new firm", "4"],
           ["6", "Working notes numbered 1, 2, 3", "1"]],
          [12, 138, 30])
    h2(pdf, "The five rules that decide the marks", S)
    numbered(pdf, [
        "**Revaluation profit and loss is always shared by the OLD partners in the OLD ratio**, because the revaluation is of the assets they already own.",
        "**Goodwill brought in by the new partner goes to the old partners in the SACRIFICING ratio**, not the old ratio - the two are the same only when the new partner takes his share equally from everyone.",
        "**Reserves and accumulated profits are transferred to the old partners in the old ratio.** A debit balance of profit and loss account is also divided in the old ratio.",
        "**Every figure must have a working note.** A correct answer without a working note usually loses the note mark; a wrong answer with a clear note often keeps most of its marks.",
        "**The balance sheet must total.** If it does not total, do not erase your work - find the difference and write it as a suspense item; you keep the method marks.",
    ])
    trick(pdf, "The six headings spell **O-R-G-C-B-W**: Old ratio, Revaluation, Goodwill, Capitals, Balance sheet, Working notes. "
               "Write the six words on the top of the answer sheet before you start calculating.")

    # ================= 2. ADMISSION =================
    subject_page(pdf, S, "02", "ADMISSION OF A PARTNER - 20 MARKS, FULLY WORKED",
                 "This is the single most valuable question in the paper. Study the shape of the answer, not only the numbers.")

    pdf.set_font("lat", "B", 9.4)
    pdf.multi_cell(CONTENT_W, 5, "THE QUESTION")
    para(pdf, "A and B are partners sharing profits in the ratio **3 : 2**. Their balance sheet on 31 March 2022 was:")
    table(pdf, ["Liabilities", "Rs.", "Assets", "Rs."],
          [["Creditors", "40,000", "Cash", "20,000"],
           ["General Reserve", "20,000", "Debtors", "50,000"],
           ["Capital A", "1,20,000", "Stock", "60,000"],
           ["Capital B", "80,000", "Machinery", "90,000"],
           ["", "", "Building", "40,000"],
           ["Total", "2,60,000", "Total", "2,60,000"]],
          [62, 28, 62, 28])
    para(pdf, "C is admitted for **1/5 share**. He brings **Rs. 60,000** as capital and **Rs. 20,000** as goodwill in cash. "
              "At admission: machinery is depreciated to Rs. 80,000; stock is revalued at Rs. 66,000; a provision of 5% is created on debtors; "
              "building is appreciated to Rs. 50,000; creditors are reduced by Rs. 4,000. Prepare the revaluation account, partners' capital accounts and the new balance sheet.")

    h2(pdf, "Working note 1 - the ratios", S)
    table(pdf, ["Partner", "Old share", "Sacrifice", "New share"],
          [["A", "3/5 = 15/25", "1/5 x 3/5 = 3/25", "15/25 - 3/25 = 12/25"],
           ["B", "2/5 = 10/25", "1/5 x 2/5 = 2/25", "10/25 - 2/25 = 8/25"],
           ["C", "-", "-", "1/5 = 5/25"],
           ["Total", "1", "5/25", "25/25 = 1"]],
          [24, 46, 52, 58])
    para(pdf, "**Sacrificing ratio = 3 : 2**, that is, A and B sacrifice in their old ratio. Every rupee of goodwill brought by C is divided in this ratio.",
         size=8.9)

    h2(pdf, "Working note 2 - revaluation account", S)
    table(pdf, ["Dr.", "Rs.", "Cr.", "Rs."],
          [["To Machinery (90,000 - 80,000)", "10,000", "By Stock (66,000 - 60,000)", "6,000"],
           ["To Provision for doubtful debts (5% of 50,000)", "2,500", "By Building (50,000 - 40,000)", "10,000"],
           ["To Profit transferred to capital", "", "By Creditors (reduction)", "4,000"],
           ["    A 3/5 = 4,500", "", "", ""],
           ["    B 2/5 = 3,000", "7,500", "", ""],
           ["Total", "20,000", "Total", "20,000"]],
          [66, 24, 62, 28])
    para(pdf, "Check: losses 10,000 + 2,500 = 12,500; gains 6,000 + 10,000 + 4,000 = 20,000; net gain 7,500. "
              "Shared by the **old partners** A 4,500 and B 3,000.", size=8.9)

    h2(pdf, "Working note 3 - partners' capital accounts", S)
    table(pdf, ["Particulars", "A (Rs.)", "B (Rs.)", "C (Rs.)"],
          [["By Balance b/d", "1,20,000", "80,000", "-"],
           ["By General Reserve, in the old ratio 3 : 2", "12,000", "8,000", "-"],
           ["By Revaluation profit, in the old ratio", "4,500", "3,000", "-"],
           ["By Goodwill, in the sacrificing ratio 3 : 2", "12,000", "8,000", "-"],
           ["By Cash brought in as capital", "-", "-", "60,000"],
           ["Total credited", "1,48,500", "99,000", "60,000"],
           ["To Balance c/d", "1,48,500", "99,000", "60,000"]],
          [78, 34, 34, 34])
    para(pdf, "Note the four credits: the opening balance, the reserve, the revaluation profit and the goodwill. "
              "**C gets no part of the reserve or the revaluation** - those belong to the partners who built the firm.", size=8.9)

    h2(pdf, "The new balance sheet", S)
    table(pdf, ["Liabilities", "Rs.", "Assets", "Rs."],
          [["Creditors (40,000 - 4,000)", "36,000", "Cash (20,000 + 60,000 + 20,000)", "1,00,000"],
           ["Capital A", "1,48,500", "Debtors 50,000 less provision 2,500", "47,500"],
           ["Capital B", "99,000", "Stock", "66,000"],
           ["Capital C", "60,000", "Machinery", "80,000"],
           ["", "", "Building", "50,000"],
           ["Total", "3,43,500", "Total", "3,43,500"]],
          [62, 28, 62, 28])
    trick(pdf, "Admission order: **ratio, revaluation, goodwill, capitals, balance sheet.** "
               "The only two things a new partner never touches are **reserves** and **revaluation profit** - both belong to the old partners.")

    words(pdf, [("Sacrificing ratio", "the share an old partner gives up in favour of the new partner; old share minus new share"),
                ("Revaluation account", "a nominal account opened to record the rise and fall in the value of assets and liabilities at admission"),
                ("Provision for doubtful debts", "an estimate of the debts that may not be collected"),
                ("General reserve", "accumulated profits kept aside and not distributed; it belongs to the old partners"),
                ("Goodwill", "the value of the firm's reputation and customer connections")])

    # ================= 3. RETIREMENT =================
    subject_page(pdf, S, "03", "RETIREMENT OF A PARTNER - 10 MARKS",
                 "The same machinery as admission, run backwards. Read the question for the four facts below and nothing else.")
    pdf.set_font("lat", "B", 9.4)
    pdf.multi_cell(CONTENT_W, 5, "THE QUESTION")
    para(pdf, "A, B and C share profits **2 : 2 : 1**. C retires on 31 March 2022. On that date: C's capital is **Rs. 40,000**, "
              "C's share of goodwill is **Rs. 6,000**, the revaluation profit is **Rs. 5,000**, the general reserve is **Rs. 15,000**, "
              "and C has also lent the firm **Rs. 10,000**. C is paid Rs. 20,000 in cash and the balance of his capital is transferred to his loan account.")
    h2(pdf, "Step 1 - what is due to C", S)
    table(pdf, ["Item", "Working", "Amount (Rs.)"],
          [["Capital", "as given", "40,000"],
           ["Share of goodwill", "Rs. 6,000, borne by the gaining partners", "6,000"],
           ["Share of revaluation profit", "5,000 x 1/5", "1,000"],
           ["Share of general reserve", "15,000 x 1/5", "3,000"],
           ["Total due on capital account", "-", "50,000"],
           ["Separately: C's loan to the firm", "not capital - a liability of the firm", "10,000"]],
          [58, 82, 40])
    h2(pdf, "Step 2 - how it is paid", S)
    table(pdf, ["Payment", "Amount (Rs.)"],
          [["Paid in cash on retirement", "20,000"],
           ["Balance transferred to C's loan account", "30,000"],
           ["Total settled capital", "50,000"],
           ["C's loan of 10,000", "remains as a liability until repaid, with interest at the agreed rate"]],
          [116, 64])
    h2(pdf, "Step 3 - the gaining ratio", S)
    para(pdf, "C's 1/5 is taken by A and B. If they continue as 2 : 2 (that is 1 : 1), they gain equally: A gains 1/10 and B gains 1/10. "
              "C's share of 1/5 is taken over by A and B in their gaining ratio, which is the same as their old ratio, 1 : 1. So each of them gains 1/10. "
              "A's new share is 2/5 + 1/10 = 1/2, and B's is also 2/5 + 1/10 = 1/2. The new profit-sharing ratio of A and B is therefore **1 : 1**.",
         size=8.9)
    trick(pdf, "Retirement has **four credits** to the retiring partner: capital, goodwill, revaluation, reserve. Say it as **C-G-R-R**. "
               "A loan or a drawing is shown separately and is **never merged with capital** - that is the mark most students drop.")

    # ================= 4. GOODWILL =================
    subject_page(pdf, S, "04", "GOODWILL - THREE METHODS, WORKED",
                 "Goodwill carries theory marks in Section F and a small calculation in most partnership problems. Learn all three methods.")
    h2(pdf, "Method 1 - average profit", S)
    para(pdf, "Profits of the last four years: **Rs. 30,000, 40,000, 35,000, 45,000**. Goodwill is to be valued at **two years' purchase** of the average profit.")
    para(pdf, "Average profit = (30,000 + 40,000 + 35,000 + 45,000) / 4 = 1,50,000 / 4 = **Rs. 37,500**. "
              "Goodwill = 37,500 x 2 = **Rs. 75,000**.", size=8.9)
    h2(pdf, "Method 2 - super profit", S)
    para(pdf, "Capital employed **Rs. 3,00,000**; normal rate of return **10%**; average profit **Rs. 45,000**; goodwill at **three years' purchase** of super profit.")
    para(pdf, "Normal profit = 3,00,000 x 10% = **Rs. 30,000**. Super profit = 45,000 - 30,000 = **Rs. 15,000**. "
              "Goodwill = 15,000 x 3 = **Rs. 45,000**.", size=8.9)
    h2(pdf, "Method 3 - capitalisation of super profit", S)
    para(pdf, "Super profit Rs. 15,000 capitalised at 10%: 15,000 x 100 / 10 = **Rs. 1,50,000**. "
              "The same answer comes from capitalising average profit (45,000 x 100/10 = 4,50,000) and subtracting capital employed (3,00,000).", size=8.9)
    h2(pdf, "How goodwill is treated in the books", S)
    table(pdf, ["Situation", "Treatment"],
          [["New partner brings goodwill in cash", "Credit it to the OLD partners in the SACRIFICING ratio"],
           ["New partner cannot bring cash", "Debit his current account; credit the old partners in the sacrificing ratio"],
           ["Partner retires", "His share of goodwill is borne by the GAINING partners in the gaining ratio"],
           ["Goodwill already appears in the books", "Write it off among the old partners in the old ratio before the change"],
           ["Death of a partner", "Same as retirement - his share of goodwill is credited to his capital account"]],
          [72, 108])
    trick(pdf, "**Sacrifice on the way in, gain on the way out.** New partner enters - goodwill goes by the sacrificing ratio. "
               "Partner leaves - goodwill is borne by the gaining ratio.")

    words(pdf, [("Super profit", "average profit minus the normal profit the capital could earn elsewhere"),
                ("Capital employed", "capital plus reserves minus fictitious assets, or total assets minus outside liabilities"),
                ("Number of years' purchase", "how many years of profit a buyer is willing to pay for the reputation"),
                ("Fictitious asset", "an asset with no realisable value, such as preliminary expenses or a debit balance of profit and loss")])

    # ================= 5. DEPRECIATION =================
    subject_page(pdf, S, "05", "DEPRECIATION - THEORY PLUS TWO PROBLEMS",
                 "Depreciation is the chapter that appears most often in Section E, and it also gives two-mark questions nearly every year.")
    question(pdf, "1", "5", "Explain the causes of depreciation and any four methods of providing it.", S)
    para(pdf, "**Meaning.** Depreciation is a permanent, continuing and gradual shrinkage in the value of a fixed asset, "
              "caused by use, wear and tear, or the passage of time. It is a **non-cash expense** charged to the profit and loss account.")
    para(pdf, "**Causes.** 1. **Wear and tear** from use. 2. **Passage of time**, even when the asset is idle. "
              "3. **Obsolescence** - the asset becomes out of date because of new technology. "
              "4. **Depletion** - the physical exhaustion of a natural resource such as a mine or a quarry. "
              "5. **Accident** - a fall in value caused by damage. 6. **Fluctuation** in market value, in some cases.")
    para(pdf, "**Methods.** 1. **Fixed instalment (straight line)** - the same amount every year on the original cost. "
              "2. **Diminishing balance** - a fixed percentage on the reducing book value. 3. **Annuity** - equal annual amounts that include interest on capital. "
              "4. **Depreciation fund** - money is set aside in investments. 5. **Depletion** - for mines and quarries. "
              "6. **Machine hour rate** and 7. **sum of the years' digits**.")
    trick(pdf, "Causes = **W-T-O-D-A-F**: Wear, Time, Obsolescence, Depletion, Accident, Fluctuation. "
               "Methods = **F-D-A-D-D-M-S** - but for the exam learn the first two fully, because the problem always comes from them.")

    question(pdf, "2", "10", "Machinery was purchased on 1 April 2021 for Rs. 5,00,000. Depreciation is 10% per annum. "
                             "Show the machinery account for three years under (a) the fixed instalment method and (b) the diminishing balance method. Books close on 31 March.", S)
    h2(pdf, "(a) Fixed instalment method", S)
    table(pdf, ["Year", "Opening value", "Depreciation", "Closing value"],
          [["2021-22", "5,00,000", "50,000", "4,50,000"],
           ["2022-23", "4,50,000", "50,000", "4,00,000"],
           ["2023-24", "4,00,000", "50,000", "3,50,000"]],
          [40, 52, 44, 44])
    para(pdf, "Annual depreciation = (Cost - Scrap) / Life. Here 5,00,000 x 10% = **Rs. 50,000 every year, on the original cost, whatever the book value has fallen to**.", size=8.9)
    h2(pdf, "(b) Diminishing balance method", S)
    table(pdf, ["Year", "Opening value", "Depreciation at 10%", "Closing value"],
          [["2021-22", "5,00,000", "50,000", "4,50,000"],
           ["2022-23", "4,50,000", "45,000", "4,05,000"],
           ["2023-24", "4,05,000", "40,500", "3,64,500"]],
          [40, 52, 44, 44])
    para(pdf, "Here the percentage is applied to the **book value**, so the charge falls every year. Total written off in three years: "
              "1,35,500 against 1,50,000 under the straight-line method.", size=8.9)
    para(pdf, "**Which is better?** The diminishing balance method matches the cost to the years in which the asset gives the most service, "
              "and it spreads the repair burden evenly - repairs rise as depreciation falls. The straight-line method is simpler and suits assets "
              "whose use does not vary. Income-tax law allows the written-down value method for most blocks of assets.", size=8.9)
    trick(pdf, "Straight line: **same rupees, every year**. Diminishing balance: **same percentage, smaller rupees**. "
               "If the question says 'equal instalments', it is straight line; if it says 'written down value', it is diminishing balance.")

    question(pdf, "3", "5", "A machine costs Rs. 2,20,000; its scrap value is Rs. 20,000 and its useful life is five years. Calculate the annual depreciation and prepare the first two years' working.", S)
    para(pdf, "Annual depreciation = (2,20,000 - 20,000) / 5 = **Rs. 40,000**. "
              "Year 1 closing value = 1,80,000; year 2 closing value = 1,40,000. Note that the scrap value is **never** depreciated - "
              "it is the amount expected to be recovered at the end.", size=9.0)

    words(pdf, [("Shrinkage", "a fall in value"),
                ("Obsolescence", "becoming out of date because better machines or methods exist"),
                ("Depletion", "exhaustion of a natural resource such as a mine"),
                ("Scrap value", "the amount expected from selling the asset at the end of its life"),
                ("Written down value", "cost minus the depreciation charged so far"),
                ("Non-cash expense", "an expense that does not involve paying money in that year")])

    # ================= 6. CONSIGNMENT =================
    subject_page(pdf, S, "06", "CONSIGNMENT - THEORY AND A FULL PROBLEM",
                 "A consignment is not a sale. The goods stay the property of the consignor until they are sold by the consignee, "
                 "and profit is calculated only on what has actually been sold.")
    question(pdf, "4", "5", "State any five differences between consignment and sale.", S)
    table(pdf, ["Basis", "Consignment", "Sale"],
          [["Ownership", "Remains with the consignor", "Passes to the buyer"],
           ["Relationship", "Consignor and consignee are principal and agent", "Seller and buyer are principals"],
           ["Risk", "Borne by the consignor", "Borne by the buyer"],
           ["Return of goods", "Unsold goods are returned or held for the consignor", "Goods cannot normally be returned"],
           ["Consideration", "Commission", "Price"],
           ["Account", "Consignment account is a nominal account", "Sale is a credit to the sales account"]],
          [34, 74, 72])
    question(pdf, "5", "2", "What is a proforma invoice?", S)
    para(pdf, "A **proforma invoice** is the statement sent by the consignor to the consignee showing the quantity, quality and the price of the goods sent on consignment. "
              "It looks like an invoice but it is **not a demand for payment** - it is information, used to value the goods and to calculate commission.", size=9.0)

    question(pdf, "6", "10", "A consignor sent 1,000 units costing Rs. 100 each to a consignee. He paid freight Rs. 5,000 and insurance Rs. 2,000. "
                             "The consignee paid clearing charges Rs. 1,500, godown rent Rs. 1,000 and selling expenses Rs. 2,500. "
                             "800 units were sold at Rs. 150 each. Commission is 5% on sales. Prepare the consignment account and value the unsold stock.", S)
    h2(pdf, "Working note 1 - value of the unsold stock (200 units)", S)
    table(pdf, ["Element", "Total", "Proportion for 200 units"],
          [["Cost of goods (1,000 x 100)", "1,00,000", "20,000"],
           ["Consignor's expenses (freight 5,000 + insurance 2,000)", "7,000", "1,400"],
           ["Consignee's non-recurring expense (clearing 1,500)", "1,500", "300"],
           ["Total value of closing stock", "-", "21,700"]],
          [92, 44, 44])
    para(pdf, "Only **non-recurring** expenses of the consignee are included in stock. Godown rent and selling expenses are recurring and are written off to the consignment account.", size=8.9)
    h2(pdf, "Working note 2 - consignment account", S)
    table(pdf, ["Dr.", "Rs.", "Cr.", "Rs."],
          [["To Goods sent on consignment", "1,00,000", "By Consignee (sales 800 x 150)", "1,20,000"],
           ["To Cash - freight and insurance", "7,000", "By Consignment stock (unsold)", "21,700"],
           ["To Consignee - clearing", "1,500", "", ""],
           ["To Consignee - godown rent", "1,000", "", ""],
           ["To Consignee - selling expenses", "2,500", "", ""],
           ["To Consignee - commission 5% of 1,20,000", "6,000", "", ""],
           ["To Profit on consignment", "23,700", "", ""],
           ["Total", "1,41,700", "Total", "1,41,700"]],
          [66, 24, 62, 28])
    para(pdf, "Check the profit another way: sales 1,20,000 - cost of goods sold (1,08,500 - 21,700 = 86,800) - recurring expenses 3,500 - commission 6,000 = **Rs. 23,700**.", size=8.9)
    trick(pdf, "Three numbers to get right: **stock = cost + consignor's expenses + non-recurring consignee expenses (proportionate)**; "
               "**commission on sales**; **profit = sales - cost of goods sold - recurring expenses - commission**. "
               "Everything else is arithmetic. If you know these three lines, the ten marks are safe.")

    words(pdf, [("Consignor", "the owner who sends the goods"),
                ("Consignee", "the agent who sells on the owner's behalf"),
                ("Del credere commission", "an extra commission paid to the consignee for bearing the loss if a customer does not pay"),
                ("Non-recurring expense", "a one-time expense that adds to the value of the goods, such as freight or clearing"),
                ("Recurring expense", "an expense of running the business, such as rent or selling cost, written off to the consignment account")])

    # ================= 7. NPO =================
    subject_page(pdf, S, "07", "NOT-FOR-PROFIT ORGANISATIONS - FULL PROBLEM",
                 "These organisations do not earn profit. They keep a receipts and payments account, and convert it into an income and expenditure account.")
    question(pdf, "7", "5", "Distinguish between a receipts and payments account and an income and expenditure account.", S)
    table(pdf, ["Basis", "Receipts and payments", "Income and expenditure"],
          [["Nature", "A summary of the cash book", "Like a profit and loss account"],
           ["Basis", "Cash", "Accrual - outstanding and pre-paid items are adjusted"],
           ["Items", "All receipts and payments, capital and revenue", "Only revenue income and revenue expenditure"],
           ["Opening balance", "Opening cash and bank", "No opening balance"],
           ["Closing balance", "Closing cash and bank", "Surplus or deficit, transferred to the capital fund"],
           ["Capital items", "Shown", "Not shown - they go to the balance sheet"]],
          [34, 74, 72])

    question(pdf, "8", "10", "From the following receipts and payments account of a club for the year ended 31 March 2022, prepare the income and expenditure account and the balance sheet.", S)
    table(pdf, ["Receipts", "Rs.", "Payments", "Rs."],
          [["To Subscriptions", "40,000", "By Salaries", "20,000"],
           ["To Donations", "15,000", "By Rent", "6,000"],
           ["To Sale of old newspapers", "1,000", "By Printing and stationery", "3,000"],
           ["To Entrance fees", "5,000", "By Sports expenses", "7,000"],
           ["To Interest on investments", "3,000", "By Furniture purchased", "10,000"],
           ["", "", "By Balance c/d", "18,000"],
           ["Total", "64,000", "Total", "64,000"]],
          [66, 24, 62, 28])
    para(pdf, "**Adjustments.** (i) Subscriptions outstanding Rs. 3,000. (ii) Subscriptions received in advance Rs. 1,000. "
              "(iii) Salary outstanding Rs. 2,000. (iv) Depreciate furniture at 10% - the club already had furniture of Rs. 20,000. "
              "(v) Half of the entrance fees is to be capitalised. (vi) Investments were Rs. 30,000 and the opening capital fund was Rs. 50,000.", size=8.9)
    h2(pdf, "Income and expenditure account", S)
    table(pdf, ["Expenditure", "Rs.", "Income", "Rs."],
          [["To Salaries 20,000 + 2,000", "22,000", "By Subscriptions 40,000 - 1,000 + 3,000", "42,000"],
           ["To Rent", "6,000", "By Donations", "15,000"],
           ["To Printing and stationery", "3,000", "By Sale of old newspapers", "1,000"],
           ["To Sports expenses", "7,000", "By Entrance fees (half)", "2,500"],
           ["To Depreciation on furniture (10% of 30,000)", "3,000", "By Interest on investments", "3,000"],
           ["To Surplus", "22,500", "", ""],
           ["Total", "63,500", "Total", "63,500"]],
          [72, 26, 58, 24])
    h2(pdf, "Balance sheet", S)
    table(pdf, ["Liabilities", "Rs.", "Assets", "Rs."],
          [["Capital fund 50,000 + surplus 22,500", "72,500", "Furniture 30,000 - 3,000", "27,000"],
           ["Add: entrance fees capitalised", "2,500", "Investments", "30,000"],
           ["Subscriptions received in advance", "1,000", "Cash and bank", "18,000"],
           ["Salary outstanding", "2,000", "Subscriptions outstanding", "3,000"],
           ["Total", "78,000", "Total", "78,000"]],
          [72, 26, 58, 24])
    trick(pdf, "Cash is not income. **Adjust five things** before you write the income and expenditure account: outstanding income (add), advance income (less), "
               "outstanding expense (add), pre-paid expense (less), and depreciation (add). "
               "Capital receipts never enter this account - they go straight to the balance sheet.")

    # ================= 8. TWO MARKS =================
    subject_page(pdf, S, "08", "TWO-MARK QUESTIONS - TWENTY THAT REPEAT",
                 "Each of these is worth two marks and needs exactly one or two sentences. Learn them as they are written.")
    one_liners(pdf, [
        ("What is depreciation?", "A permanent, continuing and gradual fall in the value of a fixed asset due to use, time or obsolescence."),
        ("What is obsolescence?", "The fall in the value of an asset because a better or cheaper machine has become available."),
        ("What is depletion?", "The exhaustion of a natural resource such as a mine, quarry or oil well by extraction."),
        ("Define rate of depreciation.", "The percentage of the cost, or of the book value, written off as depreciation each year."),
        ("What is a scrap value?", "The estimated amount expected from the sale of an asset at the end of its useful life."),
        ("What is consignment?", "The sending of goods by the owner to an agent to be sold on the owner's behalf, the ownership remaining with the owner."),
        ("Who is a consignee?", "The agent who receives the goods and sells them for the consignor, usually for a commission."),
        ("What is del credere commission?", "Extra commission paid to the consignee for bearing the loss if a customer fails to pay."),
        ("What is a proforma invoice?", "A statement showing the particulars and price of the goods sent on consignment; it is not a demand for payment."),
        ("What is an account sale?", "The statement sent by the consignee, showing the goods sold, expenses and commission, and the balance remitted."),
        ("What is goodwill?", "The value attached to a firm's reputation, customers and connections, over and above its net assets."),
        ("What is a partnership deed?", "The written agreement among partners setting out their capital, profit ratio, duties and rules."),
        ("What is a sacrificing ratio?", "The ratio in which old partners give up a part of their share in favour of a new partner; old share minus new share."),
        ("What is a gaining ratio?", "The ratio in which the continuing partners gain the retiring partner's share; new share minus old share."),
        ("What is a revaluation account?", "A nominal account opened at admission or retirement to record the increase or decrease in the value of assets and liabilities."),
        ("What are entrance fees?", "The amount received by a club from a new member on enrolment; a capital receipt, usually capitalised."),
        ("What is a legacy?", "A gift received by an organisation under a will; usually a capital receipt."),
        ("What is a donation?", "A voluntary gift; a general donation is income, while a specific donation for a building or fund is capital."),
        ("What is deferred revenue expenditure?", "A revenue expense whose benefit extends over several years, written off over those years."),
        ("What is computerised accounting?", "Accounting carried out with the help of accounting software, in which transactions are recorded and reports generated electronically."),
    ], wq=70, size=8.5)

    words(pdf, [("Accrual", "recording income and expense in the year to which they belong, whether or not cash has moved"),
                ("Legacy", "money or property left to an organisation by a will"),
                ("Surplus", "the excess of income over expenditure in a not-for-profit organisation"),
                ("Capital fund", "the equivalent of capital in a not-for-profit organisation; accumulated surplus over the years"),
                ("Fictitious asset", "an item shown as an asset that has no realisable value")])

    pdf.output(os.path.join(OUT, "01_Accountancy_Solved_Problems.pdf"))
    print("accounts ok")


if __name__ == "__main__":
    main()
