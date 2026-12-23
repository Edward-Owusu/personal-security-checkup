import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from streamlit.testing.v1 import AppTest
from checkup import AREAS, QUESTIONS, overall_score, action_plan, rating
best = {k: 0 for k in QUESTIONS}            # option 0 is always best practice
worst = {k: len(q.options)-1 for k, q in QUESTIONS.items()}
assert all(q.options[0].points == 3 for q in QUESTIONS.values())
assert overall_score(best) == 100 and action_plan(best) == []
assert overall_score(worst) == 0 and rating(0)[0] == "At risk"
print("questions", len(QUESTIONS), "worst plan items", len(action_plan(worst)), "top:", action_plan(worst)[0]["action"][:50])

at = AppTest.from_file(os.path.join(os.getcwd(), "app.py"), default_timeout=30).run()
assert not at.exception
at.button[0].click().run()                    # start
for i, area in enumerate(AREAS, 1):
    assert at.session_state.step == i
    nxt = [b for b in at.button if "→" in b.label][0]
    assert nxt.disabled, "Next should be disabled before answering"
    for r in at.radio:
        r.set_value(1 if len(r.options) > 2 else 0)
    at.run()
    [b for b in at.button if "→" in b.label][0].click().run()
    assert not at.exception, at.exception
assert at.session_state.step == len(AREAS) + 1
[b for b in at.button if "results" in b.label][0].click().run()
assert not at.exception
print("results score", overall_score(dict(at.session_state.answers)), "answers", len(at.session_state.answers))
# back to change answers keeps them
[b for b in at.button if "Change" in b.label][0].click().run()
assert [r.value for r in at.radio] == [1,1,1]
print("ALL TESTS PASSED")
