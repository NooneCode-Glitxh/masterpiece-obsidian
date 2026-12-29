---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/MolangReference/Examples/MolangConcepts/MathFunctions/math_die_roll.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Molang Documentation - minecraft:math_die_roll

Returns the sum of 'num' random numbers, each with a value from low to high. Note: the generated random numbers are not integers like normal dice. For that, use `math.die_roll_integer`.

> [!Note]
> The difference between `math.die_roll` and `math.die_roll_integer` is that the former uses floating point and can return non-integer numbers; the latter works only with integers. If you're really trying to simulate actual dice, use `math.die_roll_integer`.
