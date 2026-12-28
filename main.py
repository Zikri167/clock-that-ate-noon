import os

TEXT = """At The Clock That Ate Noon, a repair shop no wider than a doorway, nobody ran the poster agent; it woke when the streetlights clicked off and read the window by itself.

Inside the glass: three mantel clocks with their faces removed, a jar of balance wheels, tweezers and regulator pins on green baize, and one grandfather pendulum swinging a second behind its shadow.

Its first poster said: "YOUR CLOCK IS NOT DEAD. IT IS ONLY HOLDING ITS BREATH." The second said: "HAIRSPRINGS UNTANGLED. ESCAPEMENTS CLEANED. $18, TICKING IN SEVEN DAYS OR YOU PAY NOTHING."

Neither poster carried a name. The owner, who had sworn never to hire a machine, hired the maker of the second poster, the unsigned agent nobody ran, because it promised a date, not a miracle.

By Friday a woman brought a mainspring coiled like a sleeping snake, and the window filled with clocks all disagreeing by one minute.

214 clocks, 7 days, code NOON-214"""


def main():
    candidates = []
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    else:
        candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "output"))
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(TEXT)
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
