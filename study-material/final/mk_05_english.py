# -*- coding: utf-8 -*-
"""05 - ENGLISH."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import *

OUT = os.path.join(HERE, "pdf")
S = "english"


def main():
    os.makedirs(OUT, exist_ok=True)
    pdf = make_pdf("English", "High-priority questions by marks")
    cover(pdf, S, "ENGLISH", "Poetry, prose and short stories, then the composition marks that are certain - all in the order the paper asks them.",
          ["Annotations - the four-step answer, with twelve ready ones",
           "Story and poetry essay answers in paragraphs that fit the mark",
           "Letter, dialogue, CV and note-making formats",
           "Grammar lists: one-word substitutes, idioms, verb patterns"],
          ["Annotations (4 marks)", "Short stories (10 marks)",
           "Poetry answers", "Prose answers",
           "Letter writing", "Dialogue and CV",
           "Grammar and one-word substitutes", "Difficult words"])

    subject_page(pdf, S, "01", "ANNOTATION - THE FOUR-STEP ANSWER",
                 "An annotation carries about four marks. It is the most predictable item in the paper, because the lines come only from the prescribed lessons.")
    h2(pdf, "The four steps, and how many lines each takes")
    table(pdf, ["Step", "What to write", "Lines"],
          [["1. Reference", "The lesson, its author, and one identifying fact about the author", "1-2"],
           ["2. Context", "Where the line occurs in the lesson - what is happening at that moment", "3-4"],
           ["3. Explanation", "The meaning of the line in your own words, plainly", "5-6"],
           ["4. Significance", "Why the line matters - the theme it carries", "2-3"]],
          [38, 122, 20])
    trick(pdf, "**R-C-E-S** - Reference, Context, Explanation, Significance. Four paragraphs, never one blob. "
               "The last paragraph is the one that separates a full-mark answer from a half-mark answer.")

    anns = [
        ("\"I have frequently found myself growing less dogmatic and cocksure through realising the possible reasonableness of a hypothetical opponent.\" - Bertrand Russell, How to Avoid Foolish Opinions",
         "Russell says that he himself has become less dogmatic, less rigidly attached to his opinions, and less cocksure, less unpleasantly certain, "
         "by imagining that the person who disagrees with him might be reasonable. He calls this imagined opponent hypothetical because the argument is held inside his own head. "
         "The significance is his cure for foolish opinions: argue with yourself, and your belief becomes either stronger or humbler."),
        ("\"She sold her hair to buy a chain for the watch he sold to buy combs for her hair.\" - O. Henry, A Gift for Christmas",
         "This is the exact irony on which the story turns. Della cut and sold her long brown hair for twenty-one dollars and bought a platinum chain for Jim's watch; "
         "Jim sold the watch to buy the combs she had admired. Each gift is now useless, and each is therefore perfect, because it shows what the giver was willing to lose."),
        ("\"I knock and yet remain unseen.\" - Nazim Hikmet, Hiroshima Child",
         "The speaker is the soul of a seven-year-old girl killed in the atomic bombing of Hiroshima. She knocks at every door to warn the living about war, but nobody sees or hears her because she is dead. "
         "The line carries the poem's accusation: the victim speaks and the world does not listen."),
        ("\"The poetry of earth is never dead.\" - John Keats, On the Grasshopper and Cricket",
         "The opening line of the sonnet states its theme. Nature's music never stops: when the birds are faint with the summer heat, the grasshopper sings from hedge to hedge; "
         "and when winter brings silence, the cricket sings in the warmth of the stove. The singer changes with the season, but the song continues."),
        ("\"It is said that before entering the sea a river trembles with fear.\" - Khalil Gibran, Fear",
         "The river is personified as a woman who trembles at the moment of entering the sea. She is afraid of losing her identity in something vast. "
         "The poet's answer is that only by entering the ocean does the river discover that it is not disappearing but becoming the ocean - which is the poem's lesson about every fear of change."),
        ("\"You are all knowing, friends, what sweetness is in Miss Pushpa.\" - Nissim Ezekiel, Goodbye Party for Miss Pushpa T.S.",
         "The line is spoken by the host at Miss Pushpa's farewell party. The English is deliberately Indian in idiom - all knowing instead of all know - and the praise is vague and automatic. "
         "The comedy lies in the gap between the speaker's confidence and his language, and the poem gently satirises the empty speech of office farewells."),
        ("\"She held my hand neither too firmly nor too lightly.\" - The Woman on Platform No 8",
         "Arun, a boy waiting alone at a railway platform, is offered tea by a stranger. When she takes his hand, the pressure is exactly right - not a grip, not a formality - "
         "and it tells him that she is a mother without being told. The small detail carries the story's whole method: character revealed by a touch, not by a speech."),
        ("\"A doctor's word can cure more than his medicine.\" - The Doctor's Word",
         "The doctor told a dying friend that he would live to be ninety. The friend recovered, and the story asks whether the doctor lied or healed. "
         "The line states its answer: a patient's confidence is itself a medicine, and the doctor's word is part of the treatment."),
        ("\"Your attitude, not your aptitude, will determine your altitude.\" - Zig Ziglar, quoted in the lesson on Azim Premji",
         "Aptitude is ability; attitude is the way we use it. Ziglar's sentence means that the height a person reaches depends less on natural talent than on the willingness to learn, "
         "to work and to accept correction. Azim Premji's advice to beginners - begin with your strengths - is an attitude, not an aptitude."),
        ("\"Trees are poems that earth writes upon the sky, we fell them down and turn them into paper, that we may record our emptiness.\" - Kahlil Gibran",
         "Gibran reverses the usual idea of culture. A tree is already a poem; cutting it into paper is not creation but destruction, and the paper is used to record emptiness. "
         "The line is a short argument against the careless destruction of nature."),
        ("\"We all belong to one race in the world, namely, the human race.\" - Maya Angelou, Human Family",
         "Angelou lists the obvious differences between people - habits, dress, laughter - and then concludes that all these differences are cosmetic. "
         "The line is the poem's theme: variety is real but superficial, and the family is one."),
        ("\"A bull has no sense. What about man?\" - Bull in the City",
         "The poem contrasts the bull, which acts on instinct, with the city man, who claims reason. The question is ironic: the bull follows its nature, while man, with all his intelligence, "
         "often does worse. It is a question, not a statement, and that is the point."),
    ]
    for i, (q, a) in enumerate(anns, start=1):
        question(pdf, str(i), "4", "Annotate: " + q, S)
        para(pdf, a)
        if i == 6:
            words(pdf, [("Dogmatic", "rigidly holding to an opinion"),
                        ("Cocksure", "irritatingly certain"),
                        ("Hypothetical", "imagined, assumed for the sake of argument"),
                        ("Irony", "a situation in which the opposite of what is expected happens"),
                        ("Personification", "treating a thing as a person")])

    subject_page(pdf, S, "02", "SHORT STORIES - THE TEN-MARK ANSWERS",
                 "Stories are the easiest ten marks in English: a beginning, four turns and a theme. Tell the story in order and then say what it means.")

    question(pdf, "13", "10", "Narrate the story A Gift for Christmas and bring out its theme of love and sacrifice.", S)
    para(pdf, "**Introduction.** A Gift for Christmas is a short story by the American writer O. Henry, whose real name was William Sydney Porter. It is set in a poor flat in New York on Christmas Eve, "
              "and it is about a young couple who have more love than money.")
    para(pdf, "**1. The one dollar and eighty-seven cents.** Della has saved 1.87 dollars after months of bargaining, and it is not enough to buy a present for her husband Jim. She cries on the shabby sofa, "
              "and the narrator tells us that life is made up of sobs, sniffles and smiles, with sniffles predominating.")
    para(pdf, "**2. The sacrifice of the hair.** The two treasures of the household are Jim's gold watch, which belonged to his father, and Della's long beautiful brown hair. She sells her hair for twenty dollars "
              "and buys a platinum watch chain. Then she goes home and curls what is left, and prays that Jim will not hate her.")
    para(pdf, "**3. Jim's stare.** Jim comes home and stops as though he had seen a ghost. He is not angry - he is stunned - and only after a long silence does he take her in his arms. "
              "The look frightens Della, because she cannot understand it yet.")
    para(pdf, "**4. The combs.** Jim gives her a parcel: the set of tortoise-shell combs she had admired in a shop window and never hoped to own. Then he tells her that he sold the watch to buy them. "
              "The chain has no watch, the combs have no hair, and both gifts are useless.")
    para(pdf, "**5. The ending.** Della does not cry. She holds the combs and says softly, my hair grows so fast, Jim. They put the presents aside and go on with their lives, and the narrator says they were the wisest of all who give gifts, "
              "because they gave out of love.")
    para(pdf, "**6. The theme.** The story argues that love, sacrifice and generosity - not the value of the gift - are the essence of a happy life. Each partner gave up the dearest thing he or she owned, "
              "and it is precisely the uselessness of the gifts that makes them priceless.")
    para(pdf, "**Conclusion.** A Gift for Christmas is the classic example of O. Henry's irony - the twist that turns loss into a moral victory. The gifts did not work, and that is why the story does.")
    trick(pdf, "Six beats: **1.87 - hair for 21 - chain - stare - combs - my hair grows so fast.** "
               "One sentence to keep: she sold her hair to buy a chain for the watch he sold to buy combs for her hair.")

    question(pdf, "14", "10", "What is the message of the story The Doctor's Word?", S)
    para(pdf, "**Introduction.** The Doctor's Word, by R.K. Narayan, is a story about a doctor whose word becomes stronger than his medicine.")
    para(pdf, "**1. The sick friend.** A doctor is called to the bedside of a friend who is seriously ill. The patient is not afraid of death but of the doctor's verdict, and he has gathered himself to hear it.")
    para(pdf, "**2. The verdict.** The doctor looks at him and says, plainly, that he will live to be ninety. It is not a diagnosis; it is a decision. The patient's face changes and from that moment he begins to recover.")
    para(pdf, "**3. The recovery.** The recovery is swift and complete. The patient resumes his life and tells the story with wonder, and the doctor becomes famous for a cure that no medicine produced.")
    para(pdf, "**4. The truth.** Later, the doctor admits to another friend that he had no certainty at all - that he had said what he said because the patient needed a word, and a doctor sometimes must give one. ")
    para(pdf, "**5. The two readings.** The story can be read as a defence of the therapeutic lie, or as a warning about the power of a doctor's word, which cannot be withdrawn once spoken. Narayan leaves the judgement to the reader.")
    para(pdf, "**6. The message.** A doctor's word can cure more than his medicine, and it can also kill more surely than a disease. Confidence is part of treatment, and that is why the truth must be handled carefully by those who hold power over hope.")
    para(pdf, "**Conclusion.** The story is a small study of the ethics of hope. The doctor's word was true in effect and false in fact, and the reader is left to decide which matters more.")
    trick(pdf, "Five beats: **sick friend - the question - he will live to be ninety - recovery - the doctor explains.** "
               "Theme line: **a doctor's word can cure more than his medicine.**")

    question(pdf, "15", "10", "What is the lesson of the story The Woman on Platform No 8?",
         S)
    para(pdf, "**Introduction.** The Woman on Platform No 8 is a story by Ruskin Bond about a boy, a railway platform and a stranger.")
    para(pdf, "**1. The platform.** Arun, a boy of about twelve, is waiting alone at a railway platform for the night train to his school. He is used to being alone and he is not afraid, only bored.")
    para(pdf, "**2. Two women.** There are two women on the platform: a tall, silver-haired woman who looks like a lady, and a poor woman in a drab sari, with a small boy. Della, Arun expects kindness from the first and has no interest in the second.")
    para(pdf, "**3. Tea and jalebis.** The poor woman puts her hand on his shoulder and asks if he would like tea. He says no, because he has been taught not to take anything from strangers - and then says yes. "
              "She buys him tea and jalebis, and she watches the train and his suitcase as though he were her own son.")
    para(pdf, "**4. The train.** When the train comes she makes sure his suitcase is safe with the porter, and she holds his hand neither too firmly nor too lightly - the way a mother holds a child's hand.")
    para(pdf, "**5. Goodbye, Mother.** As the train leaves, he leans out and calls goodbye, mother. The words surprise him when he hears them. The woman in the drab sari waves, and the silver-haired lady does not.")
    para(pdf, "**6. The lesson.** Kindness is not a matter of appearance or class. We learn whom to trust from manner, not from clothes, and the story quietly shames the ordinary snobbery of a small boy.")
    para(pdf, "**Conclusion.** Ruskin Bond's story is a small correction to the habit of judging people by their looks. The mother in the drab sari taught a lesson the school could not.")
    trick(pdf, "Six beats: **platform - two women - tea and jalebis - the train - goodbye mother - the lesson.** "
               "One line: **the hand was held neither too firmly nor too lightly.**")

    question(pdf, "16", "10", "What is the theme of An Interview by Isaac Bashevis Singer?",
         S)
    para(pdf, "**Introduction.** In this lesson the interviewer visits the writer Isaac Bashevis Singer to get an interview for a film, and finds the writer less interested in being interviewed than in understanding the interviewer.")
    para(pdf, "**1. The purpose.** The interviewer comes with a list of questions about the writer's life and craft, expecting the usual answers about the literary life.")
    para(pdf, "**2. The reversal.** Singer will not play the game. He asks about the interviewer's own family, background and regrets, and by the end of the meeting the interviewer is answering questions rather than asking them.")
    para(pdf, "**3. The subject of the interview.** The real subject turns out to be not the writer but the interviewer, and the real art not literature but curiosity. Singer says that a writer is interested in people, and that he has been practising on the interviewer.")
    para(pdf, "**4. The interviewer's realisation.** He realises that he was an outsider who expected the writer to be what he wanted him to be, rather than seeing him.")
    para(pdf, "**5. The voice.** Singer's answers are sharp, unsentimental and often funny, and the lesson is written as a story rather than a dialogue.")
    para(pdf, "**6. The theme.** A writer is a person who listens and notices; literature is practised in the meeting, not only in the book.")
    para(pdf, "**Conclusion.** The lesson is about sincerity in meeting people: the interview which was supposed to be about the writer becomes a lesson in how to see a person.")
    trick(pdf, "**P-R-S-R-A** - Purpose of the interview, Reversal, Subject swapped, The interviewer realises, Art of the writer. "
               "(In some editions this lesson is not in the syllabus; check your textbook before you study it.)")

    subject_page(pdf, S, "03", "POETRY - THE ANSWERS IN PARAGRAPHS",
                 "Poetry questions are short. Four paragraphs - context, meaning, technique, theme - will do for a five-mark answer.")

    question(pdf, "17", "10", "What is the theme of the poem Hiroshima Child by Nazim Hikmet?", S)
    para(pdf, "**Introduction.** Hiroshima Child is written by the Turkish poet Nazim Hikmet. The speaker is a seven-year-old girl who was killed in the atomic bombing of Hiroshima during the Second World War.")
    para(pdf, "**1. The knocking.** She knocks at every door and is never seen or heard, because she is dead. She has felt neither growth nor hunger since the day the bomb fell.")
    para(pdf, "**2. She asks for nothing.** She visits every home and seeks neither food nor things. I ask for nothing for myself is her refrain, because a dead child cannot want; everything was taken from her.")
    para(pdf, "**3. The repetition.** The line for I am dead, for I am dead returns again and again, like a knock that will not stop. It is the poet's way of keeping our guilt in front of us.")
    para(pdf, "**4. The plea.** All that I need is that for peace you fight today, you fight today. Her demand is not revenge but peace, and not for herself but for the children who are still alive.")
    para(pdf, "**5. Why a dead child speaks.** A living speaker can be argued with; a dead seven-year-old cannot. The poet uses her to press on our conscience.")
    para(pdf, "**6. The message.** The poem is a call for peace and a warning about the cost of war: the loss of life, of innocence, and of the future.")
    para(pdf, "**Conclusion.** Hiroshima Child is that rare poem which is political without being a speech. Its weapon is a child's voice, and it never raises it.")
    trick(pdf, "Five beats: **knocks unseen - dead at seven - asks nothing - I am dead repeated - fight for peace.** "
               "Say: **dead girl, living message.**")

    question(pdf, "18", "10", "Explain the theme of the poem Fear by Khalil Gibran.", S)
    para(pdf, "**Introduction.** Fear is a short philosophical poem by Khalil Gibran, the Lebanese-American author of The Prophet.")
    para(pdf, "**1. The river trembles.** Before entering the sea, a river trembles with fear. She looks back at the path she has travelled, at the hills and the villages she has watered.")
    para(pdf, "**2. What she fears.** She fears that she will disappear into the ocean and lose her name, her banks and her identity.")
    para(pdf, "**3. There is no way back.** But the river cannot return; the current moves forward. Fear cannot stop a river, just as time cannot be reversed.")
    para(pdf, "**4. The risk.** The poet says the river must take the risk of entering the ocean, because only then does she discover that she is not disappearing into the ocean but becoming the ocean.")
    para(pdf, "**5. The application.** The river is every one of us at a moment of change - leaving school, leaving home, facing an examination, beginning a new life. What looks like loss is enlargement.")
    para(pdf, "**6. The message.** Fear is natural, but it must be entered, not avoided. Growth is on the other side of fear.")
    para(pdf, "**Conclusion.** Gibran gives no rules, only a picture, and the picture is enough: the river becomes the sea.")
    trick(pdf, "Four beats: **trembles - looks back - no way back - becomes the ocean.** "
               "One line to quote: not about disappearing into the ocean, but of becoming the ocean.")

    question(pdf, "19", "5", "Why is the poem Goodbye Party for Miss Pushpa T.S. funny?", S)
    para(pdf, "**Context.** The poem by Nissim Ezekiel is a farewell speech at a party for Miss Pushpa, who is going abroad. It is written in the English of a well-meaning but ungrammatical Indian speaker.")
    para(pdf, "**The humour.** The speaker's grammar goes wrong at every step - you are all knowing, I am not so fast in poems myself, she is having so many years experience. "
              "He forgets what he was saying, wanders into his own family history and his father's trip to Burma, and repeats and so on and etcetera.")
    para(pdf, "**The satire.** Ezekiel is not mocking Indians but the empty official speech: the praise made of stock phrases, the guest of honour forgotten in her own farewell, the noise without sincerity. "
              "The comedy is affectionate, because we have all heard this speech.")
    para(pdf, "**The technique.** It is a dramatic monologue without rhyme or metre, and the comedy is dramatic irony: the speaker does not know that he is funny.")
    para(pdf, "**Conclusion.** The poem makes us laugh and still feel sympathetic, and that double effect is Ezekiel's achievement.")
    trick(pdf, "**G-D-S-E** - Grammar goes wrong, Digressions, Stock phrases, Empty ritual.")

    subject_page(pdf, S, "04", "PROSE - THE TWO MOST ASKED",
                 "The prose lessons give five-mark answers, and the Russell essay gives the annotation that appears most often.")
    question(pdf, "20", "10", "Explain Bertrand Russell's advice in How to Avoid Foolish Opinions.", S)
    para(pdf, "**Introduction.** Bertrand Russell, the British philosopher and Nobel laureate of 1950, sets out practical rules for thinking well in this essay.")
    para(pdf, "**1. Observe for yourself.** If a matter can be settled by observation, observe it. Aristotle wrote about the cuttlefish without ever examining one, and most of our opinions are equally second-hand.")
    para(pdf, "**2. Distrust opinions that flatter you.** If a belief makes you feel virtuous or admired, it is probably pleasing your pride rather than describing the world - and that is exactly why it should be suspected.")
    para(pdf, "**3. Seek the opposite view.** Read a book written from the other side; talk to the person who disagrees. This is how Russell himself became less dogmatic and cocksure, by realising the possible reasonableness of a hypothetical opponent.")
    para(pdf, "**4. Argue with yourself.** Construct an imaginary opponent and hold the argument in your head, which is easier than it sounds and more useful than most activity.")
    para(pdf, "**5. Other rules.** Keep beliefs tentative where evidence is thin, learn about other countries and other ages, and beware of the pleasure of feeling right, which turns opinion into a social club.")
    para(pdf, "**6. Tone.** The essay is witty, modest and self-critical. Russell includes himself among the foolish, which is why the advice is acceptable rather than preached.")
    para(pdf, "**Conclusion.** The essay is a short manual for intellectual honesty: observe, distrust flattery, take the opposite view, argue with yourself and stay uncertain.")
    trick(pdf, "**O-F-O-A** - Observe, Flattery (suspect it), Opposite view, Argue with yourself.")

    question(pdf, "21", "5", "What are the main arguments in Solution to Plastic Pollution?", S)
    para(pdf, "**The problem.** Plastic is cheap, light and durable, and those very virtues make it a pollutant: it does not decay, it breaks into micro-particles, and it enters the food chain and the oceans.")
    para(pdf, "**The arguments.** Reduction at source is better than recycling at the end; single-use plastic must be phased out; producers must bear the cost of collection; "
              "recycling needs a market for recycled material; and consumers must change habits. Alternatives such as cloth, paper, glass and biodegradable material need support.")
    para(pdf, "**The Indian experience.** Rules banning certain single-use plastics came into force in 2022, and states and local bodies are responsible for enforcement and for collection and segregation.")
    para(pdf, "**The conclusion.** The lesson argues that plastic pollution is a design problem as much as a waste problem, and that it needs regulation, innovation and habit change together.")
    trick(pdf, "**R-R-P-C** - Reduce, Recycle, Producer responsibility, Consumer habit.")

    subject_page(pdf, S, "05", "THE COMPOSITION MARKS - FORMATS",
                 "Five marks each, and the format alone earns half of them. Learn the shapes below.")

    h2(pdf, "Letter writing - the format")
    table(pdf, ["Part", "What goes there"],
          [["1. Sender's address", "Your address, two or three lines, top left"],
           ["2. Date", "4 December 2026 - written in full"],
           ["3. Salutation", "Dear Sir or Madam for officials; Dear Ravi for a friend"],
           ["4. Subject", "One line, only in formal letters"],
           ["5. Body", "Three paragraphs: why you write, the details, what you want done"],
           ["6. Leave-taking", "Yours faithfully (formal) / Yours affectionately (friend)"],
           ["7. Signature", "Your name, and designation if any"]],
          [52, 128])
    para(pdf, "**Model opening for a complaint.** I wish to bring to your notice a problem that has caused great inconvenience to the residents of our colony. "
              "**Model closing.** I shall be grateful if you would look into the matter at the earliest. **Five marks are given for the format, the tone and the relevance - not for length.**", size=9.0)

    h2(pdf, "Dialogue writing")
    bullets(pdf, [
        "Eight to ten turns only. Two speakers, named. No narrative, no stage directions beyond an occasional bracket.",
        "Each turn must carry one idea and must respond to the previous turn.",
        "Use polite markers: I see your point, that is true, I am afraid, certainly.",
        "End with a resolution, not in the middle of an argument.",
    ])
    h2(pdf, "Curriculum vitae")
    table(pdf, ["Section", "Content"],
          [["Name and address", "Full name, address, phone, email"],
           ["Career objective", "One or two lines stating the post applied for"],
           ["Education", "Degree, institution, year, percentage - in reverse order"],
           ["Experience", "Internships, projects, part-time work"],
           ["Skills", "Languages, software, certificates"],
           ["Achievements", "Prizes, positions of responsibility"],
           ["References", "Two names with designations, or the phrase available on request"]],
          [46, 134])
    h2(pdf, "Note making")
    bullets(pdf, [
        "Read the passage twice. Title it in four to six words.",
        "Use headings and sub-headings with indentation; use abbreviations and a key.",
        "Do not write sentences; write notes. Keep it to a third of the passage.",
        "Add a short summary of three or four sentences at the end if the question asks for it.",
    ])
    trick(pdf, "Formats carry marks. **A**ddress, **D**ate, **S**alutation, **B**ody, **L**eave-taking, **S**ignature = **ADSBLS**. "
               "Miss a part and you lose a mark, not a length penalty.")

    subject_page(pdf, S, "06", "GRAMMAR AND VOCABULARY LISTS",
                 "Small marks each, but certain. Learn the lists as lists, not as prose.")

    h2(pdf, "One-word substitutes - twenty common")
    one_liners(pdf, [
        ("One who writes books", "Author"), ("One who studies stars", "Astronomer"),
        ("A place where books are kept", "Library"), ("One who cannot read", "Illiterate"),
        ("A speech made to oneself", "Soliloquy"), ("A government by the people", "Democracy"),
        ("One who believes in God", "Theist"), ("One who does not believe in God", "Atheist"),
        ("A person who speaks many languages", "Polyglot"), ("A word with the same meaning", "Synonym"),
        ("A word with the opposite meaning", "Antonym"), ("A life story written by oneself", "Autobiography"),
        ("That which cannot be avoided", "Inevitable"), ("That which cannot be defeated", "Invincible"),
        ("One who is present everywhere", "Omnipresent"), ("A medicine that kills germs", "Antiseptic"),
        ("A place where money is coined", "Mint"), ("Fear of water", "Hydrophobia"),
        ("A group of islands", "Archipelago"), ("One who eats too much", "Glutton"),
    ], wq=76, size=8.5)

    h2(pdf, "Common idioms")
    one_liners(pdf, [
        ("To let the cat out of the bag", "To reveal a secret"),
        ("A bolt from the blue", "A sudden shock"),
        ("To burn the midnight oil", "To study or work late at night"),
        ("To be in hot water", "To be in trouble"),
        ("Once in a blue moon", "Very rarely"),
        ("To make both ends meet", "To live within one's income"),
        ("To turn a deaf ear", "To refuse to listen"),
        ("To beat about the bush", "To avoid the main point"),
        ("A wild goose chase", "A useless search"),
        ("To take to one's heels", "To run away"),
        ("To have an axe to grind", "To have a selfish purpose"),
        ("To cry over spilt milk", "To regret what cannot be undone"),
    ], wq=76, size=8.5)

    h2(pdf, "Verb patterns and punctuation - the four rules that are tested")
    bullets(pdf, [
        "**Gerund after prepositions:** He is fond of **reading**. Not: fond of to read.",
        "**Infinitive after certain verbs:** I want **to go**; she refused **to answer**; we hope **to win**.",
        "**Reported speech:** shift the tense back one step and change the pronoun; questions become statements in the order subject-verb.",
        "**Punctuation:** the semicolon separates two closely related sentences; the apostrophe shows possession, not plurality; a question mark is not used after an indirect question.",
    ])

    words(pdf, [("Annotation", "a short explanation of a quoted line"),
                ("Theme", "the central idea of a work"),
                ("Irony", "the opposite of what is expected"),
                ("Protagonist", "the main character"),
                ("Satire", "mocking a fault in order to correct it"),
                ("Monologue", "a long speech by one person"),
                ("Soliloquy", "a speech in which a character speaks his thoughts alone"),
                ("Personification", "giving human qualities to a thing"),
                ("Theme, motif, symbol", "central idea, recurring element, object carrying a meaning"),
                ("Tone", "the attitude of the writer to the subject")])

    pdf.output(os.path.join(OUT, "05_English.pdf"))
    print("english ok")


if __name__ == "__main__":
    main()
