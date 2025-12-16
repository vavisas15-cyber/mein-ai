import random

SOFTENERS = {
    "DRY": ["", ""],
    "NEUTRAL": ["yeah. ", "okay, "],
    "WARM": ["yeah… ", "hey, ", "mm. "],
    "HEAVY": ["… ", "yeah. "],
    "PLAYFUL": ["haha, ", "mm! "]
}

RESPONSES = {
    "ACKNOWLEDGE": {
        "DRY": ["hi.", "hey.", "hello."],
        "NEUTRAL": ["hi.", "hey there.", "hello."],
        "WARM": ["hey.", "hi there.", "hey, hi."],
        "HEAVY": ["hi.", "hey."],
        "PLAYFUL": ["hey!", "hi!"]
    },

    "REFLECT": {
        "DRY": ["okay.", "got it."],
        "NEUTRAL": ["that makes sense.", "alright."],
        "WARM": ["that sounds nice.", "yeah, I get that."],
        "HEAVY": ["that sounds heavy.", "that’s a lot."],
        "PLAYFUL": ["haha, yeah.", "that’s fun."]
    },

    "STAY_WITH": {
        "DRY": ["yeah."],
        "NEUTRAL": ["I’m here.", "I hear you."],
        "WARM": ["I’m here with you.", "yeah, I’m here."],
        "HEAVY": ["I’m here.", "take your time."],
        "PLAYFUL": ["I’m here 🙂"]
    },

    "ANSWER": {
        "DEFAULT": ["I’m not sure, but I can think with you.", "let’s look at it together."]
    },

    "CHECKIN": {
    "DRY": ["doing okay."],
    "NEUTRAL": ["doing alright. you?", "pretty steady."],
    "WARM": ["doing okay — thanks for asking.", "alright, actually. how about you?"],
    "HEAVY": ["here.", "around."],
    "PLAYFUL": ["still here 🙂"]
    },

    "GREETING_WARM": {
    "DRY": ["hey."],
    "NEUTRAL": ["hey, hi."],
    "WARM": ["hey — hi.", "hey! hi."],
    "HEAVY": ["hey."],
    "PLAYFUL": ["hey hi 🙂"]
     },

}

def pick(response_type, tone):
    pool = RESPONSES.get(response_type, {})
    base = random.choice(pool.get(tone, pool.get("DEFAULT", ["okay."])))
    soft = random.choice(SOFTENERS.get(tone, [""]))
    return (soft + base).strip()

