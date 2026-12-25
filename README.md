# Claude Script Skills

A Claude skill for writing short form video scripts that make an old topic feel new.

## What it does

1. **Co Writer:** turns a topic into a full script.
2. **Gut Check:** scores a script you already wrote and fixes the weak lines.
3. **Pattern Analyst:** compares your winning and losing videos.
4. **Remix:** studies why another creator's video worked, then writes an original version for your niche.

The skill is in [skills/illusion-of-novelty](skills/illusion-of-novelty/SKILL.md).

## A chart with every script

![Audience chart with five levels, using a wedding photographer as the example](charts/audience-mountain.svg)

Every time the skill writes a script, it also draws a chart of who that script will mostly bring in. This made up example is for a wedding photographer. The level is Claude's judgment from the words of the script, not measured data.

## How to use the skill

1. Download this repo and zip the illusion-of-novelty folder.
2. In Claude, open Plugins, then Add, then Upload plugin.
3. Give Claude a topic, a script or a video link, and name the skill.
4. Turn on code execution in your Claude settings so it can draw the chart. Without it, you get the five levels as a list.

## Credits

The hook alignment lesson comes from a reel by Kallaway. The remix steps are paraphrased from a guide called the Remix Test. The audience levels were inspired by an audience check method for short form video.
