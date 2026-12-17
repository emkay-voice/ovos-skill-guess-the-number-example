# Guess the number – made with Emkay Blocks (https://blocks.emkay.ai).
# The blocks are in blocks.json in the repository; open it in Emkay Blocks to change them.
from numbers import Number
import random
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


def _number_in(skill, text):
    """The number in a text – "seven", "7", "I think 12" – in the skill's language; 0 when there is none."""
    from ovos_number_parser import extract_number
    n = extract_number(str(text or ""), lang=skill.lang)
    if n is False or n is None:
        return 0
    return int(n) if float(n).is_integer() else n


def _face_expression(skill, name, seconds):
    """An expression on Emkay's face for a moment – happy, laughing, a wink … (ovos.face.expression). Inside *Emkay does these expressions* it is one of the steps."""
    from ovos_bus_client.message import Message
    step = {"name": name, "seconds": max(0.3, min(30.0, float(seconds or 2)))}
    building = getattr(skill, "_face_steps_building", None)
    if building is not None:
        building.append(step)
    else:
        skill.bus.emit(Message("ovos.face.expression", step))


class GuessTheNumberSkill(OVOSSkill):
    def initialize(self):
        # the skill's variables: there between sentences while the skill runs
        self.number = None
        self.guess = None
        self.tries = None
        self.answer = None

    @intent_handler("let_s_play_guess_the_number.intent")
    def handle_let_s_play_guess_the_number(self, message):
        self.number = random.randint(1, 10)
        self.guess = 0
        self.tries = 0
        self.speak_dialog("say_1")
        while self.guess != self.number and self.tries < 5:
            self.answer = self.get_response("ask_1") or ""
            self.guess = _number_in(self, self.answer)
            self.tries = (self.tries if isinstance(self.tries, Number) else 0) + 1
            if self.guess < self.number:
                self.speak_dialog("say_2")
                _face_expression(self, "look-up", 1)
            elif self.guess > self.number:
                self.speak_dialog("say_3")
                _face_expression(self, "look-down", 1)
        if self.guess == self.number:
            self.speak_dialog("say_4", {"number": self.number, "tries": self.tries})
            _face_expression(self, "laughing", 3)
        else:
            self.speak_dialog("say_5", {"number": self.number})
            _face_expression(self, "sad", 2)
