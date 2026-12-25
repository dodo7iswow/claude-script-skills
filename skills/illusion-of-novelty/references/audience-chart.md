# The audience chart

Make one chart for every finished script. It shows who the script will really bring in, compared with who the creator wants.

## 1. Name the five groups
Write each one as a real person in the creator's niche, in under 80 characters.
* **5, Exact fit:** the person the creator wants, in the creator's own words.
* **4, Nearly there:** close, but missing one thing, such as budget or clients.
* **3, Getting going:** has taken a first real step.
* **2, Just curious:** interested, has done nothing yet.
* **1, Everyone:** needs nothing to be true.

If the creator has not said who they want, infer it from the script and say so in one line.

## 2. Pick one level
Ask: what must already be true in someone's life for this script to be useful to them, or to feel like it is about them? The more it takes, the higher the level. Look at the whole script, not only the hook. Always pick one whole number. Be honest: do not place a script high to please the creator.

## 3. Draw it
Save the input as JSON, then run the script from this skill's folder:

`python3 scripts/audience_chart.py input.json audience-chart.svg`

Use an output name ending in `.html` for a web page. The format of the JSON is at the top of the script. The verdict is one or two plain sentences: the level, who comes, and how far that is from the exact fit.

## 4. Deliver it
Show or send the chart together with the script. If code cannot run, write the five groups as a numbered list from 5 to 1 and mark the script's level. Never skip it silently.

The level is a judgment made from the words of the script. Never present it as measured data, and never add percentages.
