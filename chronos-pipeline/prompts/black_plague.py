"""
Black Plague Episode — Complete scene data.
Each scene contains: id, title, duration, camera_notes,
image_prompt (for Gemini/Nano Banana Pro),
motion_prompt (for Seedance video animation),
narration (voiceover text for ElevenLabs),
voice_direction (pacing/emotion notes for ElevenLabs)
"""

STYLE_INSTRUCTION = (
    "Match the visual style, color palette, and illustration technique "
    "of the reference image. Maintain cinematic photorealistic historical "
    "illustration style throughout."
)

SCENES = [
    {
        "id": 1,
        "title": "A World Before the Storm",
        "year": "1340 AD",
        "duration_sec": 45,
        "camera_notes": "Wide establishing shot → slow push-in toward cathedral",
        "image_prompt": (
            "Create a cinematic wide-angle illustration of a bustling medieval "
            "European market square in 1340 AD. The scene shows a crowded market "
            "with merchants selling spices, fabrics, and goods from open wooden "
            "stalls. Timber-framed buildings with overhanging upper floors line "
            "both sides of the cobblestone street. A tall Gothic cathedral spire "
            "rises in the background against a hazy sky. Townspeople in period-"
            "accurate clothing fill the street — women carrying baskets, children "
            "running between stalls, a merchant gesturing to his wares. The "
            "lighting is warm golden afternoon light streaming between buildings, "
            "creating long shadows and atmospheric dust particles in the air. "
            "The color palette uses muted earth tones — warm browns, ochres, and "
            "soft amber — with golden highlights. The style is a photorealistic "
            "historical illustration with cinematic composition, similar to "
            "concept art for a documentary film. Extremely detailed textures on "
            "fabrics, wood grain, and stone."
        ),
        "motion_prompt": (
            "Slow cinematic pan across a bustling medieval market. Camera starts "
            "on merchant stalls with spices and fabrics, drifts past townspeople "
            "walking, children running. Gentle wind moves banners. Golden hour "
            "lighting. Atmospheric dust particles in the air. Smooth dolly "
            "movement. 10 seconds."
        ),
        "narration": (
            "Europe in the early 1300s was a world bursting at the seams. After "
            "centuries of growth, the continent held more people than it could "
            "feed. Cities like Paris, Florence, and London were dense, filthy, and "
            "thriving. Markets overflowed with goods from the Silk Road. Cathedrals "
            "reached toward heaven. No one could have imagined that within a "
            "decade, half of them would be dead."
        ),
        "voice_direction": (
            "Warm, inviting tone. Narrator sounds almost nostalgic. Pace is "
            "moderate — painting a picture. Slight pause before 'half of them "
            "would be dead' — then deliver that line with quiet gravity."
        ),
    },
    {
        "id": 2,
        "title": "The Origin — Somewhere in Central Asia",
        "year": "1330s",
        "duration_sec": 40,
        "camera_notes": "Macro close-up of rat → dramatic crane up to wide landscape",
        "image_prompt": (
            "Create a cinematic wide-angle illustration of a vast Central Asian "
            "steppe landscape in the 1330s. In the foreground, a single black rat "
            "sits on dry, cracked earth scattered with sun-bleached animal bones. "
            "In the far distance, a small Silk Road caravan of camels and traders "
            "moves along a dusty path toward the horizon. The sky is dramatic and "
            "ominous — dark storm clouds gathering with occasional breaks of amber "
            "light. The landscape is flat, barren, and stretching endlessly. The "
            "mood is foreboding and desolate. The color palette is heavily "
            "desaturated with hints of dark amber and grey-brown tones. The style "
            "is a photorealistic historical illustration with cinematic lighting "
            "and dark fantasy atmosphere. The composition draws the eye from the "
            "rat in the foreground to the distant caravan, suggesting a deadly "
            "connection between them."
        ),
        "motion_prompt": (
            "Camera begins on a close-up of a rat scurrying across dry cracked "
            "earth, then slowly rises with a dramatic crane shot to reveal a vast "
            "empty steppe stretching to the horizon. A distant caravan of camels "
            "moves along the Silk Road. Storm clouds gather. Wind stirs dust. "
            "Ominous atmosphere. 8 seconds."
        ),
        "narration": (
            "Thousands of miles to the east, in the steppes of Central Asia, "
            "something was stirring. The bacterium Yersinia pestis — living "
            "quietly in fleas, carried by rats — had existed for centuries. But a "
            "perfect storm of trade, travel, and climate change was about to "
            "unleash it on an unsuspecting world. The Silk Road, which had brought "
            "Europe its wealth, was about to deliver its doom."
        ),
        "voice_direction": (
            "Tone shifts to slightly ominous. Pace slows. 'Yersinia pestis' is "
            "pronounced clearly, almost clinically. Build dread gradually. "
            "'Deliver its doom' — measured, foreboding."
        ),
    },
    {
        "id": 3,
        "title": "The Siege of Caffa",
        "year": "1346",
        "duration_sec": 50,
        "camera_notes": "Wide siege shot → close-up catapult → ship departing harbor at dawn",
        "image_prompt": (
            "Create a dramatic nighttime illustration of the medieval siege of "
            "Caffa in 1346. A Mongol army camp sprawls in the foreground with "
            "campfires burning, casting flickering orange and red light. A large "
            "wooden catapult is positioned in the center of the composition, its "
            "arm mid-swing, launching a dark shape over the massive stone fortress "
            "walls of the port city of Caffa. The Black Sea is visible in the "
            "background, dark and still. Thick smoke rises from multiple fires, "
            "drifting across the scene. The fortress walls are tall, imposing, and "
            "lit from below by the fires. The mood is intense, violent, and deeply "
            "ominous. The lighting is dramatic — dark shadows with hot orange and "
            "red highlights from the flames. The style is cinematic photorealistic "
            "historical illustration with extreme detail in the stone textures, "
            "armor, and fire effects. War photography composition with a low "
            "camera angle looking up at the catapult and walls."
        ),
        "motion_prompt": (
            "Dramatic wide shot of a medieval siege at night. A catapult arm "
            "swings forward launching a dark shape over towering stone walls. "
            "Camera shakes slightly on impact. Fires flicker in the Mongol camp "
            "below. Cut to: a Genoese merchant ship hastily leaving the harbor at "
            "dawn, sails unfurling. Dark water. Ominous mood. 10 seconds."
        ),
        "narration": (
            "In 1346, the Mongol army besieged the trading port of Caffa on the "
            "Black Sea coast. But the plague was ravaging the Mongol camp. In a "
            "horrifying act — perhaps the first use of biological warfare — the "
            "Mongols catapulted infected corpses over the city walls. Terrified "
            "Genoese merchants fled by ship, carrying the plague with them across "
            "the Mediterranean. They didn't know it yet, but they were carrying "
            "the end of the medieval world in the holds of their ships."
        ),
        "voice_direction": (
            "Intensity increases. 'Biological warfare' — pause slightly to let "
            "it land. The final sentence about the ships should be delivered "
            "almost like a whisper of dread. This is the turning point."
        ),
    },
    {
        "id": 4,
        "title": "Arrival in Sicily — October 1347",
        "year": "October 1347",
        "duration_sec": 45,
        "camera_notes": "Water-level approach to ship → close-up rat on rope → official recoiling",
        "image_prompt": (
            "Create a haunting illustration of the medieval port of Messina, "
            "Sicily in October 1347. Two large wooden Genoese trading ships are "
            "docked at the stone harbor. On the deck of the nearest ship, several "
            "sailors lie motionless. On the dock below, two port officials in "
            "medieval robes recoil in horror, one covering his mouth and nose with "
            "a cloth. A black rat is visibly crawling down a mooring rope from the "
            "ship onto the dock. The lighting is misty grey morning light — cold, "
            "flat, and eerie, with fog drifting across the water and harbor. The "
            "harbor buildings and wooden pier are weathered and detailed. The color "
            "palette is heavily desaturated — cold greys, muted blues, and pale "
            "bone-white — creating a cinematic horror atmosphere. The style is "
            "photorealistic historical illustration with a somber, dread-filled "
            "mood. The composition frames the ship looming over the small figures "
            "on the dock, emphasizing vulnerability."
        ),
        "motion_prompt": (
            "Foggy morning at a medieval harbor. Camera slowly approaches a docked "
            "wooden ship from water level. A rope hangs from the ship to the dock "
            "— a rat crawls down it. On deck, shadowy figures lie motionless. A "
            "port official on the dock steps back in horror, covering his mouth "
            "with cloth. Fog drifts. Slow, creeping camera movement. 10 seconds."
        ),
        "narration": (
            "In October 1347, twelve Genoese trading ships docked at the Sicilian "
            "port of Messina. The harbor officials who went aboard found something "
            "horrifying — most of the sailors were dead. Those still alive were "
            "covered in mysterious black boils that oozed blood and pus. The ships "
            "were ordered out of the harbor immediately. But it was already too "
            "late. The rats had already scurried ashore. The Black Death had "
            "arrived in Europe."
        ),
        "voice_direction": (
            "Slow, horrified pacing. 'Most of the sailors were dead' — let the "
            "weight sit. 'Black boils' said with restrained disgust. Final line "
            "'The Black Death had arrived in Europe' — deliver with finality, "
            "like a death sentence."
        ),
    },
    {
        "id": 5,
        "title": "The Spread — Like Wildfire",
        "year": "1347-1349",
        "duration_sec": 50,
        "camera_notes": "Overhead animated map → zoom in on key cities as they fall",
        "image_prompt": (
            "Create a dark, atmospheric illustration of a medieval-style map of "
            "Europe viewed from above. The map has aged parchment texture with "
            "hand-drawn medieval cartography styling — coastlines drawn in dark "
            "ink, mountain ranges as small illustrated peaks, cities marked with "
            "tiny building icons. From Sicily at the bottom, glowing red tendrils "
            "spread northward across Italy, France, Spain, and toward England and "
            "Scandinavia — representing the plague's spread. Infected cities emit "
            "a soft red glow. Small skull and cross symbols mark devastated areas. "
            "Dark vignette around the edges. The overall mood is ominous, like "
            "watching a living disease consume a continent. The style is cinematic "
            "photorealistic illustration blended with medieval cartographic art."
        ),
        "motion_prompt": (
            "Top-down view of an aged medieval parchment map of Europe. "
            "Red-glowing tendrils slowly creep outward from Sicily, spreading "
            "across Italy, then France, then England. Cities pulse red as they're "
            "consumed. The spread accelerates. Camera slowly zooms in as more of "
            "the map turns red. 10 seconds."
        ),
        "narration": (
            "The plague moved with terrifying speed. From Sicily, it spread to "
            "Marseille, then Genoa, then Venice. By early 1348, it had consumed "
            "all of Italy. It traveled along trade routes, on ships, in carts, in "
            "the clothes of refugees fleeing infected cities — unknowingly carrying "
            "death with them. Florence lost 60% of its population. Paris buried 800 "
            "people a day. In some villages, there was simply no one left alive to "
            "bury the dead."
        ),
        "voice_direction": (
            "Pace quickens to match the spread — start moderate, accelerate "
            "through the cities. '800 people a day' — slight emphasis. Final "
            "sentence — slow down dramatically to devastating quiet. Let silence "
            "hang for a beat."
        ),
    },
    {
        "id": 6,
        "title": "The Symptoms — A Living Nightmare",
        "year": "1348",
        "duration_sec": 45,
        "camera_notes": "Slow tracking shot through hospital ward → close-up physician's hands → candle flame",
        "image_prompt": (
            "Create a dark, somber illustration of a medieval hospital ward "
            "interior in 1348 during the Black Plague. Simple wooden beds line "
            "the stone-walled room. Several plague victims lie under rough wool "
            "blankets, their faces partially visible in shadow. In the center, a "
            "hooded physician in dark robes leans over a patient, one hand "
            "extended. The only light source is candlelight — two or three candles "
            "on a wooden table — creating dramatic Caravaggio-style chiaroscuro "
            "lighting with deep black shadows and warm golden highlights on faces "
            "and hands. Dust motes are visible in the candlelight. The floor is "
            "rough stone. The atmosphere is heavy, somber, and respectful of "
            "suffering. The color palette is dominated by muted browns, deep "
            "shadows, and warm amber candlelight. The style is cinematic "
            "photorealistic historical illustration with painterly lighting "
            "inspired by Baroque masters."
        ),
        "motion_prompt": (
            "Dim candlelit medieval ward. Camera slowly tracks past wooden beds "
            "— shadowy figures lie still under rough blankets. A hooded physician "
            "leans over a patient, his hand trembling. A single candle flame "
            "flickers, casting dancing shadows on stone walls. The camera movement "
            "is slow, somber, almost respectful. Dust motes drift in candlelight. "
            "8 seconds."
        ),
        "narration": (
            "It began with a headache and chills. Then came the fever, the "
            "vomiting, the dark patches on the skin. Within days, swollen lymph "
            "nodes — called buboes — appeared in the groin, armpits, and neck, "
            "sometimes growing to the size of an egg. They turned black, split "
            "open, and wept. The smell was unbearable. Most victims died within a "
            "week. Some died so quickly that, as one chronicler wrote, they 'ate "
            "lunch with their friends and dinner with their ancestors in paradise.'"
        ),
        "voice_direction": (
            "Clinical but empathetic. List symptoms with measured pacing — "
            "don't rush. 'Grew to the size of an egg' — slight pause. The "
            "chronicler's quote at the end should be delivered with a sad, almost "
            "darkly poetic quality. Pause before and after the quote."
        ),
    },
    {
        "id": 7,
        "title": "The Doctors — Desperate Measures",
        "year": "1348",
        "duration_sec": 40,
        "camera_notes": "Follow shot behind plague doctor → slow orbit to reveal mask → wide street",
        "image_prompt": (
            "Create a cinematic illustration of a plague doctor standing alone in "
            "a foggy medieval cobblestone street at night. The doctor wears the "
            "iconic bird-beak mask (stuffed with visible dried herbs and flowers "
            "at the tip), a long dark leather coat reaching to the ankles, and a "
            "wide-brimmed black hat. He holds a long wooden walking cane in one "
            "hand. Behind him, a single lantern on a wall bracket casts warm light "
            "through the fog, creating a dramatic backlit silhouette effect with a "
            "golden rim light around his figure. The cobblestone street stretches "
            "into darkness, shrouded in thick, low-hanging fog. The stone buildings "
            "on either side are dark with shuttered windows. The mood is eerie, "
            "haunting, and deeply atmospheric — almost horror. The color palette is "
            "dark: deep blacks, charcoal greys, with warm amber lantern highlights "
            "cutting through the cold fog. Style is ultra-detailed photorealistic "
            "historical illustration with cinematic horror atmosphere."
        ),
        "motion_prompt": (
            "A plague doctor walks slowly down a foggy cobblestone street at "
            "night. His long dark coat sways. The bird-beak mask catches lantern "
            "light. Camera follows from behind, then slowly circles around to "
            "reveal the masked face. Fog rolls across the ground. A distant church "
            "bell tolls. Cinematic and eerie. 8 seconds."
        ),
        "narration": (
            "Medieval doctors were powerless. They believed the plague was caused "
            "by 'bad air' — miasma — or by the alignment of the planets. "
            "Treatments included bloodletting, lancing buboes, and placing live "
            "chickens against the swellings. The famous plague doctors, with their "
            "bird-like beak masks stuffed with herbs and flowers, became haunting "
            "symbols of an age that had no answers. No one understood that the true "
            "killers were the tiny fleas riding on the backs of black rats."
        ),
        "voice_direction": (
            "Slightly incredulous tone when describing the 'treatments' — but "
            "never mocking. These were desperate people. 'Haunting symbols' — "
            "reverent. Final sentence about fleas and rats — delivered with "
            "quiet irony. They never knew."
        ),
    },
    {
        "id": 8,
        "title": "Social Collapse — The World Falls Apart",
        "year": "1348-1349",
        "duration_sec": 50,
        "camera_notes": "Side tracking shot alongside cart puller → wide revealing empty city",
        "image_prompt": (
            "Create a deeply somber illustration of an abandoned medieval street "
            "in Florence during 1348. The cobblestone street is eerily empty except "
            "for a single lone figure pulling a wooden cart loaded with cloth-"
            "wrapped bodies. The buildings on both sides have shuttered windows and "
            "closed doors — the city feels abandoned. Empty wooden market stalls "
            "sit unused in the foreground. Two or three black crows perch on the "
            "rooftop ledges. The sky is heavy, grey, and overcast, pressing down "
            "on the scene. Thin fog drifts at ground level. The mood is devastation "
            "and desolation — the complete collapse of normal life. The color "
            "palette is extremely desaturated: muted greys, pale cold tones, with "
            "only hints of brown in the wood and stone. The illustration style is "
            "inspired by Pieter Bruegel the Elder's paintings — observational, "
            "detailed, and deeply human — blended with cinematic photorealistic "
            "style. The composition places the lone figure small against the vast "
            "empty street, emphasizing isolation."
        ),
        "motion_prompt": (
            "An empty medieval city street. A lone man slowly pulls a wooden cart "
            "loaded with cloth-wrapped bodies. Camera tracks alongside him at "
            "walking pace. Shuttered windows line both sides. A crow flies from "
            "one rooftop to another. Wind blows scattered debris across "
            "cobblestones. Grey, overcast, desolate. Absolutely still except for "
            "the man and his cart. 10 seconds."
        ),
        "narration": (
            "Society crumbled. Priests refused to give last rites. Parents "
            "abandoned sick children. Bodies piled in the streets because there was "
            "no one to bury them. In some cities, mass graves were dug — bodies "
            "thrown in layers, sprinkled with lime, then more bodies on top. The "
            "Italian writer Boccaccio described people walking through Florence "
            "stepping over corpses as casually as they once stepped over puddles. "
            "The fabric of civilization was coming undone."
        ),
        "voice_direction": (
            "The heaviest moment in the episode. Speak slowly, with weight. "
            "'Parents abandoned sick children' — pause to let it sink in. "
            "Boccaccio's description — deliver as a quiet, devastating "
            "observation. 'The fabric of civilization' — measured, almost elegiac."
        ),
    },
    {
        "id": 9,
        "title": "The Scapegoats — Blame and Persecution",
        "year": "1348-1349",
        "duration_sec": 40,
        "camera_notes": "Close-up faces → pull back to wide crowd → aerial pulling away",
        "image_prompt": (
            "Create an emotionally intense illustration of a dark medieval night "
            "scene in a European town square in 1348. A fearful mob of townspeople "
            "fills the square, many holding burning torches that cast dramatic "
            "flickering orange firelight across their faces. Some faces show anger, "
            "others fear — several figures point accusingly into the darkness. The "
            "torch fire is the only light source, creating Rembrandt-style dramatic "
            "chiaroscuro — intense warm highlights on faces and hands surrounded "
            "by deep black shadows. Smoke from the torches rises and drifts against "
            "the black night sky. The stone buildings of the town square are "
            "visible in the background, partially lit by the firelight. The mood "
            "is tense, ominous, and tragic — this is a moment of collective fear "
            "turning to violence. The color palette is dark: deep blacks and warm "
            "fire oranges/ambers only. The style is cinematic photorealistic "
            "historical illustration with Baroque-inspired dramatic lighting. The "
            "composition shows the crowd from slightly above and to the side, "
            "creating a sense of the mob's terrifying scale."
        ),
        "motion_prompt": (
            "Close-up of flickering torchlight illuminating fearful, angry "
            "medieval faces in a crowd. Camera slowly pulls back to reveal a "
            "growing mob in a dark town square. Shadows dance on stone walls. The "
            "mood is tense, terrifying. Camera continues pulling back, the mob "
            "growing smaller as we rise above, emphasizing the tragedy from above. "
            "8 seconds."
        ),
        "narration": (
            "In their desperation for answers, people turned on each other. "
            "Across Europe, Jewish communities were blamed for poisoning wells. In "
            "Strasbourg alone, 2,000 Jewish people were burned alive on a wooden "
            "platform in the town's cemetery. In total, over 200 Jewish "
            "communities were destroyed. The plague didn't just kill bodies — it "
            "poisoned minds. Fear, when left unchecked, creates monsters far worse "
            "than any disease."
        ),
        "voice_direction": (
            "Tone shifts to righteous grief. '2,000 Jewish people were burned "
            "alive' — state clearly, without flinching. This is history; don't "
            "soften it. The final line about fear and monsters — deliver as a "
            "universal lesson, with quiet conviction."
        ),
    },
    {
        "id": 10,
        "title": "The Aftermath — A New World",
        "year": "1353+",
        "duration_sec": 50,
        "camera_notes": "Macro sprout through earth → tilt up → wide sunrise landscape → figure walking",
        "image_prompt": (
            "Create a hopeful, luminous illustration of a medieval European "
            "landscape at sunrise, set after the Black Plague around 1353. The "
            "foreground shows cracked, dry earth with small spring flowers and "
            "green shoots pushing through — a powerful symbol of renewal. In the "
            "middle ground, a single farmer figure walks with determination, "
            "pulling a simple wooden plow. The background reveals wide, rolling "
            "green fields stretching to the horizon, with the distant silhouettes "
            "of partially abandoned village buildings. The sky is dramatic and "
            "beautiful — golden sunrise light breaking through heavy clouds in "
            "long shafts of warm light, illuminating the fields below. The entire "
            "mood shifts to hope, rebirth, and resilience. The color palette is "
            "warm: golden amber sunrise, fresh greens, soft earth tones — a stark "
            "contrast to the cold desaturated tones of the plague scenes. The "
            "style is cinematic historical illustration with the luminosity and "
            "optimism of a new dawn. The composition leads the eye from the "
            "sprouting flowers to the farmer to the sunrise, telling a story of "
            "survival."
        ),
        "motion_prompt": (
            "Dawn breaks over an empty medieval landscape. Camera starts on "
            "cracked earth with a single green sprout pushing through. Slowly "
            "tilts up and widens to reveal rolling green fields stretching to the "
            "horizon. Golden light breaks through clouds. A distant figure walks "
            "toward the sunrise. Birds fly across the frame. Hopeful, redemptive. "
            "Music swells here. 10 seconds."
        ),
        "narration": (
            "By 1353, the worst was over. Between 75 and 200 million people had "
            "died — roughly half of Europe's population. Entire villages had "
            "vanished. But from the ashes of this catastrophe, a new world emerged. "
            "With so few workers left, survivors could demand higher wages. Serfdom "
            "began to collapse. The Church, which had failed to stop the plague, "
            "lost its absolute authority. People began questioning, thinking, "
            "exploring. Some historians argue that the Black Death, in its terrible "
            "way, helped plant the seeds of the Renaissance — and the modern "
            "world we live in today."
        ),
        "voice_direction": (
            "Begin somber with the death toll — '75 to 200 million' stated "
            "with gravity. Then gradually shift to hope. Each sentence about the "
            "new world should carry a bit more warmth, more light. End with "
            "genuine wonder — the idea that something so terrible gave birth to "
            "the modern world. Final words should feel like dawn breaking."
        ),
    },
]
