# Service card illustrations — ChatGPT image prompts

The reference pack's 21 card illustrations are templated variants (one plant silhouette serves six services, one
arched building serves three, one road serves three). These prompts produce one distinct illustration per service
in the same gold line-art style used across the site.

## How to use

1. Open one new ChatGPT conversation (GPT-4o / image generation) and paste the **Style block** once, together with
   subject 1.
2. For every following image paste `Same style and rules. Subject <n>: …` using the lines below, one at a time.
   Keeping everything in one conversation keeps the line weight and look consistent.
3. Download each result as PNG and name the file **exactly** as the slug shown in bold (for example
   `district-cooling.png`). Put all 21 files in one folder and share the folder path.
4. The site build will trim, fit to the 2:1 card slot and convert to WebP; nothing else is needed from you.

## Style block (paste once)

```
You are producing a consistent set of 21 website illustrations for an architectural approvals consultancy in Al Ain, UAE.
Produce ONE image per request. Rules for every image:
- Flat vector-style line illustration, like a clean SVG icon: thin single-weight outlines in gold (#AD7E2D) only.
  Optional single flat fill in very pale cream (#F3E9D6) on one plane for depth. No other colours.
- Transparent background (PNG with alpha). No frame, no card, no border, no shadow, no gradient, no texture.
- Centered subject sitting on one thin gold ground line, occupying about 70% of the width, in a landscape 3:2 image.
  Keep the whole subject inside the middle horizontal band so it can be cropped to a 2:1 strip.
- Minimal architectural-drawing feel; clear, recognisable silhouette; avoid clutter.
- Absolutely no text, letters, numbers, logos, flags, emblems, people or faces.
- No palm trees unless the subject line says so.
When I say "Same style and rules. Subject N: …" produce the next image with the identical style.

Subject 1 (file: municipality.png): a civic municipality building with a wide arched entrance portico, a row of
smaller arches, a shallow dome, a short flight of steps and one date palm at each side.
```

## Subjects 2–21 (paste one at a time, prefixed with "Same style and rules.")

- **civil-defense.png** — Subject 2: a modern fire station with two large roller doors and a fire engine parked in
  front, a fire hydrant on the pavement and a small flame symbol above the roof line.
- **environmental.png** — Subject 3: a group of three leafy trees of different heights beside a calm pond, with a
  low mountain range behind and a simple sun; one leaf symbol floating above.
- **traffic-transport.png** — Subject 4: a highway interchange with one curved flyover ramp crossing over a straight
  road, lane markings, a traffic light and a single car on the lower road.
- **electricity-water.png** — Subject 5: a tall lattice electricity pylon with sagging cables on the left and a
  round elevated water tower tank on legs on the right, a lightning bolt and a water drop symbol above each.
- **sewerage.png** — Subject 6: a circular wastewater treatment tank seen in elevation with a walkway rail, a short
  pipe run with two valves entering it, and a round manhole cover on the ground line.
- **urban-planning.png** — Subject 7: an isometric master-plan: a grid of plots with roads, a roundabout, a cluster
  of varied low-rise buildings and small landscaped squares, with one palm; drawn as a planning model.
- **utilities.png** — Subject 8: the utility connection point of a building: a wall section with an electricity
  meter cabinet, a gas-style valve box, a water meter chamber and three service pipes and cables entering the ground.
- **telecom.png** — Subject 9: a tall lattice telecommunication mast with antenna panels at the top and a small
  dish, concentric signal arcs radiating from the tip, a small equipment cabin at its base.
- **construction-demolition.png** — Subject 10: a tower crane lifting a steel beam over a mid-rise building under
  construction wrapped in scaffolding, with a small excavator at ground level.
- **noc.png** — Subject 11: an open document folder with a certificate sheet lifted out of it, the sheet carrying a
  round approval stamp and a large tick mark; a second sheet behind it.
- **idas.png** — Subject 12: three stacked, slightly offset translucent drawing layers in isometric view, the top
  layer showing a simple road and building footprint plan, a set-square and pencil resting beside them.
- **storm-water.png** — Subject 13: a cut-away road kerb with a linear drainage grating, falling rain drops above,
  and a large circular stormwater pipe in section below carrying water to a manhole.
- **road-design.png** — Subject 14: a straight dual-carriageway road receding to the horizon with dashed lane
  markings, a kerbed median with street lights, two traffic cones and a temporary diversion barrier on one lane.
- **district-cooling.png** — Subject 15: a district cooling plant: a rectangular plant building with two
  cooling-tower fans on the roof, large insulated chilled-water pipes with flanges running out of it, a snowflake symbol.
- **pipeline.png** — Subject 16: a long above-ground pipeline on support cradles with bolted flanges, a hand-wheel
  gate valve in the middle, and an open trench section on the right where the pipe goes underground.
- **parking.png** — Subject 17: a shaded car park: a flat steel canopy on slim posts covering three cars parked in
  marked bays, with a wheel stop and an arrow painted on the ground showing circulation.
- **building-entrance.png** — Subject 18: a commercial building entrance with a wide cantilevered canopy, double
  glass doors, three steps plus an accessible ramp with handrail, and two bollards.
- **villa.png** — Subject 19: a modern two-storey flat-roofed villa with a timber-screen upper façade, a shaded
  terrace, a boundary wall with gate, garden planting and one palm.
- **building.png** — Subject 20: a five-storey mixed-use building façade with ground-floor shop glazing, balconies
  on every upper floor, vertical screening fins and a roof parapet.
- **structural-evaluation.png** — Subject 21: an exposed reinforced-concrete structural frame of columns and beams
  across three bays and two storeys, with a surveyor's level on a tripod in front and a crack-check magnifying glass.

## Slugs (file names) the build expects

building-entrance, building, civil-defense, construction-demolition, district-cooling, electricity-water,
environmental, idas, municipality, noc, parking, pipeline, road-design, sewerage, storm-water,
structural-evaluation, telecom, traffic-transport, urban-planning, utilities, villa
