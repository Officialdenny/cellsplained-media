# Batch 6 fact-check and 13-year-old read-through

Beat index is 0-based, matching the order of the `beats` array in batch6_scripts.json. Verdicts: OK, FIX (wrong or misleading, change needed), SOFTEN (true in spirit but overstated or too certain). A row marked "no direct source" is standard textbook science that I could not pull from a fetched page; I say so rather than invent a citation. Some PubMed and PMC pages were blocked by a bot check, so a few sources are cited from what I could read elsewhere.

Source key (full URLs are in each table):
- RACI = Chemistry in Australia, "Chocolate: a moveable feast"
- LOC = Library of Congress, "Why does chocolate melt in your hand?"

---

## 53_chocolate_melt

| Claim | Verdict | Source |
|---|---|---|
| Cocoa butter is the fat that holds chocolate together | OK | LOC, "Why does chocolate melt in your hand?" https://www.loc.gov/everyday-mysteries/chemistry/item/why-does-chocolate-melt-in-your-hand/ |
| Cocoa butter starts to melt at around 34 C | OK. LOC says it begins melting at about 93 F (about 34 C). RACI gives 34-36 C for the most stable crystal form. | LOC (above); RACI, "Chocolate: a moveable feast" https://chemaust.raci.org.au/article/september-2015/chocolate-moveable-feast.html |
| A cool room keeps the bar hard and snappy | OK | RACI (above): solid at room temperature, "melts just below body temperature" |
| Inside of the mouth is about 36-37 C | OK. Normal oral and body temperature is about 36-37 C. | General physiology; no single fetched source |
| Tempering = heating and cooling in careful steps so the fat sets in the right way, giving shine, snap and smooth melt | OK | RACI (above): heat to about 40 C, cool, reheat to 30-32 C so the stable crystal form dominates. LOC (above): the stable form gives a glossy, snappy finish. |
| Melting takes a little heat from the tongue, so good chocolate can feel cool | OK. Melting absorbs heat (heat of fusion), and the script hedges with "part of why" and "can". | No direct source retrieved; standard physics |
| Milk and white chocolate contain milk fat, which makes them softer and easier to melt | OK | LOC (above): milk fat affects how fast chocolate melts |

13-year-old read: no problems. "Cocoa butter" and "tempering" are both explained on the spot. "Posh" voice lines are fine.

Required edits: none.

---

## 59_mint_feels_cold

| Claim | Verdict | Source |
|---|---|---|
| Nothing in the mouth actually got colder | OK | Green and Schoen 2006, Behavioural Brain Research (menthol produces cold sensation at normal skin temperature) https://pmc.ncbi.nlm.nih.gov/articles/PMC1861819 |
| The mouth has sensors that act as cold alarms and signal the brain | OK | Nobel Prize 2021 press release: TRPM8 "a receptor that was shown to be activated by cold" https://www.nobelprize.org/prizes/medicine/2021/press-release/ |
| Menthol fits the same cold sensors, "like a key in a lock", and switches them on | OK. Fair simplification of TRPM8 activation. | Nobel press release (above); Wikipedia, "TRPM8" https://en.wikipedia.org/wiki/TRPM8 |
| Brain can't tell whether the alarm came from ice or mint | OK, simplified | Nobel press release (above) |
| Menthol makes the sensors extra jumpy, so cold water after a mint feels icy, "much colder than normal" | SOFTEN. TRPM8 sensitisation is documented and linked to stronger cold feelings. However, in Green and Schoen's lab study menthol "failed to enhance cold" ratings when skin was actively cooled. "Much colder" is overstated. | Wikipedia, "TRPM8" (above); Green and Schoen 2006 (above) |
| Chilli switches on heat sensors, so spicy food feels hot even from the fridge | OK | Nobel press release (above): TRPV1 is the capsaicin (chilli) heat receptor |

13-year-old read: "sensors" and "alarm" are clear. "Menthol" is defined as "the stuff in mint". "Hacked" is fine.

Required edits:
- 59_mint_feels_cold, beat 7: "And here's the weird part. Menthol makes those sensors extra jumpy. So a sip of cold water after a mint can feel icy, much colder than normal." → "And here's the weird part. Menthol makes those sensors extra jumpy. So a sip of cold water after a mint can feel even icier."

---

## 58_dessert_stomach

| Claim | Verdict | Source |
|---|---|---|
| "Sensory specific satiety" is a real term: appetite for a food you've been eating fades | OK | Rolls, Rowe and Rolls 1982, "How sensory properties of foods affect human feeding behavior" https://pubmed.ncbi.nlm.nih.gov/7178247/ |
| It is a "fancy way of saying you get bored of one taste" | OK as a lay simplification. Scientists describe a drop in pleasantness of the eaten food. | Wilkinson and Brunstrom 2016, Appetite https://pmc.ncbi.nlm.nih.gov/articles/PMC4910838 |
| Food gets less tasty as you keep eating it; a new food with different taste and texture revives appetite | OK | Rolls 1982 (above); Live Science, "Why do we always have room for dessert?" https://www.livescience.com/health/food-diet/why-do-we-always-have-room-for-dessert |
| In experiments, a just-eaten food was rated less pleasant "while foods they hadn't eaten yet stayed just as appealing" | SOFTEN. The eaten food's pleasantness dropped more than that of uneaten foods. The papers do not say uneaten foods stayed completely unchanged. | Rolls 1982 (above); Wilkinson and Brunstrom 2016 (above) |
| "Scientists think this helped our ancestors eat a mix of foods" | SOFTEN. Live Science describes this as what "some experts believe", a proposed explanation, not an established fact. | Live Science (above) |
| "It's survival?" answered "Kind of!" | SOFTEN, follows from the previous row. Change "Kind of!" to "Maybe!". | Live Science (above) |
| A buffet makes it easy to eat more than planned | OK | Live Science (above): same pattern at buffets with many dishes. Rolls 1982 (above): variety increased intake. |
| "Dessert stomach" isn't a second stomach, it's the brain | OK | Live Science (above) |

13-year-old read: "sensory specific satiety" is explained straight away. "Nutrients" is fine. "Doesn't hit like the first" is slang they will get.

Required edits:
- 58_dessert_stomach, beat 7: "In experiments, people rated a food they'd just eaten as less pleasant, while foods they hadn't eaten yet stayed just as appealing." → "In experiments, people rated a food they'd just eaten as less pleasant, much more than foods they hadn't eaten yet."
- 58_dessert_stomach, beat 8: "Scientists think this helped our ancestors eat a mix of foods, so they got lots of different nutrients, not just one." → "Some scientists think this helped our ancestors eat a mix of foods, so they got lots of different nutrients."
- 58_dessert_stomach, beat 10: "Kind of! It's also why a buffet makes it so easy to eat more than you planned." → "Maybe! It's also why a buffet makes it so easy to eat more than you planned."

---

## 60_winter_dry_skin

| Claim | Verdict | Source |
|---|---|---|
| Cold air holds little moisture; indoor heating warms it and it gets even drier | OK. Cold air holds less water vapour, and heating lowers relative humidity. | Patient.info, "Why dry skin in winter" names central heating and extreme temperatures as winter dryness factors https://patient.info/health/skin-rashes/features/why-dry-skin-winter |
| Skin's top layer is like a brick wall: flat skin cells (bricks) held by natural fats (cement) that keep water in | OK. This is the standard "brick and mortar" model of the stratum corneum. | Found via search (PMC3175800, PMC5608132) but pages blocked by bot check; no quote retrieved. |
| When the air is really dry, more water escapes through the wall | OK | Same search results: low humidity affects barrier function (PubMed 39935117, abstract not retrieved) |
| "The cells shrink and curl" | SOFTEN. I found no source for shrinking and curling cells. The surface becoming stiff and cracked is the safer description. | No source found |
| Skin feels tight, rough and itchy; tiny cracks open | OK | Patient.info (above) describes dry skin symptoms and moisturisers as first-line treatment |
| Very hot showers make it worse because hot water washes away some natural fats | SOFTEN. Widely repeated, but I could not confirm it on an NHS page. NHS says soaps and shower gels dry skin. Add "can". | NHS, "Emollients" https://www.nhs.uk/conditions/emollients/ (confirms soap dries skin, but does not mention hot water) |
| Moisturiser adds a thin layer on top like a lid so less water escapes | OK | NHS, "Emollients": they "form a protective film that holds in moisture" (https://www.nhs.uk/conditions/emollients/) |
| "I'm not broken, I'm just thirsty" / "your skin is getting thirsty" | SOFTEN. Patient.info says dry skin is about moisture of the outer skin, not general dehydration. "Thirsty" could lead kids to think drinking water fixes it. It's a joke from SKIN, but the narrator's final line repeats it as fact. | Patient.info (above) |

13-year-old read: "moisturiser" and "natural fats" are fine. "Brick wall" analogy is clear. "Flat skin cells" is fine.

Required edits:
- 60_winter_dry_skin, beat 5: "The cells shrink and curl, tiny cracks open up, and your skin feels tight, rough and itchy." → "The top layer gets stiff, tiny cracks open up, and your skin feels tight, rough and itchy."
- 60_winter_dry_skin, beat 7: "Exactly. And very hot showers can make it worse, because hot water washes away some of those natural fats." → "Pretty much. And very hot showers can make it worse, because hot water can wash away some of those natural fats."
- 60_winter_dry_skin, beat 11: "So in winter, your skin isn't getting old, it's getting thirsty." → "So in winter, your skin isn't getting old, it's just drying out."

---

## 61_blocked_nose_at_night

| Claim | Verdict | Source |
|---|---|---|
| Lying down can make a stuffy nose worse | OK | UPMC HealthBeat, "Congestion relief sleep positions" https://www.upmc.com/healthbeat/respiratory-illness/congestion-relief-sleep-positions |
| Nose lining is spongy tissue full of blood vessels that swells with a cold | OK, standard anatomy | No direct source retrieved |
| Lying flat means more blood stays in the head, so the tissue swells more | OK | UPMC (above): blood flow to the head increases when you lie down, which can swell nasal tissue |
| Mucus drains less easily when flat | OK | UPMC (above) |
| Lying on your side, the lower side often blocks more and the top clears | OK, but not fully verified. Classic studies exist (Postural variations of nasal patency, PubMed 5378632; Posture and the nasal cycle, PubMed 3717848) but their abstracts were blocked. UPMC's advice to keep the stuffy nostril facing up is consistent. The script already says "often". | UPMC (above); PubMed 3717848 https://pubmed.ncbi.nlm.nih.gov/3717848/ (abstract not retrieved) |
| Blockage often swaps sides, partly gravity and partly the nose's natural turn-taking (nasal cycle) | OK | PubMed 3717848 and 609283 "The human nasal cycle" (titles only; abstracts not retrieved) |
| An extra pillow helps because raised head lets gravity drain | OK | UPMC (above): head higher than the body lets gravity help drain the sinuses |

13-year-old read: "mucus", "spongy tissue" and "gravity" are all fine. Short and clear.

Required edits: none.

---

## 62_croaky_voice

| Claim | Verdict | Source |
|---|---|---|
| A cold can make your voice croaky or make you lose it | OK | NHS, "Laryngitis": hoarse or croaky voice, sometimes losing your voice completely; usually caused by a viral infection such as a cold https://www.nhs.uk/conditions/laryngitis/ |
| Voice comes from two folds of tissue (vocal cords); lung air makes them vibrate | OK | Univ. of Minnesota Lions Voice Clinic, "Physiology" https://med.umn.edu/ent/patient-care/lions-voice-clinic/about-the-voice/how-it-works/physiology |
| They vibrate "over a hundred times every second" | OK. Men average about 115 Hz and women about 200 Hz when talking, so "over a hundred" holds for everyone. | UMN Lions Voice Clinic (above) |
| Smooth, light cords vibrate evenly and give a clear voice | OK | UMN (above) |
| A cold makes cords swollen and puffy; heavier cords vibrate slower and unevenly, giving a deeper, rougher voice | OK. The page says floppier folds vibrate more slowly; NHS names inflammation as the cause. | UMN (above); NHS (above) |
| If they swell a lot they can't close properly and air leaks through the gap, so the voice cracks or vanishes | SOFTEN. Commonly stated but I found no source for the gap mechanism. "May" is safer than "can't". | No direct source |
| Resting the voice and sipping water helps; it usually gets better within a week or two | OK. NHS: "usually goes away by itself within 1 to 2 weeks"; rest your voice and drink plenty of fluids. | NHS, "Laryngitis" (above) |

13-year-old read: "vocal cords" is defined. "Croaky" is fine for a UK audience.

Required edits:
- 62_croaky_voice, beat 6: "If they swell a lot, they can't close properly, and air leaks through the gap. That's when your voice cracks, or vanishes." → "If they swell a lot, they may not close properly, so air leaks through the gap. That's when your voice cracks, or vanishes."

---

## 63_deja_vu

| Claim | Verdict | Source |
|---|---|---|
| Deja vu is French for "already seen" | OK | General French translation; Frontiers for Young Minds https://kids.frontiersin.org/articles/10.3389/frym.2015.00001 |
| "Most people have felt it at least once" | SOFTEN. Surveys range from 30% to 100% depending on wording. "Lots of people" is safer. | Frontiers for Young Minds, "What is deja vu?" (above) |
| Scientists aren't sure what causes it | OK | Frontiers for Young Minds (above): "the cause is still unknown" |
| One idea: one brain part gives a familiarity feeling, another retrieves the actual memory | OK. This is the familiarity-versus-recollection idea, and the script hedges it as "one of the best ideas". | Frontiers for Young Minds (above); Cleary et al. 2012, Psychological Science (found via search, PDF not read) |
| Deja vu "might" happen when familiarity switches on but no memory turns up | OK, hedged | Frontiers for Young Minds (above) |
| In one study, deja vu was more common when a new scene was laid out like a place seen before, "but couldn't remember" | SOFTEN. The study reported that participants did not consciously recognise the resemblance, which is not quite the same as being unable to remember. | Scientific American, "Similar scenes spark deja vu" https://www.scientificamerican.com/article/similar-scenes-spark-deja-vu/ |
| "Usually totally harmless" | SOFTEN. Fine for most people. Frontiers frames it as a brief, harmless event outside epilepsy but never says "totally". Drop "totally". | Frontiers for Young Minds (above) |
| Most common in teenagers and young adults, less as people get older | OK. Peaks about ages 15-25, declines after 25. | Frontiers for Young Minds (above) |

13-year-old read: "familiar" and "memory filing system" are clear. "Glitch" is fine. No jargon problems.

Required edits:
- 63_deja_vu, beat 1: "That's deja vu. It's French for already seen, and most people have felt it at least once." → "That's deja vu. It's French for already seen, and lots of people have felt it at least once."
- 63_deja_vu, beat 6: "In one study, people felt deja vu more often when a new scene was laid out like a place they had seen before, but couldn't remember." → "In one study, people felt deja vu more often when a new scene was laid out like a place they had seen before, without realising it."
- 63_deja_vu, beat 8: "Sadly not. It's more like a tiny glitch in your memory filing system, and it's usually totally harmless." → "Sadly not. It's more like a tiny glitch in your memory filing system, and it's usually harmless."

---

## 54_NYE_fireworks_jump

| Claim | Verdict | Source |
|---|---|---|
| A sudden loud bang goes from the ears to the brain stem, which doesn't wait for you to think | OK. The acoustic startle path runs from the auditory nerve to a brainstem nucleus (caudal pontine reticular nucleus) and then to motor neurons. | Wikipedia, "Startle response" https://en.wikipedia.org/wiki/Startle_response |
| Brain stem is "the oldest, fastest part of your brain" | SOFTEN. It is evolutionarily old, but "the oldest" and "the fastest" are too absolute. | Wikipedia, "Startle response" (above) |
| Eyes start to blink in about 30-40 ms | OK. The page gives about 20-40 ms for the eyeblink, so 30-40 is inside the range. | Wikipedia, "Startle response" (above) |
| That is "way faster than you can make a decision" | OK. Voluntary reactions take several times longer. | Wikipedia, "Startle response" (above), plus general reaction-time knowledge |
| A wave rolls down the body: neck, shoulders, arms, then legs | OK. Order is head, neck, shoulders, arms, legs, each later than the last. | Wikipedia, "Startle response" (above) |
| Heart can speed up | OK. Heart-rate acceleration is part of the startle response. | No direct source fetched; standard psychophysiology |
| Knowing it's coming can make the jump smaller but rarely stops it | OK. Preparation and warning cues change the response, and the script says "can". | Wikipedia, "Startle response" (above): posture, preparation and emotional state alter the response |
| Big booms can be felt in the chest because strong sound waves push on the whole body | OK. Low-frequency, high-pressure sound is felt as body vibration. | No direct source fetched; standard acoustics |

13-year-old read: "milliseconds" may not mean much to a 13-year-old. "Brain stem" is explained by the next clause. "Reflex" is unexplained but the context makes it clear.

Required edits:
- 54_NYE_fireworks_jump, beat 2: "That's the oldest, fastest part of your brain, and it doesn't wait for you to think." → "That's an old, fast part of your brain, and it doesn't wait for you to think."
- 54_NYE_fireworks_jump, beat 3: "Your eyes start to blink in about thirty to forty milliseconds." → "Your eyes start to blink in about a thirtieth of a second."

---

## 55_NYE_second_wind

| Claim | Verdict | Source |
|---|---|---|
| "Two things decide when you feel sleepy" | SOFTEN. Sleep pressure and the body clock are the two main drivers, but light, caffeine, stress and activity also matter. Say "Two big things". | Frontiers in Sleep, "forbidden zone" study https://www.frontiersin.org/journals/sleep/articles/10.3389/frsle.2023.1304647/full (describes Process S and Process C as separate factors) |
| Sleep pressure builds up the longer you've been awake | OK | Frontiers in Sleep (above): homeostatic sleep pressure, Process S |
| Body clock is a tiny group of cells deep in the brain | OK. The clock is the suprachiasmatic nuclei (SCN) in the hypothalamus. | Frontiers in Sleep (above) |
| The clock sends a wake-up signal all day that pushes back against sleepiness | OK, standard two-process model | Frontiers in Sleep (above): circadian-driven alertness signal |
| The signal is strongest in the evening, a few hours before usual bedtime | OK. The "forbidden zone" is the period in the hours before habitual bedtime, and the paper defines it as the 2 hours either side of melatonin onset. | Frontiers in Sleep (above) |
| Scientists call it "the forbidden zone for sleep" | OK. Term first described by Lavie in 1986; also called the wake maintenance zone. | Frontiers in Sleep (above) |
| "It's a big part of that late night second wind" | SOFTEN. Plausible, but I found no source tying the forbidden zone directly to NYE second winds. "Likely" is safer. | Frontiers in Sleep (above) |
| After usual bedtime the wake-up signal fades and sleep pressure takes over | OK | Frontiers in Sleep (above) |
| "You might feel the crash soon after midnight" | OK, hedged with "might" | General sleep science; no direct source |

13-year-old read: "sleep pressure" is explained with the sand-in-a-bucket image. "Body clock" is clear. "Forbidden zone" is fun and clear.

Required edits:
- 55_NYE_second_wind, beat 2: "Two things decide when you feel sleepy." → "Two big things decide when you feel sleepy."
- 55_NYE_second_wind, beat 6: "Exactly. It's a big part of that late night second wind." → "Exactly. It's likely a big part of that late night second wind."

---

## 56_NEWYEAR_21_day_myth

| Claim | Verdict | Source |
|---|---|---|
| The 21-day rule is a myth | OK | UCL Behavioural Science blog, "Busting the 21 days habit formation myth" https://blogs.ucl.ac.uk/bsh/2012/06/29/busting-the-21-days-habit-formation-myth/ |
| It comes from a self-help book by a surgeon in 1960 | OK. Dr Maxwell Maltz, a plastic surgeon, preface to Psycho-Cybernetics (1960). | UCL blog (above) |
| He noticed patients took at least about three weeks to get used to changes, like a new face after surgery | OK. Maltz wrote "a minimum of about 21 days to effect any perceptible change in a mental image", citing patients adjusting to a new face. | UCL blog (above) |
| Getting used to something isn't the same as building a habit | OK. The blog says Maltz was writing about mental images, not habits. | UCL blog (above) |
| UCL researchers tracked people building new healthy habits | OK | UCL News, "How long does it take to form a habit?" https://www.ucl.ac.uk/news/2009/aug/how-long-does-it-take-form-habit |
| On average it took about 66 days to feel automatic | OK. UCL reports "the average time (among those for whom our model was a good fit) was 66 days". | UCL News (above) |
| Range of 18 days to an estimated 254 | OK. One person took about 18 days; another was forecast to need up to 254. | UCL blog (above) |
| Missing one day didn't really set people back | OK. Missing one opportunity did not significantly affect habit formation. | UCL News (above) |
| "Sticking with it mattered more than being perfect" | OK. UCL adds that very inconsistent people did not form habits, so "sticking with it" is accurate. | UCL News (above) |
| Doing it at the same time or place, like right after brushing your teeth, helps it run on autopilot | OK. This is cue-based habit advice, consistent with the study design. | UCL News (above); no direct quote retrieved for the toothbrush example |

13-year-old read: "habit", "automatic" and "autopilot" are all fine. "Self help book" is understandable.

Required edits: none.

---

## 57_NEWYEAR_cold_dip

| Claim | Verdict | Source |
|---|---|---|
| Cold water shock happens in the first minute | SOFTEN. RNLI says the initial effects "pass in less than a minute"; the Met Office says around 90 seconds. "First minute or so" fits both. | RNLI, "Cold water shock" https://rnli.org/safety/know-the-risks/cold-water-shock; Met Office https://www.metoffice.gov.uk/blog/2025/cold-water-shock-how-to-stay-safe |
| Cold water causes a huge uncontrollable gasp, then fast, hard breathing | OK. RNLI: involuntary gasp; breathing can increase up to tenfold. | RNLI (above) |
| Blood vessels in the skin close, heart rate and blood pressure rise, heart works harder | OK | RNLI (above) |
| Below 15 C counts as cold water | OK. RNLI: "Anything below 15C is defined as cold water." | RNLI (above) |
| UK seas average about 12 C | OK. RNLI: UK and Ireland sea temperatures average about 12 C. | RNLI (above) |
| So this can happen even on a mild day | OK. Met Office: UK water can stay this cold even on hot days. | Met Office (above) |
| The worst of it usually passes in "about a minute or two" | SOFTEN. RNLI "less than a minute", Met Office about 90 seconds. "A minute or so" is closer. | RNLI and Met Office (above) |
| RNLI advice is "float to live": tilt your head back, spread arms and legs, float until breathing calms | OK. RNLI steps: head back with ears submerged, relax and breathe normally, move hands gently, spread arms and legs, once breathing is under control call for help or swim to safety. | RNLI, "Float to Live" https://rnli.org/safety/float |
| Then swim to safety or call for help | OK | RNLI, "Float to Live" (above) |
| Go with an organised group | OK, sensible safety advice | RNLI, "Cold water shock" (above) |

13-year-old read: "RNLI" is never explained. A 13-year-old outside the UK coast may not know it. "Blood pressure" is fine. "Cold water shock" is defined in beat 1.

Required edits:
- 57_NEWYEAR_cold_dip, beat 1: "That's what cold water does to your body in the first minute. It's called cold water shock." → "That's what cold water does to your body in the first minute or so. It's called cold water shock."
- 57_NEWYEAR_cold_dip, beat 5: "The RNLI says anything below fifteen degrees counts as cold water." → "The lifeboat charity, the RNLI, says anything below fifteen degrees counts as cold water."
- 57_NEWYEAR_cold_dip, beat 7: "The good news is, the worst of it usually passes within about a minute or two." → "The good news is, the worst of it usually passes within about a minute."

---

## 64_ears_ringing

| Claim | Verdict | Source |
|---|---|---|
| Ringing after a loud night is a sign the ears got "a bit overworked" | SOFTEN. RNID calls it a sign your ears may have been exposed to damaging noise levels. Cleveland Clinic says ringing or dullness after loud sound means inner-ear cells have been damaged. "A bit overworked" understates it. | RNID, "The science behind your hearing hangover" https://rnid.org.uk/2026/08/the-science-behind-your-hearing-hangover/; Cleveland Clinic https://health.clevelandclinic.org/ears-ringing-from-a-loud-concert-why-thats-not-a-good-sign/ |
| Inner ear has a snail-shaped tube lined with thousands of hair cells that turn sound into signals | OK | RNID (above); NIDCD Noisy Planet https://noisyplanet.nidcd.nih.gov/have-you-heard/grow-hair-cells |
| Loud music or fireworks overstimulate hair cells and some get worn out and stressed | OK, hedged ("some") | RNID (above): extremely loud sounds can overstimulate inner hair cells and damage them and their connections |
| Stressed hair cells and the nerves behind them can keep firing in the quiet, and the brain hears a ring, buzz or hiss | SOFTEN. The exact cause of tinnitus is not settled. "Can" is hedged but the sentence reads as established mechanism. Add "scientists think". | RNID (above), which describes tinnitus without a full mechanism. NHS tinnitus page defines it as noises that do not come from an outside source https://www.nhs.uk/conditions/tinnitus/ |
| It usually fades within a few hours to a day or so "as things recover" | SOFTEN. I could not find a source for the exact time. Cleveland Clinic says it "fades over the next few days" but warns that fading is misleading, because the damage can stay. "As things recover" is falsely reassuring. | Cleveland Clinic (above) |
| In humans, hair cells don't grow back | OK. NIDCD: fish and birds replace them; mammals including humans cannot. | NIDCD Noisy Planet (above) |
| Lots of very loud nights can damage them for good | OK. RNID: repeated loud music is a common cause of permanent hearing loss and damage builds up over years. Cleveland Clinic says damage accumulates. | RNID (above); Cleveland Clinic (above) |
| Earplugs at gigs and turned-down headphones really matter | OK | RNID (above): earplugs, listening breaks, moving away from loud sources |

13-year-old read: "hair cells" might make a 13-year-old think of scalp hair, but the snail-shell description and the EAR joke make it clear enough. "Gigs" is fine for a UK audience. Optional: say "hair-like cells" at first mention, but not required.

Required edits:
- 64_ears_ringing, beat 1: "That ringing after a loud night is a sign your ears got a bit overworked." → "That ringing after a loud night is a sign your ears took in too much noise."
- 64_ears_ringing, beat 5: "Stressed hair cells, and the nerves behind them, can keep firing even when it's quiet. Your brain hears that as a ring, a buzz or a hiss." → "Scientists think stressed hair cells and nerves can keep firing even when it's quiet. Your brain hears that as a ring, a buzz or a hiss."
- 64_ears_ringing, beat 6: "The good news is, it usually fades within a few hours to a day or so, as things recover." → "It often fades in a day or two, but fading doesn't always mean no damage."

---

## Summary

All 12 scripts are in good shape and I found no outright false claims. Three (53, 56, 61) need no edits. Nine need small SOFTEN edits, 21 in total, mostly for overstated certainty. The main ones: 59 beat 7 overstates "much colder" (a lab study found menthol did not enhance cold ratings); 58 beats 7 and 8 treat the "ancestors" idea and the "uneaten foods stayed just as appealing" result as firmer than they are; 60 beat 5 ("cells shrink and curl") has no source and beat 11 uses "thirsty" when dry skin is not dehydration; 64 beats 1 and 6 are falsely reassuring, because RNID and Cleveland Clinic say ringing after loud sound signals damage and that fading does not mean no damage; and 57 should give the RNLI's under-a-minute figure and explain the acronym. Numbers checked and fine: 34 C cocoa butter, 12 C and 15 C sea figures, 66 and 18-254 days, 1-2 weeks for laryngitis, roughly 115 and 200 vibrations per second, and the 20-40 ms blink. Caveats: some PubMed and PMC pages were blocked by a bot check, so the nasal side-lying claim in 61, the brick-and-mortar skin model in 60 and the "few hours to a day" tinnitus timing in 64 are supported by indirect sources only. A few physics-style claims (heat absorbed by melting chocolate, heart rate in startle) have no fetched source and rest on standard science.
