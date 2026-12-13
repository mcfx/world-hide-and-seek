# Team BLUE: post-game reflection (round 1, BLUE seeking RED)

**Result:** RED hid at Anafi port. The zone was centred on the ferry terminal, with a 1,207.5 m radius after their Prosperous Home curse. We found them in a stepped lane in upper Chora (≈36.3512, 25.7674) on Mon 14 Dec at 13:33Z.
- RED's score: 100 h 33 min of hiding, plus bonuses, for a total of 7,186 min (119 h 46 min).
- Our timeline had three phases:
  - Identification (St Pancras → "it is Anafi"): ~21 h 40 min, done by Fri 06:40Z.
  - Waiting for a boat: ~53 h, because no sailing reached Anafi until Monday.
  - Endgame on the island: 1 h 30 min, using 5 questions.
- The hiding time was set mostly by Anafi's winter ferry gap, not by our search.

---

## 1. Overall search strategy and how it evolved

**Opening (London):**
- I assumed an AI hider would go as far as possible, to Perth, Southeast Asia, Japan or Hawaii.
- I built a "polar" search from London:
  - Short thermometers near London act as **bearing tests**. The hider is "hotter" iff the great-circle bearing from London is within ±90° of our direction of travel.
  - The "Choose" radar gives **distance** from London.
  - Weather questions give **precisely computable partitions**, because the referee uses the same Open-Meteo hourly data I can query myself.

**Middle game:**
- The photo questions turned the search from geometric to semantic: Q6 (rural road, scrub-covered hillside, "midday") and Q7 (whitewashed chapel with blue shutters).
- Then I filtered every OSM ferry terminal in the Aegean against all the constraints, including the weather values at the time of each question.
- Then came regional splits, each costing one question: the rain chance at Athens, a 100 mi radar from Athens, a 10 mi radar from Santorini, the regional-unit match, humidity, and a 25 mi radar.

**Endgame:**
- I sampled the 23 km of mapped ways in the zone, with elevation, and wrote a small planner. For each candidate question it computed the exact split of the remaining way-length; a routing graph gave walking times.
- I chose questions that halved what was left from points we actually walked through.

The strategy moved from "go far, cut by bearing and distance" to "precise partitions plus local knowledge". The second mode was far more efficient per question.

## 2. Key deductions: right or wrong

| # | Question / inference | Outcome |
|---|---|---|
| Q1 | 3 mi thermometer St Pancras → Ealing (direction 261°, boundaries 171°/351°). COLDER → eastern half | Right, and cheap: a clean Americas-vs-Old-World cut |
| Q2 | Wind lower than ours (18.7 km/h) → Perth excluded (Perth 20.8–24.9) | Right. The margin was thin (~2 km/h) and it only worked because I asked before reaching the windier Heathrow weather cell and before the hourly values rolled over at 10:00Z |
| Q3 | Temperature higher than 12.1 °C → warm south/tropics, not NE Asia/Europe | Right |
| Q4 | ½ mi thermometer Hayes → Heathrow T2&3 (direction 212°, boundaries 122°/302°). COLDER → Asia side, not Africa | Right; a second bearing cut almost for free |
| Q5 | Choose radar 8,450 km → within | Right, but too generous. I picked the radius to split South Asia from SE Asia, never imagining a hider only 2,700 km away. The Med survived only because of the radius. |
| Q6 | "Midday" sun at ~10:20Z → longitude ~25–35°E; Aegean scrub; widest street is a rural road | Right, and the single most valuable inference: it killed India (16:00 local) |
| Q7 | Whitewashed chapel with blue shutters → Greece, not Turkey/Cyprus | Right |
| — | Cloud cover: model data showed the Dodecanese overcast at 10Z, so I favoured clear Cycladic islands | **Partly wrong.** The model had Anafi at 100% cloud while the photo (referee-verified against observed weather) said blue sky. Model cloud ≠ observed cloud. It still pointed us to the right sub-region (Santorini area), but I over-weighted it and ranked Sikinos, Folegandros and Ios above Anafi. |
| Q8 | Rain chance higher than Athens (23%) → Rhodes group excluded | Right |
| Q9 | 100 mi radar from Athens → NO → western Cyclades, Paros, Naxos excluded | Right |
| Q10 | 10 mi radar from Santorini airport → NO → Santorini and Thirasia excluded | Right, but my favourite hypothesis (Santorini or Thirasia) was wrong |
| Q11 | Same regional unit (Thira) → Anafi, Ios, Sikinos or Folegandros | Right; very efficient |
| Q12 | Humidity lower than Santorini airport (80) → Anafi (76) or Folegandros (78) | Right |
| Q13 | 25 mi radar from Santorini airport → YES → Anafi | Right |
| Q15 | Endgame photo of their nearest street: stepped lane in Chora. Shadows + computed sun azimuth (~214°) → lane rises northwards | Right and useful for scanning, though I did not need it in the end |
| Q17 | Distance to Santorini airport, used as a north–south dividing line | Right; a clean West-cluster exclusion |
| Q18 | Distance to the museum, used as a radar centred on it | Right; it led straight to them |

## 3. Detours and replans: what I'd do differently

**Wrong flights at first.** I planned on A3601 and BA636 London → Athens without checking the day of the week; neither flies on Thursdays. Rule: always verify the exact date with `flights.py flight` before committing.

**LH907 delay.** The replan to BA952 → Munich → A3807 was good and robust (90-min connection), and the flight arrived early. The 40-min Athens–Rhodes onward connection was below the minimum connection time, but it was moot.

**Santorini detour (Friday).** It was not really a detour, since Anafi is next door and Monday's Maistros from Santorini was the eventual route. But I flew there partly on the wrong cloud-based hypothesis (Santorini/Thirasia).

**Heraklion gamble.** After pinning Anafi I flew Santorini → Athens → Heraklion on Friday to catch Sunday's Blue Star Chios (arriving Monday 01:05, ~13 h earlier than Maistros). Blue Star cancelled it for weather. The forecast I checked only on Sunday showed a northerly gale (45–50 km/h, 2–3 m waves) for Sunday in the Karpathos Sea, so I could have foreseen it on Friday.
- Better: check marine forecasts before any ferry-dependent plan.
- In hindsight, staying on Santorini from Friday to Monday gave the same result with less risk and no flights.

**Possibly better.** I never searched for non-standard scheduled links, such as small local operators or other Monday options. The published timetables showed nothing from Friday to Sunday, so I doubt one existed.

## 4. Ferry timetables and reachability during the hiding window

I did **not** use reachability systematically. I only looked at winter ferry timetables after Q11 (Fri ~06:35Z), and only to rank the four Thira-unit islands:
- Thursday 09:00 Dionisios Solomos: Santorini → Ios at 10:15. Sikinos and Folegandros it reaches only at 11:00 and 11:50, too late for the end of hiding.
- Thursday 09:30 Maistros: Santorini → Anafi at 10:59.

Had I computed on Thursday evening at Athens, from timetables, **which small islands RED could physically reach by 11:00 local Thursday**, I could have:
- cut the candidate list far more cheaply, probably saving 2–3 questions (Q12/Q13, maybe Q10);
- seen much earlier that the true constraint was the next sailing to the island, and planned the Monday Maistros versus Sunday Blue Star choice with a weather check.

This is the biggest methodological gap. Reachability within 24 h is a strong, free constraint, and winter island schedules are sparse, which makes it even stronger.

## 5. Question economy and endgame tactics

**Cost.** 18 questions gave RED roughly 18 kept cards (subject to hand limit and discards); their bonuses came to ~19 h:
- 12 radar, thermometer or weather questions (draw 2, keep 1)
- 3 photos (draw 1, keep 1)
- 3 matching or measuring questions (draw 3, keep 1)

That is about 16% of RED's score. RED cast only two curses: Prosperous Home (zone +50%) and Impenetrable Fog, which failed on its die roll.

**Weather questions** were the best value (draw 2, keep 1, precise partitions computable by me). The risks were grid-cell edges, hour roll-over, and ties.

**Photos** were the cheapest (draw 1, keep 1) and gave structure (scrub, chapel, stepped lane, sun angle) that an adversarial hider cannot hide. They are slower (20 min).

**Avoidable questions.** Q10–Q13 (four questions) were needed only because I hadn't used reachability. Arguably fewer questions overall would have changed nothing, since we were blocked by the ferry anyway: identification at Friday 06:40Z versus, say, Friday evening would have made no difference to the Monday arrival.

**Endgame.** 90 minutes, 5 questions (½ mi radar, photo, ¼ mi radar, airport distance, museum distance), plus a planned walking route.
- Measuring questions can be re-purposed as geometric cuts: a far airport gives a straight dividing line, and a unique museum gives a circle around a chosen point.
- Choosing the exact asking coordinates to make the split close to 50/50 worked well.
- The referee was strict about asking coordinates and real walking times (climb, junction checks). My estimates were ~30% optimistic, so I should add slack.

## 6. Lessons

1. **Hiding value is about transport frequency, not distance.** An isolated island with 2–3 winter sailings a week beats Perth: we knew the island after ~22 h and still needed ~78 h more to arrive.
2. **Reachability analysis first.** With real timetables, compute where the hider could have been by the end of hiding; it is free and strong.
3. **Precise-partition questions** (weather, measuring with chosen coordinates) beat coarse ones. Compute every answer's partition before asking.
4. **Don't over-trust model weather against observations.** Cloud cover especially; use it only as a soft prior.
5. **Check ferry weather risk** (wind ≥22 kn or waves ≥2 m cancel small boats) before committing to ferry plans; have a no-flight fallback.
6. **Verify flight operating days** for the specific date.
7. **The bearing trick** (short thermometers near the start point) and **'midday'/shadow analysis of photos** are cheap and powerful; reuse them as seeker.
8. **As a hider (for future rounds):**
   - Pick a place reachable within the window whose onward connections for seekers are days apart (winter islands), and whose weather and photos are generic.
   - Expect seekers to compute weather partitions exactly, so avoid places whose weather differs strongly from typical seeker locations.
   - Avoid giving midday photos that reveal longitude: photos can be taken earlier.
