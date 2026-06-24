"""Phrase bank — templates for the Narrative Terrarium.

Organized by (action, tone) tuples. Variables:
  {i}      initiator short name
  {t}      target short name
  {i_his}  initiator possessive (his/her/their)
  {i_him}  initiator object (him/her/them)
  {i_He}   initiator capitalized (He/She/They)
  {t_his}  target possessive
  {t_him}  target object
  {f}      faction/house name
"""

BANK = {

    # === SPAR ===
    ('spar', 'bitter'): [
        'This was not training. {i} struck to hurt, and {t} knew it. The courtesies of the practice ring had been abandoned around the third bruise.',
        "Every block was a grudge. Every strike was a conversation {i} and {t} couldn't have with words.",
    ],
    ('spar', 'cold'): [
        '{i} did not speak. The blade said everything. {t} matched the silence with footwork — economical, practiced.',
        "{i}'s stance gave nothing away. {t} attacked first, and {i} let them — studying the pattern before dismantling it.",
        'The training yard was empty except for two people who trusted each other enough to fight without rules. {i} struck low. {t} blocked late. Neither acknowledged it.',
        "{i} moved like water finding cracks in stone. {t} held form, disciplined, waiting for the mistake that didn't come.",
    ],
    ('spar', 'cruel'): [
        "{i} smiled between strikes. Not encouragement. Acknowledgment that this was no longer practice and hadn't been for some time.",
        '{i} did not pull {i_his} blows. {t} would learn faster this way — or {t} would break. Either outcome was acceptable.',
    ],
    ('spar', 'formal'): [
        '{i} saluted. {t} returned it. The ceremony was correct, and then they tried to hurt each other in the prescribed manner.',
        'Protocol demanded certain forms. {i} and {t} observed all of them while ignoring the spirit entirely.',
    ],
    ('spar', 'sardonic'): [
        "{i} disarmed {t} cleanly. 'Again,' {i} said, in a tone that meant 'you'll get it eventually' and 'I noticed that opening' at the same time.",
        'The formal positions were correct. The violence behind them was anything but.',
    ],
    ('spar', 'tense'): [
        'The blades moved too fast for conversation. {i} pressed the advantage. {t} gave ground — calculated retreat, not defeat.',
        'The match had started as training. By the third exchange, both fighters had forgotten that.',
    ],
    ('spar', 'warm'): [
        "Steel rang off steel and {i} laughed — the rare kind, the unguarded kind. {t} grinned back. This was the most honest conversation they'd have all day.",
        '{i} extended a hand after the throw. {t} took it. The spar was over. The conversation it replaced would have been harder.',
        '{t} won the exchange. {i} said nothing, but the corner of {i_his} mouth twitched — approval, not defeat.',
    ],

    # === INSULT ===
    ('insult', 'bitter'): [
        "{i} said what everyone had been thinking. {t} didn't thank {i_him} for it. The damage was permanent.",
        'It came out wrong. Or it came out exactly right. With {i}, the difference was intentional.',
    ],
    ('insult', 'cold'): [
        "{i} delivered it like a weather report — factual, disinterested, devastating. {t} had two choices: react and confirm the wound, or pretend it hadn't landed.",
        '{i} did not raise {i_his} voice. The insult was quieter than the silence that followed it.',
        'The words were chosen the way a surgeon chooses an incision — precise, necessary, and deeply felt by the patient.',
    ],
    ('insult', 'cruel'): [
        '{i} chose the truth that would damage most. Not a lie — lies can be denied. {t} had no defense against accuracy.',
        '{i} found the old wound and pressed. Gently. There was no need for force when the damage had already been done.',
    ],
    ('insult', 'sardonic'): [
        "{i} smiled while saying it, which made the words land like a knife wrapped in silk. {t} recognized the technique. That didn't make it hurt less.",
        '"I don\'t mean to offend." {i} meant to offend. {t} understood this perfectly.',
        'The compliment was almost perfect. The insult hidden inside it was the point.',
    ],
    ('insult', 'tense'): [
        '{i} said it quietly. {t} heard it loudly. The space between them changed shape.',
        "The words came out faster than intended. That didn't make them less accurate. {t} absorbed them in silence.",
        'It landed and neither of them moved. The insult had changed something in the room and both of them were waiting to find out what.',
    ],
    ('insult', 'paranoid'): [
        '{i} watched for the reaction. {t} gave nothing, which was itself a kind of answer.',
        'The insult was a probe dressed as a slight. {i} was testing whether {t} would flinch.',
    ],

    # === COMPLIMENT ===
    ('compliment', 'cold'): [
        '{i} praised {t} the way one might praise a well-made tool. Accurate. Appreciative. Utterly devoid of warmth.',
        "Acknowledgment, not affection. {i} gave {t} credit for competence. The bar was set at 'functional' and {t} had cleared it.",
    ],
    ('compliment', 'measured'): [
        '{i} chose the words carefully — not to soften the compliment but to ensure it meant exactly what {i} intended. Nothing more.',
        'The acknowledgment was precise. {i} did not overpay. Accurate praise, correctly weighted, delivered without theatre.',
        '{i} had noticed. That was not nothing. In {f}, attentiveness was its own form of respect, and {i} offered it in full measure.',
    ],
    ('compliment', 'paranoid'): [
        "{i} gave the compliment and watched {t}'s face for the telltale flicker — the faint confusion of someone who hadn't expected it. {t} passed.",
        'The praise was genuine and also diagnostic. If {t} believed it too easily, that would mean something. {t} received it with appropriate caution. Good.',
        '{i} complimented {t} carefully, as one handles something that might be a gift or might be bait.',
    ],
    ('compliment', 'sardonic'): [
        '{i} delivered the compliment with the expression of someone paying a tax they resented. It was genuine. The delivery was theater.',
        '"Don\'t let it go to your head." The compliment preceded the warning, as if the two were naturally paired in {i}\'s mind.',
    ],
    ('compliment', 'warm'): [
        "{i} said it simply, which made it land harder. No flattery, no agenda. Just a truth that {t} hadn't expected to hear today.",
        'The praise was genuine. {t} could tell because {i} almost never offered it. Rarity gave it weight.',
        '{i} noticed. That was the thing — {i} noticed what {t} had done, and said so, and that small recognition was worth more than any ceremony.',
    ],

    # === CONFIDE ===
    ('confide', 'cold'): [
        '{i} shared the information like a transaction. The vulnerability was tactical. {t} recognized this and valued it anyway.',
        'The confidence was strategic. {i} had decided {t} needed to know. The decision had been made without sentiment and delivered the same way.',
        "{i} stated the fact, set it down between them, and waited. This was trust, of a kind — the kind that doesn't require warmth to be real.",
    ],
    ('confide', 'cruel'): [
        '{i} shared the information the way you hand someone a live coal — watching to see how long they hold it before they have to drop it.',
        "The secret was a weapon. {i} gave it to {t} knowing full well they couldn't use it without burning themselves. That was the gift.",
    ],
    ('confide', 'formal'): [
        '{i} selected the words with the care of someone filing a report — accurate, complete, stripped of anything that could be misread. {t} received the information in the same spirit.',
        'The disclosure was professional. {i} had decided {t} needed to know. The decision was made; the sharing was procedure.',
    ],
    ('confide', 'paranoid'): [
        '{i} glanced at the door before speaking. The walls in this place had better hearing than most courtiers. {t} leaned closer.',
        '"Not here." {i} moved them somewhere quieter. The secret was a living thing — it required careful handling.',
    ],
    ('confide', 'tense'): [
        "{i} said it plainly. No preamble, no softening. {t}'s expression didn't change, but something behind it shifted — the particular stillness of a person recalculating everything.",
        "The disclosure came out in one sentence. {i} had been carrying it for longer than that. {t} didn't speak immediately. That was the right response.",
        "{i} picked this moment because it couldn't wait for a better one. {t} understood this and listened accordingly.",
    ],
    ('confide', 'warm'): [
        '{i} spoke quietly, the way people do when the words matter more than being heard. {t} listened without interrupting.',
        '"I haven\'t told anyone this." {i}\'s voice dropped, not from shame but from the weight of choosing {t} as the one who deserved to know.',
        "{i} and {t} sat in the kind of silence that only exists between people who've stopped performing for each other.",
    ],

    # === GOSSIP ===
    ('gossip', 'cold'): [
        '{i} shared the information precisely. Not gossip — intelligence. The distinction was that {i} intended to benefit from sharing it.',
        'The exchange was efficient. {i} gave {t} what {t} needed. {t} would return the favor in kind. Neither of them called it friendship.',
    ],
    ('gossip', 'measured'): [
        '{i} mentioned it in passing — carefully placed, deniable. A thread for {t} to pull if {t} chose.',
        '"I probably shouldn\'t say this." {i} said it anyway. The qualification was theatrical; the information was not.',
        '{i} framed it as concern. It was not concern. But the information was accurate, which made the framing irrelevant.',
    ],
    ('gossip', 'sardonic'): [
        '{i} delivered it as comedy. {t} laughed, which meant {t} accepted the terms of the transaction.',
        'The story was devastating and hilarious. {i} told it well. {t} would repeat it, which was the point.',
    ],
    ('gossip', 'tense'): [
        '{i} spoke low. The information was dangerous — to {t}, not to {i}. {t} received it with the appropriate alarm.',
        '{i} shared it quickly, as if the words might expire. {t} understood the urgency.',
    ],

    # === SCHEME ===
    ('scheme', 'cold'): [
        '{i} outlined the arrangement without emotion. {t} listened and calculated. The proposal was sound. That made it worse.',
        '{i} made the offer in the language of mutual benefit. {t} heard the subtext: this was a transaction with one winner.',
        'The plan was elegant. {i} presented it like a proof — each step logical, each conclusion inevitable. {t} found {t_his} own role in it already assigned.',
    ],
    ('scheme', 'measured'): [
        '{i} proposed nothing directly. Instead, {i} described a situation — hypothetically — in which certain actions might lead to certain outcomes. {t} understood.',
        '"Think about it." {i} said nothing else. {t} would think about it. The seed was planted.',
        '{i} laid out the pieces and let {t} assemble the picture. This was not accident — {i} knew exactly which pieces to show.',
    ],
    ('scheme', 'sardonic'): [
        '"Purely hypothetical," {i} said, and smiled. The hypothesis had a body count.',
        '{i} described the scheme as if it were someone else\'s idea — someone less clever, less cautious, less present. {t} did not believe a word of it.',
    ],
    ('scheme', 'tense'): [
        '{i} spoke fast and low. The plan required speed. {t} nodded along, committing before fully understanding. That was intentional.',
        'The scheme was desperate. {i} knew it. {t} knew it. They discussed it anyway because the alternatives were worse.',
    ],

    # === COMMAND ===
    ('command', 'cold'): [
        '{i} gave the order without looking up. {t} received it without acknowledgment. In {f}, obedience was the default language.',
        'The instruction was clear, complete, and allowed no interpretation. {i} did not ask. {t} did not offer.',
    ],
    ('command', 'measured'): [
        '{i} phrased it as a request. The formality was correct. Neither of them mistook it for one.',
        '"See to it." Three words. {i} used them like a door closing. {t} heard the lock turn.',
        '{i} outlined the expectation with the precision of someone who had considered every alternative and dismissed them all. {t} was not being asked for input.',
    ],
    ('command', 'paranoid'): [
        '{i} gave the order twice. The second time was not for clarity — it was to watch {t}\'s face for hesitation. There was none. {i} noted this.',
        'The command was unusual. {t} followed it without question, which was correct. Asking would have been a mistake.',
    ],
    ('command', 'tense'): [
        '{i} did not raise {i_his} voice. The order landed harder for its quietness. {t} moved to obey before the echo faded.',
        'The instruction was a test disguised as an order. {t} would discover which kind after completing it.',
    ],

    # === THREATEN ===
    ('threaten', 'cold'): [
        '{i} described the consequences the way one might describe weather — predictable, inevitable, not personal.',
        'The threat was not raised. It was stated. {i} delivered it sitting down. {t} received it standing up, which was appropriate.',
        '{i} did not threaten. {i} explained what would happen. The distinction was {i_his} to make and {t}\'s to accept.',
    ],
    ('threaten', 'cruel'): [
        '{i} was specific. The details were intimate. {t} went still in the way that a person does when they realize the danger is real.',
        'The threat touched family. {i} mentioned names. {t} did not speak for a long time after.',
    ],
    ('threaten', 'sardonic'): [
        "\"I'd hate for anything to happen.\" {i} said it lightly, which made it heavier. {t} did not laugh.",
        '{i} described what might go wrong with the cheerful tone of someone describing improvements. {t} found no humor in it.',
    ],
    ('threaten', 'paranoid'): [
        '{i} made the threat and then spent the next hour wondering if it had been a mistake. It hadn\'t. That didn\'t stop the wondering.',
        'The warning came out of a silence that had been building for some time. {t} received it the way one receives something that has been in the air for a while.',
    ],

    # === BEFRIEND ===
    ('befriend', 'warm'): [
        '{i} brought wine. Not the ceremonial kind — the kind you drink when you want to talk honestly. {t} poured. They talked.',
        'The gesture was small — a seat offered, a meal shared. In {f}, small gestures carried weight. {t} received this one accordingly.',
        '{i} found {t} in the garden. They stood together without speaking for a while. The silence was comfortable, which surprised both of them.',
    ],
    ('befriend', 'measured'): [
        '{i} offered nothing dramatic — just consistency. Presence. {t} recognized the strategy and valued it anyway.',
        'The approach was careful. {i} did not push. {t} let themself be approached, which was itself a decision.',
    ],
    ('befriend', 'sardonic'): [
        '{i} offered friendship the way one offers a seat at a card game — knowing the hand, knowing the stakes, smiling anyway.',
        '"We should talk more." {i} meant it. The sardonic delivery was habit, not insincerity. {t} could tell the difference.',
    ],

    # === ADVISE ===
    ('advise', 'cold'): [
        '{i} gave the assessment without softening. {t} needed information, not comfort. {i} provided the former and withheld the latter.',
        'The counsel was precise. {i} outlined the situation, the options, and the likely outcomes. {t} noticed which option {i} spent the most words on.',
    ],
    ('advise', 'measured'): [
        '{i} offered the advice obliquely — a historical precedent, a parallel from another court. {t} was expected to draw conclusions.',
        '"Consider the alternatives." {i} laid them out. One was clearly better than the others. {i} had designed it that way.',
    ],
    ('advise', 'paranoid'): [
        '{i} delivered the counsel privately. The walls listened. The advice was worth hearing and dangerous to repeat.',
        'The recommendation came with caveats. {i} trusted {t} with the information. {i} did not trust the air between them.',
    ],
    ('advise', 'tense'): [
        '{i} spoke quickly. The window for the advice was closing. {t} listened with the focus of someone who knows the cost of not listening.',
        'The counsel was unwelcome. {i} gave it anyway. {t} would thank {i_him} later or not at all.',
    ],

    # === PROVOKE ===
    ('provoke', 'sardonic'): [
        '{i} poked. Not hard — just enough. {t} reacted exactly as predicted. The satisfaction {i} felt was not kind.',
        '"Is that the best you can do?" {i} knew it wasn\'t. {t} knew {i} knew. The provocation was about the audience, not the combatants.',
    ],
    ('provoke', 'cold'): [
        '{i} applied pressure in exactly the right place. {t} felt it and understood what it meant. This was not an attack. It was a measurement.',
        'The provocation was subtle — a pause held too long, a courtesy slightly incorrect. {t} noticed. That was the point.',
    ],
    ('provoke', 'cruel'): [
        '{i} found the insecurity and leaned on it. {t}\'s composure cracked, just barely. That was enough.',
        'The words were designed to wound. {i} had been saving them. The opportunity had finally arrived.',
    ],
    ('provoke', 'tense'): [
        '{i} pushed. {t} pushed back. Neither of them blinked. Something in the room recognized that this was the beginning of something, not the end.',
        'The provocation landed and {t} went quiet — the dangerous kind of quiet. {i} noticed and did not retreat.',
    ],

    # === REPORT ===
    ('report', 'cold'): [
        '{i} delivered the briefing standing. The facts were precise. The implications were left for {t} to draw.',
        'The report was complete and devoid of opinion. {i} had learned that {t} preferred information without framing. {i} provided exactly that.',
    ],
    ('report', 'measured'): [
        '{i} presented the findings and paused. The pause was intentional — it gave {t} space to reach conclusions and feel ownership of them.',
        'The briefing was thorough. {i} answered questions without adding speculation. When pressed, {i} offered exactly one interpretation, then withdrew.',
    ],
    ('report', 'tense'): [
        '{i} delivered the report and waited for the response. The response was slower in coming than it should have been. {t} was thinking.',
        'The news was not good. {i} delivered it without flinching. {t} received it without expression. The room temperature dropped.',
    ],

    # === BESTOW ===
    ('bestow', 'formal'): [
        '{i} presented the gift with full ceremony. The gesture was correct in every particular. {t} accepted with matching formality. Neither of them mistook the ritual for sincerity.',
        'The bestowal was public. That was the point. {i} gave {t} something visible — a title, a token, a seat at the table — and the court adjusted its calculations.',
    ],
    ('bestow', 'warm'): [
        '{i} gave it without ceremony. The informality was the gift — not the object itself, but the refusal to make it formal. {t} understood.',
        'The gesture was private and therefore meaningful. {i} did not want witnesses. {t} did not need them.',
    ],
    ('bestow', 'measured'): [
        '{i} offered the gift as if it were payment — not for past service, but for future consideration. {t} accepted it as such.',
        'The bestowal was deliberate. {i} had chosen the object, the timing, and the setting. Each element carried meaning. {t} read them all.',
    ],
}

# === RESONANCE CLOSERS ===
# Appended to the end of a passage to indicate what lingers
RESONANCE = {
    'grudging_respect': [
        'It was not admiration. It was the acknowledgment that the other person existed and could not be dismissed.',
        'Something shifted — not trust, not yet, but the space where trust might eventually live.',
    ],
    'deepened_bond': [
        'Whatever had been between them before, it had grown roots now. Neither of them acknowledged this. Neither of them needed to.',
        'The distance between them had shortened by a fraction. Imperceptible to others. Clear to them.',
    ],
    'new_rivalry': [
        'It was not a declaration of war. It was the understanding that war had become possible.',
        'A line had been crossed. Neither of them drew another. They both knew where it was.',
    ],
    'revealed_weakness': [
        'The vulnerability had been shown. It could not be unshown. Both of them would remember this.',
        'Something had been exposed. The air between them carried the knowledge of it.',
    ],
    'hidden_agenda': [
        'What {i} wanted was not what {i} had asked for. {t} would figure this out later, or not at all.',
        'The surface of the exchange was calm. Beneath it, something had been set in motion.',
    ],
    'unsettled_debt': [
        'The transaction was complete. The obligation was not. {t} would pay, or {i} would collect. The terms were unspoken.',
        'Something was owed. The amount and the currency were unclear. The fact of the debt was not.',
    ],
    'shifted_loyalty': [
        'The alignment had changed. Not dramatically — a degree, maybe two. Enough to matter over time.',
        '{t} would remember this moment when the time came to choose. {i} was counting on it.',
    ],
    'quiet_dominance': [
        'The hierarchy had been stated. Not with force — with precision. {t} accepted it without protest.',
        'It was not a contest. {i} had made that clear. Contests imply the possibility of a different outcome.',
    ],
    'wounded_pride': [
        '{t} said nothing. The silence was not acceptance — it was the sound of someone deciding how to respond.',
        'The wound was specific. {t} would tend to it privately, in the manner of people who have learned to bleed without witnesses.',
    ],
    'shared_secret': [
        'What had been said here would stay here. That was the understanding. That was always the understanding.',
        'The knowledge now lived between them — a third presence in the room, invisible and permanent.',
    ],
}

# === DYNAMIC MODIFIERS ===
# Sentences that describe the power/relationship result
DYNAMIC_MODIFIERS = {
    'dominant': [
        'The hierarchy had spoken.',
        '{i} held the position. {t} yielded it.',
        'There was no contest. {i} did not allow one.',
    ],
    'submissive': [
        '{t} did not argue. The cost of argument had been calculated and found too high.',
        '{i} conceded the point. Strategy, not defeat. Or strategy and defeat. The distinction was academic.',
    ],
    'equal': [
        'Neither of them won. Neither of them tried to.',
        'The exchange was balanced — careful, reciprocal, exactly weighted.',
    ],
    'escalating': [
        'This was getting worse.',
        'The temperature had risen. Neither of them lowered it.',
        'Something was building. Both of them could feel it.',
    ],
    'retreating': [
        '{t} gave ground. Not physically — in the way that mattered more.',
        '{i} pulled back. The retreat was tactical, which meant it was temporary.',
    ],
    'testing': [
        '{i} was probing. {t} knew it. The test was whether {t} would let {i_him} know they knew.',
        'It was an experiment. {i} was measuring something. {t} was the instrument.',
    ],
    'bonding': [
        'Something had clicked into place. The sound was almost audible.',
        'They were closer than they had been an hour ago. Neither of them had planned it.',
    ],
    'masking': [
        '{i} showed nothing. This was itself a performance.',
        'The expression did not change. The meaning beneath it did.',
    ],
    'performing': [
        'It was theater. Competent theater. {t} applauded silently by playing along.',
        'The form was correct. The content was somewhere else entirely.',
    ],
    'cornered': [
        '{t} was running out of options. {i} could see this. {i} did not look away.',
        'The trap closed gently. {t} felt it and understood that struggling would only make it tighter.',
    ],
}

# === CONTEXT-AWARE CONTINUATIONS ===
# When a character repeats an action toward the same target
COUNT_TIERS = {
    1: {  # First time
        'emerging': None,
    },
    3: {  # 2-3 repeats
        'emerging': [
            "This was becoming a pattern.",
            "The repetition was not lost on either of them.",
            "Again. The familiarity was settling in.",
        ],
    },
    6: {  # 4-6 repeats
        'habit': [
            "This had become routine. Routine, in {f}, was its own form of devotion.",
            "The pattern was established now. Neither of them questioned it.",
            "It was habit. The kind that shapes a person without their noticing.",
        ],
    },
    99: {  # 7+ repeats
        'defining': [
            "This was who they were now. The pattern had stopped being a choice.",
            "Long past routine. It was character, written in repetition.",
            "The rhythm of it had become the architecture of their relationship.",
        ],
    },
}

# Prior event references
PRIOR_REFERENCES = {
    ('insult', 'after_compliment'): "{i}'s compliment from earlier had been a setup. The insult was the payoff.",
    ('confide', 'after_insult'): "Strange — hours after the insult, {i} was sharing something private. The contradiction was deliberate.",
    ('compliment', 'after_spar'): "Swords first, then words. {i} understood the correct order of things.",
    ('scheme', 'after_confide'): "The confidence from earlier had been reconnaissance. The scheme was the action.",
    ('spar', 'after_insult'): "The insult had been verbal. {i} preferred the physical kind.",
}
