"""Card content. Condensed from the full-page versions. No em dashes."""

def t(head, rows):
    h = ''.join(f'<th>{x}</th>' for x in head)
    r = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in row) + '</tr>' for row in rows)
    return f'<table><tr>{h}</tr>{r}</table>'

# ---------------- Quick Start ----------------
PARA = dict(icon='handshake', kick='Quick Start Card', title='New para: your first week',
 who='For paraeducators working with a student who uses AAC',
 front=f"""<p>The iPad in this room runs Proloquo2Go. For students who don't use speech as their main way to talk, it's their voice. When a student taps a button, respond the same way you would if they had said it out loud.</p>
<h2>Your three jobs this week</h2>
{t(['Job','What it looks like'],[
 ['<b>Keep it ready</b>','Charged, on, and within the student\'s reach in every activity.'],
 ['<b>Answer every time</b>','A tap, a gesture or a sound is a message. Say it back, act on it, or acknowledge it.'],
 ['<b>Model one or two words</b>','Touch a word on the device while you say it, at snack, circle or a transition. You don\'t have to be good at it. Just try.']])}
<div class="tip">The device isn't a therapy tool or a reward. It belongs with the student all day, at lunch, recess and transitions too.</div>""",
 back=f"""<h2>Three things never to do</h2>
{t(['Never','Why'],[
 ['<b>Move a student\'s hand</b> to press a button','The message becomes yours, and it teaches the student that adults can move their body without asking.'],
 ['<b>Take the device away</b> or make a student earn it','It\'s their voice, not a reward or a consequence.'],
 ['<b>Move or delete words</b>','Students find words by where they live. If a word is missing, tell the teacher.']])}
<h2>Who to ask</h2>
{t(['Question','Ask'],[
 ['Device won\'t work','The teacher, then Device Quick Fixes on the Rialto AAC website'],
 ['How to find a word','The teacher or site SLP'],
 ['A student\'s communication','The site SLP'],
 ['Anything else','Jerry Butanda, District AAC Specialist']])}
<div class="tip">Nobody expects you to know everything on day one. Ask freely.</div>""")

GENED = dict(icon='school', kick='Quick Start Card', title='A student who uses AAC is in your class',
 who='For general education teachers',
 front=f"""<p>You don't need to be an AAC expert. This student talks by tapping buttons on an iPad with Proloquo2Go. It's a communication tool, the same way speech is yours, and it stays with the student your whole period.</p>
<h2>The one thing that matters most</h2>
<p>When the student taps the device, gestures, makes a sound or looks at you to communicate, <b>respond</b>. You don't need to know how the device works, prompt the student to use it, or check for the "right" button.</p>
{t(['If the student taps...','You...'],[
 ['<b>help</b>','Help.'],
 ['<b>stop</b>','Stop what\'s happening, then check in.'],
 ['Something you don\'t understand','Say "I\'m not sure what you mean yet. Take your time," and wait.']])}""",
 back=f"""<h2>In your room</h2>
{t(['When','Do this'],[
 ['The student arrives','Device on the desk or in its holder, in reach, all period.'],
 ['It talks at an awkward moment','Respond to the message, then carry on. Don\'t routinely mute it.'],
 ['You ask a question','Wait about ten seconds before moving on.'],
 ['Your lesson has new words','Send the list to the ESN teacher or SLP. Never move or delete existing words.'],
 ['A classmate asks about it','"This is how [name] talks. If they tap something, answer like they said it."'],
 ['It dies or freezes','Tell the para or ESN teacher.'],
 ['It says something worrying','Treat it exactly like spoken words. Follow reporting procedures.']])}
<div class="no"><b>Never</b> take the device away or out of reach, even as a consequence. Never move the student's hand to press buttons. Point to the screen and let them press.</div>
<p style="font-size:8pt">Questions: the student's ESN teacher, case carrier or SLP.</p>""")

# ---------------- Strategy ----------------
WAIT = dict(icon='hourglass', kick='Classroom Strategy Card 1', title='Wait time',
 who='For ESN teachers and paraeducators',
 front="""<p>Wait time is the pause after you model a word or open a chance to talk. Silence feels awkward, so we ask again, rephrase or move on, and the student loses the chance to answer.</p>
<p>Students who use AAC need a lot more time to find and tap a word than speaking peers. Ten to fifteen seconds is a reasonable start.</p>
<h2>Try the ten count</h2>
<ol><li>Model a word or ask a real question.</li>
<li>Count to ten in your head with a relaxed, interested face.</li>
<li>If the student responds, respond naturally.</li>
<li>If ten seconds pass, say "Okay, let's keep going" and move on without asking again.</li></ol>
<div class="tip">Another student jumps in? "Let's give [name] a moment." That teaches the whole class to wait.</div>""",
 back=f"""<h2>What it looks like</h2>
{t(['Without wait time','With wait time'],[
 ['You tap <b>want</b>: "Want! Do you want a cracker? Here, do you want it?" The student, swamped by questions, doesn\'t answer.','You tap <b>want</b>, say "Want," and wait quietly. After eight seconds the student taps <b>want</b>. "You want a cracker! Here you go."'],
 ['You model <b>go outside</b>, then "Okay everyone, line up!" The student reaches for the device and gets swept along.','You model <b>go outside</b> and pause near the device. The student taps <b>go</b> before the line moves.']])}
<p><b>What if the student never responds?</b> That's information, not failure. They still needed the ten seconds. Note it, and talk with the SLP if it's a pattern.</p>
<div class="tip"><b>This week:</b> pick one activity a day where you'll count to ten after modeling. Put a small "W" sticky note there as a reminder.</div>""")

TEMPT = dict(icon='cookie', kick='Classroom Strategy Card 2', title='Communication temptations',
 who='For ESN teachers and paraeducators',
 front="""<p>A communication temptation is a moment you set up that gives a student a reason to talk, without requiring it. You open the door and wait. The student decides whether to walk through.</p>
<p>Adults are good at meeting needs before students ask. Notice when you're about to do something the student could tell you about, and pause.</p>
<h2>A temptation, not a test</h2>
<ul><li>Stay relaxed and expectant, not watchful and tense.</li>
<li>A reach, a look, a sound or a tap all count. Respond right away.</li>
<li>No response after your wait? Meet the need without comment and move on.</li>
<li>Keep pauses to seconds. Never withhold something a student needs.</li>
<li>Never use the device itself as the tempting item.</li></ul>
<div class="tip">If a student gets upset, meet the need right away. Next time, try a shorter pause or a gentler setup.</div>""",
 back=f"""{t(['When','The temptation','Room for'],[
 ['Snack','Give one piece and pause, looking interested.','more, want'],
 ['Play','Wind up a toy and let it stop, or pause a song.','more, again, go, help'],
 ['Art','Hand out paper but keep the glue in sight and out of reach.','give me, help, that'],
 ['Story','Stop mid-sentence on a page the student loves.','more, read, turn'],
 ['Getting ready','Put on one shoe, then pause with the other.','more, on'],
 ['Transitions','Stop at the door and look around as if you forgot something.','go, outside, open']])}
<p>After the moment, if the student didn't use the device, model what they could have said: "More. You wanted more."</p>
<div class="tip"><b>This week:</b> build one temptation into one routine a day. After two weeks, look back. Which setups got the most communication?</div>""")

BEYOND = dict(icon='speech', kick='Classroom Strategy Card 3', title='Model more than requests',
 who='For ESN teachers and paraeducators',
 front="""<p>Requests are the easiest thing to model. They're concrete and the result is instant. But people mostly don't talk to get things. We comment, protest, ask, greet, joke and share.</p>
<p>If the device is only ever used for requests, students learn it's a requesting tool.</p>
<h2>Start with one</h2>
<p>If you've mostly modeled requests, add commenting this week and protesting next week. Keep modeling requests too. Just don't stop there.</p>
<p><b>Can't find a word?</b> Use the search button in the app, or ask your SLP. Core Word of the Week on the Rialto AAC website shows where words live.</p>
<p><b>The student ignores your model?</b> That's fine. A model doesn't need a response.</p>""",
 back=f"""{t(['Function','You say','Model','When'],[
 ['Commenting','"Wow, look at that!"','look, wow','Something surprising'],
 ['Protesting','"You don\'t want that."','no, stop','Clear refusal'],
 ['Greeting','"Good morning!"','hi','Arrivals'],
 ['Describing','"That\'s so loud."','loud, not like','Sensory moments'],
 ['Social','"Your turn!"','your turn','Games, sharing'],
 ['Questioning','"Where did it go?"','where, what','Something hidden'],
 ['Requesting','"More?"','more, want','Snack, play']])}
<div class="tip"><b>This week:</b> pick one function other than requesting and find one natural moment a day to model it.</div>""")

CORE = dict(icon='star', kick='Classroom Strategy Card 4', title='Core words',
 who='For ESN teachers and paraeducators',
 front="""<p>Core words are the small set we use constantly, in every setting. They do most of the work in everyday language, for every speaker at every age. Core isn't a starter kit students graduate from. Fluent adults use these words all day.</p>
<h2>Core and fringe together</h2>
<p>A student taught only "juice" can say one thing about one item. A student with <b>want</b>, <b>more</b>, <b>not</b> and <b>look</b> can ask for juice, refuse it, ask for more, protest when it's gone and comment when a friend has some.</p>
<p>Fringe words like names, foods and lesson vocabulary still matter from day one. Teachers, families and every team member add them for their own setting. Just never move a word the student already uses.</p>
<p><b>Finding words in Proloquo2Go.</b> Most core words are on Home or one tap away. Search shows the path. Tap Home whenever you're lost.</p>""",
 back=f"""{t(['Word','Spanish','Why it matters'],[
 ['more','más','Continue, compare, quantity'],
 ['want','quiero','Pairs with almost anything'],
 ['go','ir','Starting, leaving, transitions'],
 ['stop','para','Protest, control, safety'],
 ['help','ayuda','Getting support'],
 ['look','mira','Sharing attention'],
 ['like','me gusta','Opinions'],
 ['not','no','Refusing, disagreeing'],
 ['different','diferente','Comparing in every subject'],
 ['I','yo','Longer messages'],
 ['that','eso','Pointing without the noun'],
 ['done','terminé','Finishing, transitions']])}
<div class="tip"><b>This month:</b> pick three core words, stick them on the teacher iPad, and model each at least twice per activity.</div>""")

PAS = dict(icon='ear', kick='Classroom Strategy Card 5', title='Partner-assisted scanning',
 who='For students who can\'t point reliably yet',
 front=f"""<p>You show or say the choices one at a time, and the student signals when you reach the one they want. It works with a paper book, a board or the device.</p>
<p><b>Before you start,</b> find out the student's yes signal from the SLP or teacher: a look, a smile, a sound, a hand movement or a head turn.</p>
{t(['Step','What you do'],[
 ['<b>1. Group first</b>','"Do you want to talk about... people... places... feelings... something else?" Same order every time.'],
 ['<b>2. Then the word</b>','Inside the group, say or show each word the same way, pausing after each.'],
 ['<b>3. Wait</b>','Give time to signal. Some students need several seconds per choice.'],
 ['<b>4. Confirm</b>','"You picked tired. Tired." Then answer the message.'],
 ['<b>5. Model it too</b>','Scan your own messages: "I\'m going to say... feelings... happy."']])}""",
 back=f"""{t(['Do','Avoid'],[
 ['Keep the order and wording the same every time','Changing the order, which turns it into a guessing game'],
 ['Include "something else" and "that\'s not it"','Offering only the choices you expect'],
 ['Give real topics, not just snacks','Guessing before the student is done'],
 ['Talk to the student directly','Talking about the student as if they can\'t follow']])}
<p>Partner-assisted scanning is a full way to talk, not a step before "real" AAC. Some students use it for years, and that's fine.</p>
<div class="tip"><b>This week:</b> scan once a day during a routine the student enjoys, and model one message of your own the same way.</div>
<p style="font-size:8pt">Practice it first with the Partner-Assisted Scanning tool on the Rialto AAC website.</p>""")

LIT = dict(icon='book', kick='Classroom Strategy Card 6', title='Literacy every day',
 who='For ESN teachers and paraeducators',
 front="""<p>Every student can learn about letters, words and books. No skill has to come first. Students who use AAC become readers and writers when they get daily reading and writing instruction, the same as their classmates.</p>
<h2>Read together every day</h2>
<p>Pick books the student enjoys. Read aloud and model one or two core words on each page: "Look! The dog is big." Pause so the student can comment. There's no need to quiz.</p>
<h2>Write every day</h2>
<p>Give the student a way to write: the device keyboard, an alphabet board, letter tiles or Write With Me on the Rialto AAC website. Scribbles and random letters are writing. Respond the way you'd respond to a young child's first marks.</p>
<h2>Letters in real moments</h2>
<p>"More starts with m. M, m, more."</p>""",
 back=f"""{t(['Instead of','Try'],[
 ['Waiting until the student "knows letters"','Reading and writing with the student now'],
 ['Asking the student to point to the right picture','Talking about the story and leaving room for the student to comment'],
 ['Only matching or tracing','Writing for real reasons: a note to a friend, a list, a label']])}
<p>Every mark counts as writing. A student who types "ggggk" is exploring the keyboard the way a toddler explores a crayon. Say what you see: "You wrote a lot of g's!"</p>
<div class="tip"><b>This week:</b> read one book a day with the student and model at least one core word per page. Try one short writing time where any marks count.</div>""")

# ---------------- Classroom iPad ----------------
IPAD = dict(icon='phone', kick='Classroom iPad Card', title='For the substitute',
 who='Keep one with the iPads and one in the sub folder',
 front=f"""<div class="fill"><span>Teacher and room</span><i></i><span>Site SLP and how to reach</span><i></i><span>Student iPads are kept</span><i></i><span>Paper core board and go-bag board</span><i></i></div>
<p>These iPads run Proloquo2Go. For some students, the iPad is their voice. When a student taps a picture, it says the word. <b>Treat what it says exactly as if the student said it out loud.</b></p>
{t(['Please do','Please don\'t'],[
 ['Keep the iPads out and in reach all day, including lunch and recess.','Put them away, lock them up or turn them off.'],
 ['Answer every message, the way you\'d answer speech.','Make a student earn it, or say "not right now."'],
 ['Touch a word on the teacher iPad while you say it, if you can.','Change settings, or move or delete words.'],
 ['Leave the teacher a note about anything that happened.','Move a student\'s hand to press a button.']])}
<p><b>Emergencies.</b> In a lockdown, mute the iPads and use the paper safety board from the go-bag. Take the board on fire drills.</p>""",
 back=f"""<h2>Quick fixes</h2>
{t(['Problem','Try this'],[
 ['Won\'t turn on','Charge it five minutes, then hold the top button. Still nothing? Hold top button and volume down for ten seconds. Give the student the paper board right away.'],
 ['App frozen','Swipe up to close the app and reopen it. Still frozen? Restart the iPad.'],
 ['No sound','Check the volume buttons and Silent mode. Check for Bluetooth speakers or headphones.'],
 ['Stuck on the wrong page','Tap Home in the app. If you see editing tools, tap Done.'],
 ['A word moved or disappeared','Don\'t try to fix it. Tell the teacher or SLP.'],
 ['Can\'t find a word','Use the app\'s search. Not there? Write it down for the teacher.'],
 ['Cracked or broken','Still safe? Keep using it and tell the teacher. Sharp glass? Switch to the paper board.']])}
<p>A student upset and can't find a word? Sit beside them, say "Let's look together," and wait. Never take the device away.</p>
<p style="font-size:8pt">More help: Device Quick Fixes on the Rialto AAC website, or the site SLP.</p>""")

# ---------------- SLPA ----------------
SLPA = dict(icon='clipboard', kick='SLPA Field Reference', title='Sharp again: the resets',
 who='For SLPAs, working under their supervising SLP',
 front=f"""{t(['What slips','Drifts into','The reset'],[
 ['<b>Modeling</b>','Quizzing: "what\'s this?"','Model to show, not to test'],
 ['<b>Wait time</b>','Filled in two or three seconds','Count a silent ten'],
 ['<b>Support</b>','Pointing to the button, "tell me"','Stop at modeling. Model again later'],
 ['<b>Language</b>','"Use your words" returns','Model, then pause'],
 ['<b>Fading</b>','Same model for weeks','Plan the fade with your SLP']])}
<p><b>The quiz is seductive.</b> A response after a model feels like progress, but it isn't spontaneous. If your session is all quizzing, your data measures your model, not the student's language.</p>
<div class="no"><b>The support ladder stops at modeling.</b> Fix the environment, pause, model. No pointing to the button, no "you can tell me," and no hand-over-hand. The motor memory that makes a device fast comes from the student's own movement.</div>""",
 back="""<h2>When the session falls apart</h2>
<p>Behavior is communication. <b>Stop talking</b>, three words or fewer. <b>Model, don't demand.</b> <b>Honor the message</b> every time, in any form. If the student says "break," the break happens. That's the session working.</p>
<p><b>The escape answer.</b> The student already escapes by screaming. Honoring the break request changes the route. Fade the duration later. Never fade the reliability.</p>
<h2>Data your SLP can use</h2>
<p>Independent and after-a-model are different columns. Mark it <b>M</b> when the student said it after you modeled it.</p>
<p><b>Flag up, with data:</b> exit criteria met, a goal that no longer fits, weeks of non-communicative use, a plan that isn't working.</p>
<div class="tip"><b>Your boundary.</b> You follow a behavior plan. You don't write or change it. You can add session words with your SLP's guidance, but never move a word the student already uses, and tell the team what you added.</div>""")

# ---------------- BSA ----------------
BSA = dict(icon='heart', kick='BSA Field Reference', title='Every behavior plan is a communication plan',
 who='For behavior support assistants',
 front=f"""{t(['Function','In words','Honoring it'],[
 ['<b>Attention</b>','talk to me, my turn','Respond fast, on their schedule at first'],
 ['<b>Escape</b>','too hard, break, not now','Grant it. Fade duration later, never reliability'],
 ['<b>Tangible</b>','I want that, more, mine','Honor it, or acknowledge and give a when'],
 ['<b>Sensory</b>','too loud, I need to move','Change the environment first']])}
<h2>The support ladder, and where it stops</h2>
<ol><li>Fix the environment. Device in reach, always.</li><li>Pause. Ten to fifteen seconds, expectant face.</li><li>Model it yourself. This is the top step.</li></ol>
<div class="no"><b>No hand-over-hand or physical prompting.</b> It makes the message ours, not theirs, and teaches a student that adults may move their body without consent.</div>""",
 back=f"""<h2>When words stop working</h2>
{t(['Phase','What works'],[
 ['Calm','Teaching. The only phase where new learning happens.'],
 ['Agitation','The student asks for an exit, a break or space.'],
 ['Acceleration','Cut to two or three symbols. Stop adding words.'],
 ['Peak','Safety and presence only. Don\'t prompt.'],
 ['Recovery','The student explains, without a spoken account.']])}
<p><b>In the moment:</b> stop talking, three words or fewer. Model, never demand. Honor the request every time while teaching.</p>
<p><b>On Proloquo2Go</b> (Intermediate Core 60), row 4 holds people, help, stop and go, one hit each. Feelings can't say stop, so go Home first.</p>
<div class="no"><b>The device stays in their hands.</b> If it's unsafe in the moment, move it out of range and bring the paper board forward. Never keep it away as a consequence.</div>""")

DECKS = {
 'Quick_Start_Cards': ('Quick Start Cards', [PARA, GENED]),
 'Classroom_Strategy_Cards': ('Classroom Strategy Cards', [WAIT, TEMPT, BEYOND, CORE, PAS, LIT]),
 'Classroom_iPad_Card': ('Classroom iPad Card', [IPAD]),
 'SLPA_Reference_Card': ('SLPA Field Reference Card', [SLPA]),
 'BSA_AAC_Reference_Card': ('BSA Field Reference Card', [BSA]),
}
