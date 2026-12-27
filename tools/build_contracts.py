"""Builds contracts.html: the new contracts, scene by scene.
python tools/build_contracts.py <folder with the live-test screenshots>
Pictures come from docs/testing/screenshots of the mod (not in its Git)."""
import html, sys, glob, os
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "images" / "contracts"
SRC = Path(sys.argv[1])
EV, EVT = (228, 136, 796, 442), (228, 34, 796, 442)      # event window; the same with the notice above it
SCROLL = (222, 96, 602, 544)
R, G, B = "roll", "go", "back"

def o(text, win=None, lose=None, note=None, hit=None):
    return dict(text=text, win=win, lose=lose, note=note, hit=hit)

def s(pic, part, title, text, opts=(), crop=EV, alt="", after=""):
    return dict(pic=pic, part=part, title=title, text=text, opts=opts, crop=crop, alt=alt, after=after)

JOBS = [
("goods", "Rare Goods", "Kaiser Heinrich wants amber. The leader goes himself, and it goes badly.", "Cologne, then the emperor’s hall at Goslar · January to April 1067", [
 s("49", "Part 1 · Cologne", "Three Prices Before Noon", "By noon everyone in the market of Cologne knows that a stranger is buying for Kaiser Heinrich. The price of amber has gone up twice since I came out of Parnas Menachem’s door. Only Erich has not raised it, and he will not say why.",
  [o("Close my purse, and walk slowly toward the gate.", "Three sellers come after me down the street, each cheaper than the last", "Nobody comes after me"),
   o("“Why is yours still cheap, Erich?”", "It was wet once and has dried again. I pay the price of wet goods for sound ones", "Erich says that he is an honest seller, and I believe it", hit="lose"),
   o("Take a stall, and wait until the news is old.")]),
 s("50", "Trouble", "It Has Been Wet", "One of the bales has stood in water. Nobody can tell me when, or where, or who was meant to be watching it. When I open it the smell comes out first, and a good part of what I bought for Kaiser Heinrich is ruined.",
  [o("Spread it out, and sort it through the night by hand.", "By morning most of it is dry, and what is left can be sold as whole", "By morning all of it smells"),
   o("Pack it again with the dry side up.", "Nobody lifts the top layer", "Somebody lifts the top layer"),
   o("Buy again what was lost.")], crop=EVT, after="Believing Erich brought this on. The notice above the window says how the last choice went, and that there will be trouble. A job has at most one scene like this."),
 s("51", "Part 2 · Cologne", "Three Tolls", "The gate of Cologne takes one toll for goods, a second for strangers, and a third for Jews. The guard has a hand on the first bale. He wants to know what is in it, and whom it is for.",
  [o("Hold up Kaiser Heinrich’s letter, seal first.", "The guard takes one toll, and carries the bale to the cart himself", "The guard has never heard of Kaiser Heinrich, and calls his captain"),
   o("“Dried fish. You are welcome to smell it.”", "The guard waves the fish through with a sleeve over his face", "The guard likes dried fish"),
   o("Pay all three, and ask for a receipt.")]),
 s("52", "Part 3 · Goslar", "Somebody Was Here First", "A peddler came through Kaiser Heinrich’s hall last week and sold him amber for half of what I paid. It lies on the table beside mine. From two steps away they look the same. From one step away, the peddler’s smells of glue.",
  [o("“Come one step closer, and choose.”", "Heinrich chooses mine, and sends riders after the peddler", "Heinrich cannot smell anything. He has had a cold since the hunt"),
   o("“Keep his, then. Adalbert asked me yesterday what I would sell mine for.”", "Heinrich buys mine before I have finished tying it up", "Adalbert is standing behind me, and asks when that was", hit="lose"),
   o("“Then pay me what you paid him.”")]),
 s("53", "The end", "What Is Owed", "Kaiser Heinrich looks at what I have brought, and then at the guests in the hall. “Next time I will buy my own,” he says.",
  [o("There is nothing to say.")], crop=EVT, after="The work went badly, so there is no fee. Compare the endings of the Hebrew letter and the child’s lessons below."),
]),
("taxes", "The Taxes", "Three towns in a row, with the emperor’s clerk beside you.", "Speyer, Mainz and Kaiserslautern · September to October 1067", [
 s("04", "Part 1 · Speyer", "The Wet Ledger", "The tax roll of Speyer has been kept in a cellar that floods. Half of the names have run into each other. The people have come to help me read it, and all of them are sure that their own line says nothing is owed.\n\nDietrich, the clerk whom Kaiser Heinrich has sent along to count with me, looks at the ceiling.",
  [o("Leave the roll, and go out to count chimneys and oxen.", "There are twice as many chimneys as names, and by evening each one has a name", "I count the chimneys twice, and get two answers"),
   o("Take Dietrich to the inn, and ask about last year.", "After the second jug Dietrich remembers every name on the roll", "After the second jug Dietrich sings"),
   o("“Tell me what each of you paid last year, and I will write it down.”", note="No roll. The county is “Taxed Gently” for five years, and the work is no better for it."),
   o("“Whoever has a line has a debt. Pay it.”")]),
 s("54", "Part 2 · Mainz", "The Mill Is Not on the Roll", "The largest building in Mainz is the mill, and the roll does not mention it. It belongs to Prince-Archbishop Siegfried. Dietrich coughs when I put my finger on the empty place. “It has never been on the roll,” he says.",
  [o("Call on Prince-Archbishop Siegfried, and ask him to be the first to pay.", "Siegfried pays in front of the whole street, and the street pays after him", "Siegfried asks me to wait in the yard, and forgets that I am there"),
   o("Ask the miller how many sacks he grinds in a week.", "The miller is proud of his mill, and answers to the sack", "The miller says that he has never counted"),
   o("Leave the line empty, and let Prince-Archbishop Siegfried know that I saw it."),
   o("Write the mill in, and send Prince-Archbishop Siegfried the bill.")]),
 s("55", "Part 3 · Kaiserslautern", "Nothing to Take", "There was hail over Kaiserslautern in the summer. The barns are empty, and the floors have been swept so that I can see it. Our own people in Worms buy their grain here.\n\nDietrich has already dipped the pen.",
  [o("“Then I will take wool and hides, at a fair price.”", "Every house has something, and Dietrich runs out of room on the carts", "The hides are green, and nobody downriver wants them"),
   o("Write to Kaiser Heinrich, and ask for a year.", "Heinrich gives them the year, and has it cried in the market that it was asked for by me", "Heinrich writes back one line: “I asked you for silver.”"),
   o("Pay it for them out of our own chest."), o("Take the seed corn.")]),
]),
("letter", "A Hebrew Letter", "Count Zeisolf has caught a merchant and cannot read his letter.", "The count’s court · November to December 1067", [
 s("56", "Part 1", "Forty Vessels Under the Straw", "The letter that Friedrich took from Yair at the gate has been read already by a clerk who knew half of the alphabet. He has told Count Zeisolf that it speaks of forty weapons under the straw.\n\nThe word is kelim. It can mean weapons. It can also mean pots.",
  [o("“Send someone to look under the straw.”", "The guard comes back with a pot in each hand", "The guard comes back with a pot, and a knife from the kitchen, and holds up the knife"),
   o("Read the line again, with the one after it.", "“And two are cracked,” says the next line. Zeisolf laughs first", "The next line has been under a boot, and cannot be read"),
   o("“I would not swear that they are pots.”")]),
 s("57", "Part 2", "What Was That?", "They let me talk to Yair through the door, to ask about a word that has run. He answers me in Hebrew, very fast: “Do not read them the line about the silver. My children eat from it.”\n\nThe guard asks me what he said.",
  [o("“That the word is Tuesday.”", "The guard repeats it to Count Zeisolf with great care: the word is Tuesday", "“That was a long word for Tuesday,” says the guard"),
   o("“That he is hungry, and so would you be.”", "The guard brings bread, and stands further from the door", "The guard says that hungry people answer more questions"),
   o("Tell the guard about the silver.")]),
 s("58", "Part 3", "The Last Page", "I have read Count Zeisolf the last page, and there is nothing in it that a merchant should not write. He is looking at Yair the way one looks at a horse that somebody else has paid for.\n\n“And if I keep him until somebody comes with money?”",
  [o("“Then every merchant on this road will go around you.”", "Zeisolf thinks of the tolls, and tells the guard to find Yair his boots", "“Let them,” says Zeisolf"),
   o("“You asked me what the letter says. It says that he should go home.”", "Zeisolf has been given a way to be generous, and takes it", "Zeisolf says that he can read faces, if not letters"),
   o("Pay for him myself."), o("“That is your affair, and not mine.”")]),
 s("59t", "The end", "What Is Owed", "Yair has been given back his letter and his boots, and has bowed to me in front of everyone, much too low. Count Zeisolf waits until the door is shut.\n\n“You read for me, and you did not read against him,” he says. “I noticed that. What do I owe you?”",
  [o("“The fee we agreed on, for the community’s chest.”"), o("“Send me every Hebrew letter that comes to your gate. Every one.”", note="Only this kind of work can earn this.")]),
]),
("scripture", "A Translation of Scripture", "Count Udalrich wants our Bible in his own language, with his bishop watching.", "Kaiserslautern · October to November 1074", [
 s("40", "Who goes?", "Who Goes?", "Count Udalrich wants our Scriptures in his own language, and somebody to sit at his court until it is done. Suffragan Bishop Ferdinand leads the prayers there, and will be reading over that person’s shoulder.",
  [o("I will go myself."), o("Send Yair."), o("Write to Count Udalrich that it cannot be done.")]),
 s("41", "Part 1", "The Seventh Chapter of Isaiah", "Count Udalrich wants our Prophets set beside his own, line against line. Suffragan Bishop Ferdinand, who leads the prayers here, sits with me while I work, and at the seventh chapter of Isaiah he puts a finger on the page.\n\n“You have written ‘a young woman’,” he says. “Our book says ‘a virgin’.”",
  [o("Show him every other place where the word stands.", "There are eight other places, and in none of them will it bear what Ferdinand wants", "I can find only two other places, and Ferdinand knows a third", hit="win"),
   o("“I will write both, and mark which is ours.”", "Ferdinand asks for the mark to be a small one, and takes his finger off the page", "Ferdinand asks for a different mark: a line through ours"),
   o("“Then tell me what to write.”")]),
 s("42", "In between", "The contract window keeps count", "“I am in Lautern, and at work. The second of three parts. So far it goes well.”\n\nBelow it are the ways he can pay: the fee, or a favor.", crop=SCROLL),
 s("44", "Part 2", "Is All of It Like This?", "Count Udalrich has come to see how far I am. I am in Leviticus. He reads a page about the fat of the sheep, and another about the fat of the goat, and turns to me.\n\n“Is all of it like this?” he asks.",
  [o("Tell him the story of David, and where to find it.", "Udalrich stays until supper, and asks what became of Bathsheba", "Udalrich knows the story of David. He has it on a tapestry"),
   o("“It is a law book. What does yours say about sheep?”", "We find that his own law about sheep is longer", "Udalrich has no law about sheep, and is proud of it", hit="lose"),
   o("Move David to the front."), o("“All of it is like this until the end of the book.”")]),
 s("45", "Trouble", "Pages in the Fire", "Three of my finished pages have been in the fire. The edges are still on the hearth. Suffragan Bishop Ferdinand says that it must have been the wind, and that God sends the wind.",
  [o("Write them again tonight, from memory.", "In the morning the three pages are back on the table, and Ferdinand counts them", "In the morning I have two pages, and I am not sure of the second"),
   o("Ask the girl who lays the fire who was here.", "She will not say, but she looks at Ferdinand, and Ferdinand is in the room", "She says that it was me"),
   o("Lock the rest in a chest, and begin the three again.")], crop=EVT),
 s("19", "The same work elsewhere · Constantinople, 1069", "Let Us Make Man", "I have been given a table by the window and Ecumenical Patriarch Ioannes to watch me. We are on the first page. “Let us make man,” I write, and Ecumenical Patriarch Ioannes asks me to stop there.\n\n“Us,” he says. “Who is us?”",
  [o("“Kings speak so. Read the next line.”", "The next line says “and He made”, one alone, and Ioannes reads it twice", "Ioannes asks me to show him a king who speaks so, and I cannot think of one"),
   o("“You have waited for that word since breakfast.”", "Ioannes laughs. He has waited for it since I was hired", "Ioannes was not at breakfast. He is fasting"),
   o("Leave a wide margin, for Ecumenical Patriarch Ioannes to write in.")], after="Another court, and another first scene for the same kind of work. A scene you have seen stays away for fifteen years."),
]),
("child", "A Child’s Lessons", "The emperor’s six-year-old son has been told that you know everything.", "Worms · January to February 1075", [
 s("46", "Part 1", "How Many Fish", "Kaiser Heinrich has hired me to teach Prince Heinrich, who is 6. He has been told that I know everything, and means to find out whether that is true.\n\n“How many fish are there?” he asks.",
  [o("“Nobody has counted. How would you do it?”", "Heinrich thinks until supper, and comes back with a plan and a net", "Heinrich says that he would ask somebody who knew"),
   o("“Come to the market. We will start with one.”", "Heinrich counts the fish on six stalls, and adds them up without fingers", "Heinrich counts the fish on one stall, and falls in love with the eel"),
   o("“Four thousand and eleven.”")]),
 s("47", "Part 3", "The Examination", "Kaiser Heinrich has sent for us both. He wants to hear what has been learned, and does not say how he means to find out. Then he puts a purse on the table in front of Prince Heinrich.\n\n“How would you spend this?” he asks.",
  [o("Look at the window, where we counted the winter.", "Heinrich asks how many people have to live on it", "Heinrich asks whether he may keep it"),
   o("“Begin with what you do not know,” I say.", "The boy asks Kaiser Heinrich three questions, and Heinrich has to think about the third", "“I do not know,” says the boy, and stops there", hit="win"),
   o("Say nothing. He can do this alone.")], after="No picture was taken of part 2."),
 s("48", "The end", "What Is Owed", "Prince Heinrich asked Kaiser Heinrich at the table why the moon follows the cart, and would not accept the answer. Kaiser Heinrich is very tired, and very proud.\n\n“What do I owe you?” he asks.",
  [o("“The fee we agreed on, for the community’s chest.”"), o("“Keep the silver. One day I may ask you for something.”"), o("“No silver. Let there be letters between us.”", note="A pupil who writes to you. Only teaching can earn this.")], crop=EVT),
]),
("accounts", "The Bishop’s Accounts", "Someone is stealing. You look in one place, and then have to say a name.", "Prince-Bishop Tedisio’s house · January to February 1068", [
 s("06", "Part 1", "The Silver Goes Somewhere", "More silver comes into Prince-Bishop Tedisio’s house than there is in Prince-Bishop Tedisio’s house. He has noticed, and he does not know whom to ask. Robaldo keeps the books. Klara keeps the cellar. Each of them has told me, in private, to look closely at the other.",
  [o("Sit down with the account books.", "I find what the books are hiding", "I find that the books add up, which tells me only that somebody can add"),
   o("Sit down with the servants.", "The servants know, as they always do", "The servants know, and they are not telling me"),
   o("Sit down to supper with Robaldo and Klara, and watch.", "By the end of the meal I have seen what I came to see", "By the end of the meal they have asked me more than I asked them")]),
 s("07", "Part 3", "A Name", "Prince-Bishop Tedisio has sent everyone else out, except for Robaldo and Klara. “So,” he says to me. “Who?”",
  [o("“Robaldo.”"), o("“Klara.”"), o("“May I tell you this alone, on a Thursday?”"), o("“It is lost. I cannot tell you where.”")],
  after="When the searching goes well, a clue is added to this text. Each clue points to one of the three answers. This test found none, so the leader has to guess. No picture was taken of part 2."),
]),
("envoy", "An Envoy", "The emperor sends presents to a khan nobody here has met. Basmat goes instead of the leader, and writes.", "The court of the Kimeks · January to March 1073", [
 s("26", "Who goes?", "Someone to Send", "Kaiser Heinrich has had a cloak, two hawks and a silver basin laid out in the hall, and walks around them. They are for Yabghu Kozel, to whom nobody here has ever sent anything, and somebody has to take them there.\n\n“What do they like, over there?” he asks me.",
  [o("“I will go myself.”"), o("“Send Basmat. She listens before she speaks.”", hit="go"), o("“Send someone who can be spared. I can’t.”")]),
 s("27", "The road’s end", "The Audience", "Basmat writes that she was told where to stand, how low to bow, and for how long. Then the doors were opened, and there was Yabghu Kozel.\n\nThe hawks that Kaiser Heinrich sends as a gift have traveled badly, and one of them bites a chamberlain. Kozel laughs, which nobody in the hall seems to have expected.",
  [o("Greet him in his own language.", "The whole hall stops whispering, to listen", "One wrong word, and the hall laughs"),
   o("“First, a few things Kaiser Heinrich asks you to accept.”"),
   o("Find an interpreter, and speak slowly.", "The interpreter is better than the speech", "The interpreter makes it shorter, and ruder")]),
 s("28", "The answer", "Something in Return", "“Yabghu Kozel has tried on the cloak that Heinrich sent, and has not taken it off again,” Basmat writes. “Now he asks what Heinrich would like, and what I would like, who came all this way. I said that I would think about it until morning.”",
  [o("“Kaiser Heinrich would like a friend.”", "Kozel swears friendship before the whole hall", "Kozel says nothing about friendship"),
   o("“There are Jews in your lands. Be good to them.”"), o("“You have a white bear. Heinrich has never seen one.”")]),
]),
("poem", "A Poem", "Count Zeisolf wants to be praised.", "May to June 1072", [
 s("24", "Part 1", "What the Verses Are For", "Count Zeisolf wants to be praised, and has been good enough to tell me for what: open hands, a strong arm, justice, and good teeth.",
  [o("Ask Count Zeisolf to walk with me, and to talk.", "He tells me one small thing that is true, and I know that the poem is in it", "He tells me what he would like to hear"),
   o("Ask in the kitchen.", "The kitchen gives me a story that nobody would dare to tell Count Zeisolf, and it is a tender one", "The kitchen gives me a story that I cannot use"),
   o("Ask to see what the others have written.", "I read all of it, and now I know what not to say", "I read all of it, and now I cannot stop hearing it")]),
 s("25", "Trouble", "It Has Been Said Before", "I have read four lines of it to Count Zeisolf and a few friends, to see how it sits. Berthold gets up and finishes the fifth for me. It is an old song, he says. His grandmother sang it. Several people nod.",
  [o("Finish the sixth line for him, and the seventh, differently.", "Berthold has no eighth line ready, and I have", "Berthold has an eighth line ready"),
   o("“Then she was a great poet. What was her name?”", "Berthold cannot think of his grandmother’s name", "Berthold tells us her name, and where she is buried"),
   o("Tear it up, and begin again tonight.")], after="The rest of the poem was not photographed."),
]),
("post", "An Empty Post", "Another community needs a judge, and asks whom you would give up.", "Speyer · February 1072", [
 s("22", "The question", "Whom Would I Send?", "Parnas Qalonimus writes from Speyer. Yaqqar, who has judged there for as long as anyone remembers, is 57, and last month told both sides that they were right. They need someone to take over the chair. Qalonimus asks whom I would send.\n\nGad could do it. I would miss him by the second evening.",
  [o("“Pack your books, Gad.”", note="Gad may leave for good, and will say who taught him.", hit="go"), o("“I have nobody who is ready, and I will not pretend.”")]),
 s("23", "In Speyer", "A Question From the Back Bench", "I have come to Speyer with Gad, whom I named for the post. The whole community is in the study hall, and nobody has said that this is a test. Then an old man on the back bench asks him a question, and it is a hard one.",
  [o("Let Gad answer.", "Gad answers, and then asks the old man one, and there is laughing", "Gad answers the question he had prepared for"),
   o("Ask the old man what he would say himself.", "He has been waiting to say it since his wedding, and now he likes both of us", "He says that he is not the one who wants the house and the firewood"),
   o("“That is enough for one day. Ask him again tomorrow.”")]),
]),
("debt", "A Debt to Recover", "The new emperor in Constantinople owes you gold and is never at home.", "Constantinople · September 1074 to July 1075", [
 s("34", "The offer", "A Debt to Recover", "“Basileus Michael borrowed from our chest years ago, still owes 98 gold, and does not answer letters about it. We have the bond.”", crop=SCROLL),
 s("36", "Part 1", "The Bench by the Door", "I have been on the bench by the door for three days. Everybody who comes after me goes in before me. Tryphon has told me that Basileus Michael is hunting, that he is ill, and that he is in Rome.",
  [o("Unroll the bond, and read it to whoever sits down beside me.", "On the second reading Tryphon comes out in a hurry, and I am shown in", "On the second reading I am alone on the bench"),
   o("Go in with the man who brings the wood.", "Michael is at the table, in good health, and not in Rome", "Tryphon counts the men who bring the wood"),
   o("Stay on the bench.")]),
 s("37", "Part 2", "New Horses", "Basileus Michael says that there is no money, and turns out his purse to show me. Through the window I can see the yard. There are four horses in it that were not there when I came, and a boy is brushing the first one.",
  [o("Go to the window, and admire them one by one, with a price.", "By the fourth horse we have arrived at what he owes", "Michael says that they are his brother’s, and so is the boy", hit="lose"),
   o("Tell him the one about the poor man’s lamb.", "“You are the man,” says Michael, before I can. He knows his Bible", "Michael thinks that it is a story about sheep"),
   o("“Then I will come again when you have sold one.”")]),
 s("38", "The end", "An Old Bond", "Basileus Michael borrowed from our chest years ago, and has stopped answering my letters about it. The bond has been in the chest so long that the wax has cracked.\n\nCount Zeisolf would buy the bond from us for less than it is worth. He does not send letters to people who owe him money. He sends men.",
  [o("Sell it to Zeisolf."), o("“Pay with what you have. Wool, oil, timber.”", "The wagons come full", "The wool is wet, and the oil has turned", hit="lose"),
   o("Tear it up in front of him, and let him remember it.", note="He owes no more gold. He owes you a favor."), o("Put it back in the chest.")]),
 s("39", "Afterwards", "39 gold of 98", "The wool was wet, and the oil had turned. Basileus Michael no longer owes us anything.", crop=(228, 20, 796, 442)),
]),
("loan", "A Loan", "A loan goes on for years: what it is for, what stands behind it, where it went, and the day it is due.", "Worms · January 1069 to July 1071", [
 s("11", "The asking", "What the Money Is For", "Kaiser Heinrich owes the butcher, the smith and the wine merchant, and all three of them have stopped bowing. He asks me for a loan in the voice of someone asking about the weather.\n\nHis steward spreads the account book on the table, and keeps one hand over the last page.",
  [o("“Show me the last page.”", "The last page is a list of what has been pledged already, and the silver plate is not on it", "The last page is a list of names that I cannot place"),
   o("On the way out, talk to the butcher.", "The butcher tells me what is still in the house, down to the silver plate", "The butcher would like to borrow something too"),
   o("Peninah will ask the moneychangers what Kaiser Heinrich owes.", "The moneychangers have a list, and the silver plate is not on it", "The moneychangers want to know why we are asking"),
   o("“Kaiser Heinrich’s word is enough for me.”")]),
 s("12", "The terms · if you found out nothing", "What Stands Behind It", "Kaiser Heinrich wants an answer. I know no more about what he already owes than the steward has told me.\n\nThe chest stands open behind me. Every coin in it belongs to somebody in Worms who will ask me about it.",
  [o("“The whole sum, at the usual interest.”"), o("“No interest. But the bridge toll is ours until it is paid.”"), o("“No interest, and no pledge. I only want you to remember it.”"), o("“Half of it.”"), o("“No. Close the book.”")]),
 s("16", "The terms · if you did · another loan, 1071", "What Stands Behind It", "Basileus Konstantinos wants an answer. I know more now than the steward wanted me to: the mill and the market dues are pledged to other people, and the silver plate is not.",
  [o("“The whole sum. Your silver plate stays with us until it is paid.”", note="Only offered if you found out about the plate.")]),
 s("14", "A year later", "Where the Money Went", "Kaiser Heinrich paid the butcher, and was so relieved that he gave a feast for two hundred people. The butcher has been asked to wait again.",
  [o("Go to Kaiser Heinrich, and say whose money it was.", "Kaiser Heinrich listens to the end, and is ashamed", "Kaiser Heinrich has never been spoken to like that, and says so"), o("Write it down, and wait for the day.")]),
 s("15", "The end", "The Day It Is Due", "The day has come, and so has Kaiser Heinrich’s steward, with two men and a chest. He counts it out on my table twice, once for me and once for himself. It is all there.",
  [o("Give back the bond, and pour the steward a cup of wine."), o("“Tell Kaiser Heinrich to keep the interest.”")], after="He can also ask for another year, or not remember borrowing anything. Those endings have choices of their own."),
]),
]

STEPS = [
 ("60s-offers", "1", "An offer comes", "A line in the feed, and a scroll on the map where the lord lives. At the normal setting about one to three come in a year. Letting one run out costs nothing.", "Map of the Rhineland with three contract scrolls and lines saying that a lord has work for us"),
 ("01", "2", "Who goes?", "You, somebody you can spare, or nobody. The tooltip gives the real odds for the person you would send: here Peninah has 52% to do it well, 40% fairly and 7% badly.", "Event window: Who Goes? with Peninah's odds in a tooltip"),
 ("02", "3a", "You go", "The ordinary travel planner opens. The work happens where you arrive, in up to three parts.", "Travel planner with a route from Worms to Cologne"),
 ("10", "3b", "You send someone", "You stay at home. Months later there is one report. Shimon is back, thinner, and in a very good mood.", "Event window: Shimon Is Back"),
 ("08", "4", "What is owed", "Good work is paid the way you choose: the fee, a favor for later, or something only that kind of work gives. Here it is a seal that opens gates.", "Event window: What Is Owed, with three ways to be paid"),
]

FIXED = [
 ("Fixed, and seen working since", "A delay on the road, or turning back, could lose the job. Two jobs taken on one day got in each other’s way."),
 ("Fixed, not seen in the game yet", "Broken text in one ending and missing headings in the contract window. “The Post” named the wrong town. “He will have to wait until I am back” asked again while you were still on the road."),
 ("Not played yet", "Hebrew lessons in person, the end of an empty post, and what a poem earns."),
 ("Still weak", "When someone you sent does well, the report is always the same."),
]

SHORT = dict(goods='Rare Goods', taxes='Taxes', letter='Hebrew letter', scripture='Scripture', child='Child’s lessons', accounts='Accounts', envoy='Envoy', poem='Poem', post='Empty post', debt='Debt', loan='Loan')

def esc(t): return html.escape(t, quote=False)
def paras(t): return "".join(f"<p>{esc(p)}</p>" for p in t.split("\n\n"))

def find(pic):
    if pic == "60s-offers": pat = "2026-12-27-remaining-features/59-*.jpg"
    elif pic == "59t": pat = "2026-12-27-contracts/59-*.jpg"
    else: pat = f"2026-12-27-contracts/{pic}-*.jpg"
    f = sorted(SRC.glob(pat)); assert len(f) == 1, (pic, f); return f[0]

def picture(pic, crop, alt, lazy=True):
    im = Image.open(find(pic)).convert("RGB"); OUT.mkdir(parents=True, exist_ok=True)
    full = OUT / f"{pic}-full.jpg"
    full.write_bytes(find(pic).read_bytes())
    c = im.crop(crop); small = OUT / f"{pic}.jpg"; c.save(small, quality=90, optimize=True)
    return (f'<a class="shot" href="images/contracts/{full.name}" title="Open the whole screen">'
            f'<img src="images/contracts/{small.name}" width="{c.width}" height="{c.height}" alt="{html.escape(alt)}"{" loading=lazy" if lazy else ""}></a>')

def option(x):
    chosen = ' class="chosen"' if x["hit"] else ""
    out = [f'<li{chosen}><span class="say">{esc(x["text"])}</span>']
    if x["hit"]: out.append('<span class="tag">Chosen in the test</span>')
    if x["win"]:
        for kind, label in (("win", "If it works"), ("lose", "If it fails")):
            out.append(f'<span class="res {kind}{" hit" if x["hit"] == kind else ""}"><b>{label}{", as here" if x["hit"] == kind else ""}:</b> {esc(x[kind])}</span>')
    if x["note"]: out.append(f'<span class="res">{esc(x["note"])}</span>')
    return "".join(out) + "</li>"

def scene(x):
    trouble = " trouble" if x["part"] == "Trouble" else ""
    opts = f'<ul class="opts">{"".join(map(option, x["opts"]))}</ul>' if x["opts"] else ""
    after = f'<p class="after">{esc(x["after"])}</p>' if x["after"] else ""
    tall = " tall" if x["crop"] == SCROLL else ""
    return (f'<li class="scene{trouble}{tall}">{picture(x["pic"], x["crop"], "Game screenshot: " + x["title"])}'
            f'<div class="words"><p class="part">{esc(x["part"])}</p><h3>{esc(x["title"])}</h3><div class="story">{paras(x["text"])}</div>{opts}{after}</div></li>')

CSS = """
:root{color-scheme:dark;--bg:#101719;--panel:#182225;--ink:#edf0e9;--muted:#b2bfbd;--gold:#d9bd77;--line:#354345;--good:#9cc68f;--bad:#e59a84}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:4.5rem}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{margin:0;background:var(--bg);color:var(--ink);font:1.05rem/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:var(--gold);text-underline-offset:.25em}a:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
.wrap{width:min(1200px,calc(100% - 2.5rem));margin:auto}
.mast{border-bottom:1px solid var(--line)}.mast .wrap{display:flex;justify-content:space-between;gap:1rem;padding:1rem 0;font-size:.95rem}
.brand{font-weight:700;letter-spacing:.2em;color:var(--ink);text-decoration:none}
h1,h2,h3{font-family:Georgia,"Times New Roman",serif;font-weight:400;line-height:1.15;text-wrap:balance}
h1{font-size:clamp(2.4rem,6vw,4.2rem);margin:3.2rem 0 1rem;letter-spacing:-.02em}h2{font-size:clamp(1.8rem,3.4vw,2.6rem);margin:0 0 .4rem}h3{font-size:1.45rem;margin:.1rem 0 .7rem}
.intro{font-size:1.15rem;max-width:44rem;color:var(--muted)}
.steps{list-style:none;margin:2rem 0 0;padding:0;display:grid;grid-template-columns:repeat(6,1fr);gap:1.4rem}
.steps li{grid-column:span 2;display:flex;flex-direction:column}.steps li:nth-child(4){grid-column:2/span 2}
.steps .shot img{aspect-ratio:568/306;object-fit:cover;object-position:top}
.steps h3{font-size:1.2rem;margin:.8rem 0 .3rem}.steps h3 b{color:var(--gold);font-weight:400;margin-right:.45rem}.steps p{margin:0;color:var(--muted);font-size:.98rem}
.shot{display:block;line-height:0}.shot img{width:100%;height:auto;border:1px solid var(--line);border-radius:4px}.shot:hover img{border-color:var(--gold)}
nav.jobs{position:sticky;top:0;z-index:2;background:var(--bg);border-block:1px solid var(--line);margin-top:3.5rem}
nav.jobs .wrap{display:flex;flex-wrap:wrap;gap:.3rem 1.3rem;padding:.8rem 0;white-space:nowrap;font-size:.95rem}nav.jobs a{color:var(--ink);text-decoration:none}nav.jobs a:hover{color:var(--gold)}
.job{padding:3.6rem 0 1rem;border-bottom:1px solid var(--line)}.job>.wrap>p{margin:0;max-width:44rem}.job .when{color:var(--muted);font-size:.95rem}
.scenes{list-style:none;margin:2.2rem 0 0;padding:0}
.scene{display:grid;grid-template-columns:minmax(0,1.12fr) minmax(0,1fr);gap:2.2rem;align-items:start;padding-bottom:3rem}
.scene .shot{position:sticky;top:4.6rem}.scene.tall .shot{max-width:380px;justify-self:center}
.part{margin:0;color:var(--gold);font-size:.95rem}.trouble .part{color:var(--bad)}
.story p{margin:0 0 .7rem}.story{font-family:Georgia,"Times New Roman",serif;font-size:1.08rem}
.opts{list-style:none;margin:1.1rem 0 0;padding:0;border-top:1px solid var(--line)}
.opts li{padding:.7rem 0;border-bottom:1px solid var(--line)}.opts .say{display:block;font-weight:600}
.opts .chosen{background:var(--panel);margin:0 -.9rem;padding:.7rem .9rem}.tag{color:var(--gold);font-size:.9rem;display:block}
.res{display:block;color:var(--muted);font-size:.95rem;margin-top:.15rem}.res b{font-weight:500}.res.win b{color:var(--good)}.res.lose b{color:var(--bad)}.res.hit{color:var(--ink)}
.after{color:var(--muted);font-size:.95rem;margin:1rem 0 0}
.state{padding:3.5rem 0}.state dl{display:grid;grid-template-columns:minmax(12rem,1fr) 3fr;gap:.9rem 2rem;max-width:56rem}.state dt{font-weight:600}.state dd{margin:0;color:var(--muted)}
footer{border-top:1px solid var(--line);padding:1.6rem 0 3rem;color:var(--muted);font-size:.95rem}
@media(max-width:1180px){html{scroll-padding-top:6rem}.scene .shot{top:6rem}}@media(max-width:820px){html{scroll-padding-top:4rem}nav.jobs .wrap{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}.steps{grid-template-columns:1fr}.steps li,.steps li:nth-child(4){grid-column:auto}.scene{grid-template-columns:minmax(0,1fr);gap:1rem}.scene .shot{position:static}.state dl{grid-template-columns:1fr;gap:.2rem}.state dd{margin-bottom:1rem}}
"""

def main():
    steps = ""
    for pic, n, title, text, alt in STEPS:
        crop = {"60s-offers": (330, 60, 1024, 434), "02": (0, 96, 1024, 576), "01": (80, 136, 796, 566)}.get(pic, EV)
        steps += f'<li>{picture(pic, crop, alt, False)}<h3><b>{n}</b>{title}</h3><p>{esc(text)}</p></li>'
    nav = "".join(f'<a href="#{i}">{esc(SHORT.get(i, n))}</a>' for i, n, *_ in JOBS) + '<a href="#state">What is left</a>'
    jobs = "".join(f'<section class="job" id="{i}"><div class="wrap"><h2>{esc(n)}</h2><p>{esc(lead)}</p><p class="when">{esc(when)}</p><ol class="scenes">{"".join(map(scene, sc))}</ol></div></section>' for i, n, lead, when, sc in JOBS)
    state = "".join(f"<dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in FIXED)
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Contracts, scene by scene — Kehillah playtests</title>
<meta name="description" content="How the rebuilt contracts of the Jewish Communities mod play, in screenshots from the live test of 27 December 2026."><meta name="theme-color" content="#101719"><style>{CSS}</style></head><body>
<div class="mast"><div class="wrap"><a class="brand" href="index.html">KEHILLAH</a><a href="index.html">All playtests</a></div></div>
<main><div class="wrap"><h1>Contracts, scene by scene</h1>
<p class="intro">A lord has work for your community. You used to press a button and wait. Now somebody has to go there and do it. These pictures are from the live test of 27 December 2026, played as Isaac ha-Levi of Worms.</p>
<p class="intro">Beside each picture are the choices. Those that roll a skill show both results. The others have no roll, and usually cost something instead.</p>
<h2 style="margin-top:3rem">How a job goes</h2><ol class="steps">{steps}</ol></div>
<nav class="jobs" aria-label="Jobs"><div class="wrap">{nav}</div></nav>
{jobs}
<section class="state" id="state"><div class="wrap"><h2>What is left</h2><dl>{state}</dl></div></section></main>
<footer><div class="wrap">Most of these jobs were started with test commands, often several at once, so the dates overlap. The boxes with ID numbers belong to the game’s debug mode. Select a picture to see the whole screen.</div></footer>
</body></html>
"""
    (ROOT / "contracts.html").write_text(page, encoding="utf-8", newline="\n")
    print(len(page), sum(len(j[4]) for j in JOBS), "scenes")
main()
