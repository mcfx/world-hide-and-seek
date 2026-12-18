# Hider truth — game 2, round 1 (BLUE hides) — SECRET, referee only
Last update: 2026-12-17T22:55Z real (task 9: Q6 Coastline CORRECTED).

## Ruling: hiding plan VALID (no replan). Zone station: **Voz do Operário** tram stop (Carris 28E), São Vicente,
## Lisbon, Portugal — map icon OSM node 4734015849 at 38.7150467, -9.1287442 (ref 14801; twin node 4381810059, ref 14802,
## 6 m away). Zone = 805 m around the icon. Fixed at 2026-12-15T01:00Z.

## Actual journey (all past dates; actual times)
| UTC | Event | Basis |
|---|---|---|
| 14 Dec 01:00Z | Leaves Dhoby Ghaut MRT (NS → City Hall → EW → Tanah Merah → CG) | timetabled headways (Mon 09:00 SGT) |
| ~01:39Z / ~01:45Z | Changi Airport MRT / in terminal landside | NS 2 min, EW City Hall–Tanah Merah 18 min, CG 8 min + transfers/waits |
| 05:04Z (13:04 SGT) | SQ368 off-block (ATD wheels-off 13:19 SGT = 05:19Z), A359 9V-SJ | FR24 via flights.py, evidence 20261217T205416Z-8eb02908 (SQ368 page, fetched 20:54Z; referee query 21:10Z returned the same cached data) |
| 18:26Z (19:26 CET) | SQ368 landed MUC; gate ≈18:36Z (taxi-in 10) | FR24 |
| ≈19:21–19:36Z | Schengen side at MUC after EES first registration (45, max 60) | G2-ENTRY / P2-EESX |
| ≈19:41Z (20:41 CET) | At LH1780 gate (transfer security + walk 10) — before gate closure ≈19:50Z (20:50 CET). MCT 30 (T2) met: 96 min gate→off-block. **MADE** | P2-EESX |
| 20:12Z (21:12 CET) | LH1780 off-block (ATD 21:22 CET = 20:22Z), A320 D-AIU | FR24, evidence 20261217T205505Z-3e7b7d9b |
| 23:04Z (23:04 WET) | LH1780 landed LIS; gate ≈23:14Z (taxi-in 10) | FR24 |
| ≈23:34Z | Landside LIS T1 (Schengen-internal, no immigration, 20 min, night) | game-1 §2.4 |
| ≈23:39Z | Aeroporto metro platform (5 min) | |
| ≈23:45Z | Red line departs (weekday 22:30–01:05 headway 9'45" → wait 6) | Metro Lisboa frequencies, evidence 20261217T210543Z-b8f10a72 |
| ≈00:01Z | Alameda (16 min); red→green change 5 min; green headway 9'20" → wait 6 | same |
| ≈00:12Z → ≈00:19Z | Green line Alameda → Martim Moniz (4 stops, 7 min) | |
| ≈00:22Z | Street level at Martim Moniz (3 min). Before BLUE's 00:44Z cut-off, so the walk applies | |
| **≈00:41Z** | **At Voz do Operário stop**: walk 905 m on OSM foot route (evidence 20261217T211233Z-1fe01deb), ≈70 m climb (DEM profile 20261217T211240Z-d73ce61b): 12.1 + 7 = 19 min | P-WALK1 |
| 15 Dec 01:00Z | At the stop (38.71505, -9.12874). Hiding period ends; zone fixed. | |

- Delays: SQ368 ~4 min late off-block, gate 26 min late; LH1780 on time (early arrival). No notices, no decision for BLUE.
- No disruption found: no Lisbon Metro strike or Carris 28E change for 14–15 Dec 2026 (Carris service-change list,
  evidence 20261217T210543Z-4fce7a0e; old 28E notices resolved: 20261217T211120Z-0c296f9a, 20261217T211121Z-228e959e);
  no MRT closure on the Changi branch found for Dec 2026.
- Map: Singapore, Germany, Portugal on the map; SIN–MUC nonstop (overflight only). EES first registration done at MUC
  (BLUE is now EES-registered: later Schengen entries are "repeat").

## Service requirements (local day Tue 2026-12-15, WET = UTC)
- A: Carris 28E at Voz do Operário, both directions (evidence 20261217T210551Z-ce13c952 stop 14802 towards Campo de
  Ourique; 20261217T210557Z-d14ac8e2 stop 14801 towards Martim Moniz). 07:00–21:00 combined largest gap ≤ 14 min
  (14802 alone ≤ 14; 14801 alone ≤ 19). The API labels it "Week – School Vacations"; 15 Dec is a school day, but any
  weekday variant of 28E is far inside 60 min. PASS. OSM nodes verified (20261217T211319Z-baf4acae,
  20261217T211320Z-72de887f): railway=tram_stop, Carris.
- B: LIS (Humberto Delgado, hundreds of daily departures) → Metro red (≤ 9'45" in 07:00–21:00) → Alameda → Metro green
  (≤ 6'25") → Martim Moniz → walk 905 m (or tram 28E). PASS.

## Hider position now
- 2026-12-15T01:00Z: at the Voz do Operário stop, 38.71505, -9.12874 (inside the zone; centre).
- Provisional final spot (not binding, checked at endgame): dead end of Beco do Forno da Galé (OSM way 104595551),
  38.71066, -9.12969, 0.50 km from the icon (inside the 805 m zone).

## Fallback stations (not needed): Martim Moniz metro (38.71750, -9.13601); Aeroporto metro (38.76862, -9.12827);
## München Ostbahnhof / Flughafen S-Bahn.

## Secret orders (orders_secret.md, filed by 2026-12-18T04:08 local file time) — see r1_state.md for evaluation notes
- S1 wake: seekers first within 50 km of the zone icon (on or off transit). Expires endgame start.
- S2 wake: seekers first within 3 km of the zone icon. Expires endgame start.
- S3 wake: seekers book/board a flight to an airport within 300 km of the icon (LIS, OPO, FAO, any Portuguese/SW-Spanish
  airport). Expires endgame start.

## Seeking — hider positions
- 01:00Z at the Voz do Operário stop (38.71505, -9.12874).
- 01:00–01:06Z walked ≈350 m to the Miradouro da Graça (Sophia de Mello Breyner Andresen) terrace, 38.71652, -9.13154
  (0.29 km from the icon, inside the zone). Q1 timelapse shot there 01:07–01:12Z, facing roughly NW, phone tilted
  ≈55–60° up (frame ≈15° to just past the zenith), 0.5x. Answer sent 01:13Z. Still there at 01:13Z.

## Q1 truth check (Timelapse of the Sky, 01:07–01:12Z at 38.7165, -9.1315)
- Sun ≈ −72° (USNO: sunset 17:16Z, civil twilight ends 17:46Z, rise 07:47Z; evidence 20261217T211939Z-6dd381a3).
- Moon: set 22:17Z on 14 Dec (USNO 20261217T211937Z-fe0c801b) → below the horizon. Waxing crescent 24–33 %.
- Cloud: LPPT METARs 0030Z/0100Z/0130Z CAVOK (Iowa Mesonet 20261217T212006Z-1d9e8063); Open-Meteo cloud 0 % all layers
  00–02Z (20261217T212013Z-9ffcdb05). "Completely clear" CORRECT.
- Stars at 01:10Z (USNO celnav 20261217T211940Z-695e013b): **Capella alt 78° az 313 (mag 0.1)** — inside a NW frame,
  upper part, near centre; Mirfak alt 59 az 305 (1.8); Schedar alt 36 az 318 (2.2); Hamal alt 37.5 az 272 (2.0);
  Polaris alt 39 az 359 (2.0); Alpheratz alt 18 az 293. Jupiter/Mars are in the east (behind). Under city glow a phone
  ultrawide shows Capella clearly and only a few mag-2 stars faintly → "very faint ... just visible" CORRECTED to
  "a few faint points, one in the upper part clearly brighter". Sky rotation ≈1.25° in 5 min (≈0.9° for Capella) =
  tens of pixels in a 0.5x frame → "hold their positions" CORRECTED to "barely move".
- Bottom-edge glow at ≈15° elevation over central Lisbon: plausible. No aircraft: not verifiable, plausible (LIS night
  restrictions; RWY 03 approaches would be below the frame's bottom edge from here). Accepted.
- 01:13–≈02:00Z walked back (≈350 m) to the Voz do Operário stop; there at 02:09Z (38.71505, -9.12874).

## Q2 truth check (Photo: Your Station's Interior, asked 02:05Z, answered 02:09Z)
- The station is an on-street tram stop: two kerbside platforms (OSM nodes 4381810058 / 4381810060, shelter=yes,
  open-fronted street shelters, bench=no) on Rua da Voz do Operário; no station building, hall or enclosed room (Overpass
  20261217T213213Z-7472ba11). An open street shelter is street furniture, not a station interior → the subject does not
  exist → "I cannot answer the question" is the CORRECT official answer. Reward D1K1 applies (time-yellow#9 kept).

## Q3 truth check (Photo: Nearest Street, asked 02:10Z, answered 02:20Z) — task 5
- Movement: 02:10Z left the Voz do Operário stop; walk 559 m (BLUE's OSM-way router; routing.openstreetmap.de was
  down, HTTP 502: evidence 20261217T214855Z-5fd55da8) via Rua da Voz do Operário > Largo da Graça > Travessa da Pereira
  > Rua da Senhora da Glória > Rua Leite de Vasconcelos, plus ≈15 m to the spot; climb ≈8–10 m (stop 80 m → Largo da
  Graça ≈88 m → 68 m). ≈7.7 + 1 = ≈9 min → **at the spot ≈02:19Z**. Photo ≈02:19–02:20Z, sent 02:20Z: in window.
- **Position at 02:20Z: south sidewalk of Rua Leite de Vasconcelos, ≈38.71802, -9.12690** (against the facades of
  nos. 77/81), 0.37 km from the icon (inside the zone). Camera faces ≈N across the street to nos. 76–80.
- Nearest street: OSM way 4472479 Rua Leite de Vasconcelos (residential, asphalt, lit, sidewalk=both,
  parking:lane:both=parallel) at 5.6 m. Next: Rua C da Quinta do Ferro 16.0 m (joins ≈17 m E), footway 238049200 16.4 m.
  **Subject CORRECT.** (OSM map around the spot: evidence 20261217T214157Z-1b8c645f.)
- Geometry (local metres, spot = 0,0, +y = N): road centreline y≈5.6; north facades of 78/80/82 at y≈18.9–21.3, 76 at
  y≈15.8 (CML Edificado 20261217T214600Z-9348885c). Continuous terrace from x≈-65 to +63 (84 at the W end, 7 levels +
  roof level per OSM; the roofs of 78–82 carry lift/stair towers).
- **Trees (omitted by BLUE)**: CML Arvoredo inventory (evidence 20261217T214413Z-ded97096, dataset updated 2026-12-11):
  a row of *Celtis australis* in tree pits on the north sidewalk, "Árvore" (living): x=-2.9/y=15.6 (PAP 225 cm),
  x=9.8/14.7 (255), x=-17.9/17.6 (130), x=23.8/11.9 (210), x=-30/16.8 (245)… Esri World Imagery z19 tiles
  (20261217T214323Z-6210efe9, 20261217T214324Z-553a4a16, 20261217T214324Z-46faa1e6, 20261217T214325Z-0bae01d0)
  show large, dense crowns along the whole north side; OSM tree_row 238112962 opposite the spot. In a portrait main-lens
  frame (±26.6° H) the trunk at x=-2.9 is in frame at ≈10° left of centre (≈72 cm diameter at 16 m). Crowns
  (≈5–6 m radius) of that tree and of the x=9.8 tree cover the upper part of the frame, including both upper corners.
  Leaf state on 15 Dec is unknown (deciduous; leaves fall Nov–Dec in Lisbon), so the text says "crowns".
- Far sidewalk: calçada (OSM footway 238049200 surface=sett; Commons photo 16 Nov 2025 at the E end of the street,
  evidence 20261217T214527Z-ae877573, shows pale small-sett calçada sidewalks and an asphalt road). "Pale, finely textured
  stone-paved": CORRECT. Behind a nose-to-tail parked row (roof ≈1.5 m), a 1.6 m eye level cannot see the ground, so the
  sidewalk shows only in the gaps. Wording corrected.
- Sky: LPPT 0200Z/0230Z CAVOK 08/07 (evidence 20261217T214751Z-4053af61): clear. Moon below the horizon (set 22:17Z).
  But a level portrait frame reaches only ≈14–15 m up the facades at 19–21 m, and the facing row is far taller (lift
  towers, no. 84 at 8 levels). The crowns also cover both upper corners, so **no sky in frame**: strip removed.
- Not verifiable (accepted as plausible): facade colour "light-coloured" (no street-level image of nos. 76–80 found;
  Street View not used), balconies with metal railings, lit windows, the parking occupancy at 02:20 local (Tue),
  no people or moving vehicles. Near-side parked cars: the described view needs a gap in the near row in front of the
  camera (or a spot a few metres along the sidewalk); accepted as BLUE's framing choice.
- Light: street lamps (lit=yes), lit windows. Sun ≈-70°. OK.
- Reward: draw[Q3-photo] time-percent-10#1, kept (D1K1). Hand: time-yellow#9, time-percent-10#1.

## Hider position now
- 2026-12-15T02:20Z: Rua Leite de Vasconcelos, south sidewalk, ≈38.71802, -9.12690 (0.37 km from the icon, in zone).

## Q4 truth check (Photo: Three Buildings Visible From Your Station, asked 02:21Z) — task 6 — SENT BACK
- Movement: 02:22Z left Rua Leite de Vasconcelos and walked 559 m back to the stop (≈9 min) → at the stop ≈02:31Z.
  Photo ≈02:31Z on the NE platform (Carris 14801, OSM 4381810060, 38.715054, -9.128709). OK as a station entrance
  (P2-STOP-ENTRANCE).
- Geometry (OSM 20261217T220119Z-7d2bafe8; CML Edificado 20261217T220150Z-195bd491). Rua da Voz do Operário runs
  ≈342°, so straight across is ≈252° (BLUE said ≈225°). Carriageway ≈9 m (NE kerb x≈-0.5; SW kerb ≈-9.6; double tram
  track). The SW facades are **11.6–12.1 m** perpendicular from the NE platform. Facades along the SW side, t = metres
  from no. 1's south corner, with the perpendicular from the camera meeting the facade at t≈9.7:
  - Rua de São Vicente 2-8, the corner building: t −13.8…0.5 (≈14 m).
  - **Rua da Voz do Operário 1: t 0.3…25.7 (≈25 m), ONE building with one roof** (Esri z19 tiles
    20261217T220611Z-1b754cdf, 20261217T220612Z-161fb9a6, 20261217T220613Z-85f4b0b4, 20261217T220613Z-ed4d7fb7).
  - No. 5: 25.2…36.5. No. 7: 36.3…47.6. Nos. 9-17 (A Voz do Operário): 50.6…106.7. There is **no separate no. 3**.
- Facade identities, from Commons photos of Oct 2016 (20261217T220234Z-dc0bc7f7, "2016-10-24 Lissabon 6280") and
  Mar 2016 (20261217T220250Z-409f1248). Grey-blue flaking plaster with green-framed windows in stone surrounds and
  iron balconies, then a deep red facade with white frames, pale stone surrounds and black iron balconies, then a
  grey/stone-coloured building. The stop 14802's shelter (dark roof) and stop pole stand **in front of the red
  facade** in both photos. OSM shelter node 4381810058 is at t≈5.9, inside no. 1's frontage. With no. 1 under one roof,
  **red = no. 1 (25 m)** and **grey-blue = the corner building Rua de São Vicente 2-8** (BLUE wrongly calls it no. 1 /
  OSM 98582943). The lamp on the curved black bracket is at the grey-blue/red junction (2016). Roadway: grey setts with
  patches, double track. Pale calçada sidewalks. No Commons image of these facades newer than 2017 was found, and
  BLUE's Mapillary sources could not be checked (no API access).
- **Framing impossible**: BLUE's three buildings (grey-blue + red + no. 5) span t −13.8…36.5 ≈ 50 m, i.e. −63°…+66° =
  **≈129° of view** from the platform. Even BLUE's own reading (no. 1 = grey + red, then no. 5) spans 36 m ≈ 104°.
  Phone upright gives 53° (1x) or 90° (0.5x); landscape 0.5x gives 106°. Not even no. 1 alone (25 m ≈ 94°) fits
  upright straight across. Fixing it would change the subject → **sent back** (world_rules §6). Possible compliant
  frames exist, e.g. looking obliquely along the SW side from the platform, where farther buildings narrow.
  The choice is BLUE's.
- Light/weather 02:31Z: dark (sun ≈ −70°), moon below the horizon, LPPT 0230Z CAVOK (20261217T214751Z-4053af61). Shelter
  lit=yes (lit panel plausible). Overhead tram wires: yes (contact_line).
- Reward stays: curse-strongman#1 kept (D1K1).
- Hider position 02:32Z: NE platform of the Voz do Operário stop (38.71505, -9.12871).

## Q4 re-answer check (photo retaken ≈02:38Z, sent 02:40Z) — task 7 — CORRECTED
- Same position: NE platform 14801 (38.71505, -9.12871). Level portrait 1x, aimed ≈320° → frame ≈293–347°.
- Bearings from the camera (CML/OSM facade line). No. 1 (red) t 20–25.7 at 293–304° (cut at the left edge). **No. 5**
  304–318° (19.7–29.4 m). **No. 7** 318–324°. **A Voz do Operário 9-17** ≈326–335° (43–98 m; full width in frame).
  Street axis ≈339–342°; the SW kerb recedes into the right part; NE garden wall of the Teles de Menezes palace
  (238112964) from ≈13 m ahead at the right edge (346.6°) to 44 m (≈341°); NE no. 22 beyond (≈340°).
- Vertical: no. 5's nearest corner, 4th-storey top ≈13.6 m + ≈1 m of slope at 19.7 m → ≈33.4°, just inside the
  ≈33.6–35.8° half-FOV. The farther buildings fit easily. Bases visible (no SW-side parking: double track; 2016 photos).
- Sky: rooftops fall below the frame top from ≈310° rightwards (no. 7 ≈25° up at the centre, the 9-17 building ≈20°,
  near the vanishing point <10°) → sky wedge from just left of centre to the right edge, not just "a strip".
  USNO celnav 02:38Z (20261217T221535Z-d4724727): in the frame's sky only Schedar (mag 2.2, alt 24.9° az 324°), which
  is faint and needs no mention (P2-SKY). Capella 63.7° and Mirfak 45° are above the frame. Moon below the horizon.
  CAVOK.
- Signpost with several direction arms and black bollards in front of no. 5: matches the Mar 2016 photo
  (20261217T220250Z-409f1248). No. 5's pale cream colour and green doors come from BLUE's 2024 Mapillary images (in
  2016 the facade was greyish with a dark roller door; a repaint is plausible). Accepted, unverified.
- Corrected: the farthest building is right of centre; the sky extent; the street towards the right-hand part; the
  near side at the right edge is a wall.

## Q5 truth check (Photo: Tallest Building Above Three Stories, asked 02:41Z, photo ≈02:47Z, sent 02:49Z) — task 8
- Position: NE platform 14801 (38.71505, -9.12871). Subject: red Rua da Voz do Operário 1. **4 storeys** in the
  Oct/Mar 2016 photos (OSM's building:levels=3 is an undercount). It is ≈11.9 m across, cornice ≈15–16 m → ≈48–50°
  up at the near point. Competitors from 14801:
  - Palácio Teles de Menezes (the NE side, the platform at its NW corner): 3 storeys + attic (OSM levels 3, roof
    levels 1; a sales brochure says ground, 1st, 2nd and an attic) → not above three storeys (P2-TALLEST).
  - Grey-blue corner building Rua de São Vicente 2-8: 3 levels + roof (OSM); even if 4, ≤41° from 15–26 m.
  - Nos. 5/7 (4 storeys at 20–30 m) ≤34°. A Voz do Operário 9-17 at 43 m+ ≈24°. The São Vicente church/monastery is
    hidden by the palace or far (≤25°).
  → red no. 1 is the correct subject.
- Framing: landscape 0.5x, aimed ≈258–260°, tilt 10–25° keeps the full width (−38°…+53° from the normal, 92° < 106°)
  and the roofline in the top third (roof ends at y ≈0.6–0.9 of the half-height). Shelter 14802 + yellow pole
  (Mar 2016 photo: yellow "734 28E" pole) and bollards in front ✓. Lamp on a curved bracket at the left end ✓. Slices:
  grey-blue (left), no. 5 pale cream (right) ✓, consistent with Q4.
- Sky: CAVOK. **USNO 02:49Z (20261217T222738Z-bc669954): Betelgeuse (mag 0.5) alt 50.0° az 225.8°**. The red roof edge at
  that azimuth (t≈3.7, 13.4 m) is at ≈46–48°, so the star is 2–4° above the roofline at x≈−0.5 (left of centre), inside
  every compliant frame. Under P2-SKY it is added ("one bright star just above the roofline, left of centre"). Aldebaran,
  Rigel and Bellatrix are behind the building. Elnath (1.65) near the top edge and Mirfak (1.8) at the right are faint,
  so they are optional. Moon down.
- Reward: powerup-discard-me#2 kept.
- Hider position 02:49Z: NE platform (38.71505, -9.12871).

## Q6 truth check (Photo: Coastline, asked 02:50Z, photo ≈03:06Z, sent 03:07Z) — task 9 — CORRECTED
- Movement: 02:51Z left the NE platform; OSRM foot route 921 m (evidence 20261217T224557Z-c4b6ef71; Calçada de São
  Vicente > Escolas Gerais > Loureiro/Regueira/Formosa becos > Rua de São Miguel > Beco do Pocinho > Rua de São Pedro >
  Terreiro do Trigo > across Av. Infante D. Henrique) + ≈40 m unmapped from the snapped sidewalk point (-21,+33 m) to the
  spot. Climb 7 m (DEM 20261217T224609Z-1da191d7; one step, likely noise). 961 m / 4.5 km/h + 0.7 = **13.5 min → ≈03:04.5Z**.
  BLUE's "arr ~03:05Z" OK. Whole route ≤ 713 m from the icon (inside the zone). Photo ≈03:06Z, sent 03:07Z (deadline 03:10Z).
- **Position ≈03:06Z: Doca da Marinha, NE corner of the basin, on the pale stone strip along the basin's east edge,
  38.70862, -9.12945** (0.72 km from the icon, inside). OSM map evidence 20261217T224131Z-b5c3c472; Esri z19 tiles
  20261217T224309Z-36211691 … 20261217T224313Z-44e60311 (3×3, y 200916–918, x 248847–849).
  - OSM: coastline 680558215 runs along the basin's north quay, its east edge (-6,10)→(17,-32) [local m, spot = 0,0] and
    round a **solid jetty/quay ≈10–20 m wide closing the basin on the south** (inner edge (18,-34)→(-81,-90), tip ≈(-83,-94),
    outer edge back to (45,-30)), which joins the riverfront quay in front of the lawn and the cruise-terminal quay
    (pier 1338621755, SW tip (70,-66)). Basin = natural=water/harbour 1226716239 "Doca da Marinha", mouth to the WSW.
    Floating pontoons 1046903846–851 (one along the jetty's inner side, (17,-32)→(-81,-88); finger pontoons at 200–235°).
    No fence/gate between the north promenade and the strip; port fence 823686732 starts at (45,-30) running NE (outside
    the frame). Public maritime-tourism dock (boats operate 9–20 h, berthed overnight: plausible).
  - Imagery: pale stone strip ≈3 m wide along the east edge, a dark band, then a large lawn to the E; the jetty is a broad
    paved quay; a white motor yacht moored along its inner side (≈184°, 40 m); a ≈50 m white passenger vessel moored on
    its outer side (≈186–208°, 71–100 m) **in the imagery (date unknown)** — presence on 15 Dec unverifiable (no AIS
    history checked; tour/yacht berth), accepted as absent per P2-PHOTO-GEOM "unknown night states".
- **Frame** (landscape 1x level, aim 165°, ±33.6° H → 131–199°, ±26.6° V). Camera ≈1.6 m above the paving, paving
  ≈2 m above the water (assumed; tide not needed).
  - Bottom: the strip's water edge (bearing ≈148–151°) starts at the bottom just left of centre and recedes up-left,
    converging ≈14° left of centre at the jetty root (≈34 m). Basin water fills the lower right; strip + dark band +
    lawn (flat dark ground) fill the lower left. The water–wall contact directly below the camera is hidden under the
    kerb; the contact is visible at the jetty's foot and at the far shore.
  - **Jetty/quay crosses the whole frame** (right edge at 58 m, centre ≈40 m, joins the land on the left): top ≈-2.2…-1.5°,
    face down to ≈-4.9° → a band just below mid-height. BLUE omitted it ("beyond the basin: a wide stretch of water").
  - Open river beyond the quay visible only from ≈135 m out: a band ≈1.5° tall (-1.5° to the far-shore waterline at
    ≈-0.03°) → "thin band", streaks short.
  - Far shore (DEM rays 131–199°, evidence 20261217T224706Z-608a6713 … 20261217T224722Z-26a205dc): first land 5–10 km
    (Barreiro ≈131–143°, Coina/Seixal inlet ≈149°, Seixal/Amora/Almada east 155–199°); max terrain angle ≤0.4° above the
    camera level → "long, low, flat far shore across the whole width, no high ground" CORRECT. Cristo Rei (≈227°) and the
    bridge (≈245°) out of frame; cruise-terminal quay at the far left edge (≈133°, 96 m).
- **Coastline qualifies**: NE 1:10m coast 0.52 km from the icon (geo.py coast; NE line 0.15 km from the spot, offset —
  P-NE1: OSM coastline wraps the basin). Official one-mile clause: OSM mainland-coastline narrowest widths of the Tagus
  between Lisbon and the ocean (Overpass 20261217T224912Z-abd5fe6f, 20261217T224956Z-e782fce5): 1,606 m Torre de Belém
  (38.6917,-9.2150) ↔ Porto Brandão (38.6776,-9.2108); 1,621–1,641 m at -9.21 and Cais do Sodré ↔ Ginjal (-9.155); bridge
  tower foundations (≈986 m apart) excluded as islands/structures. At the threshold within OSM error → §5 dataset (NE
  1:10m maps the estuary as sea) decides: **coastline, no null**.
- Sky 03:06Z (USNO celnav 20261217T224632Z-982c1a86): no moon, no Venus/Saturn (below the horizon). In frame only faint
  stars: Adhara (1.5) alt 20.6 az 195.1 (upper right), Wezen (1.8) ≈24°/194°, Suhail (2.2) 6.5°/168° (in the glow).
  **Sirius alt 31.6 az 202.1 = outside** (beyond the right edge and above the top). Procyon 56°, Alphard 38.6°/153°,
  Jupiter 54°/128°, Mars 47°/118° all outside. → "no bright stars" CORRECT (P2-SKY).
  LPPT 0300Z 04002KT CAVOK 08/07, 0330Z 03004KT CAVOK (evidence 20261217T214751Z-4053af61); Open-Meteo cloud 0 % 00–06Z
  (20261217T212013Z-9ffcdb05). Clear, calm → "calm water", streaks OK.
- Corrected (public text in rulings Task 9): bottom layout (edge recedes to the left, water lower right, flat dark ground
  lower left); "pointing out across open water" → "across the water"; added the quay crossing the frame just below
  mid-height; open water beyond only a thin band with thin streaks; pontoons placed along the far side of the basin.
- Reward: draw[Q6-photo] time-yellow#4, kept. Hand 5/6.

## Hider position now
- 2026-12-15T03:07Z: Doca da Marinha, east edge of the basin, ≈38.70862, -9.12945 (0.72 km from the icon, in zone).

## Task 10 (game 05:13Z) — Strongman cast
- 03:07Z → ≈04:55Z walked back up from Doca da Marinha into Alfama (Rua de São Pedro area), waited; ≈04:55Z at Largo do
  Chafariz de Dentro (≈38.7114, -9.1280), 0.41 km from the icon (inside the zone). Push-ups 04:58–05:13Z there (public
  square; plausible). Distances short, timing ample: accepted.
- Hider position 05:13Z: Largo do Chafariz de Dentro (≈38.7114, -9.1280).

## Task 11 (game 18:26Z) — final spot and S4
- BLUE decided its final spot at 18:26Z: dead end of Beco do Forno da Galé (OSM way 104595551, end node 1206788388),
  **38.71066, -9.12969**, 0.50 km from the icon (inside), pedestrian alley ("Fim: Sem saída"), on the mapped way.
  Endgame-spot checks (public, free, ≤3 m from a mapped path, reachable inside the zone) to be done at endgame.
- Position 18:26Z: Rua da Galé at the mouth of Beco do Forno da Galé (≈38.71077, -9.12961), ≈15 m from the spot.
- **S4 (position rule)** fires 2026-12-16T06:42Z (RED within 15 km on the UX1159 final): from then on BLUE is at the
  final spot (walk <1 min), except logged station-photo trips (≈7–8 min each way to the stop).

## Task 12 (game 06:46Z → 08:00Z) — ENDGAME
- **ENDGAME STARTED 2026-12-16T07:57Z** (RED off the green-line train at the Martim Moniz platform, ≈670–680 m from the
  icon, inside the zone). BLUE's spot is final: Beco do Forno da Galé dead end, 38.71066, -9.12969, DEM 34 m (band 0–50).
  Spot VALID (public pedestrian alley, lit, no gate, on the mapped way, inside the zone).
- BLUE has been at the spot since 06:42Z (S4). Q7 (Elevation Band, asked 08:00Z, RED 23 m): expected answer YES (both 0–50).

## Q7 truth check (Matching: Elevation Band, asked 08:00Z, answered 08:02Z) — task 13 — CORRECT
- BLUE at the final spot (S4 since 06:42Z; endgame since 07:57Z): 38.71066, -9.12969. Elevation: Open-Meteo DEM 34 m
  (tools/geo.py elevation, the game's tool; evidence 20261217T232039Z-da37ab44), cross-check EU-DEM 25 m 38.5 m (opentopodata, evidence 20261217T232122Z-bfb6bd18).
  → band 0–50 by both sources (margin > 10 m to the 50 m edge).
- RED at the Praça Martim Moniz entrance: 23 m (Open-Meteo) / 24.2 m (EU-DEM) → 0–50. Same band → **YES CORRECT**.
- Reward D2K1: draw curse-cairn#1 + time-percent-10#2, kept time-percent-10#2. Hand 5/6.
- Process issue: the task-12 inbox note (dated 07:57Z, endgame start) was read by BLUE at its 07:39Z S2 wake, 18 min
  early. Effect: none (BLUE played nothing, drew nothing; its position was already fixed at the final spot by S4 since
  06:42Z, and the spot was legal before and after). No correction needed. Future inbox notes: write "read at/after <UTC>"
  and ask the GM to wake BLUE only with entries up to the wake time.

## Q8 truth check (Matching: Hospital, asked 08:03Z, answered 08:05Z) — task 14 — CORRECT
- BLUE at the final spot (Beco do Forno da Galé dead end, 38.71066, -9.12969; endgame since 07:57Z). tools/geo.py poi
  [amenity=hospital] (evidence 20261217T232748Z-5023ac3d): nearest **node 12384038202 Hospital de São José - Consultas
  Externas 0.96 km**; next Hospital da Ordem Terceira (way 426369212) 1.06 km; Hospital de São José (way 97822055) 1.10 km.
  Margin ≈100 m; position fixed → robust.
- RED at ≈38.71645, -9.13451 (Rua Fernandes da Fonseca, ≈40 m before Rua dos Cavaleiros): nearest the same node 0.27 km;
  São José way 0.36 km (query at 38.71635, -9.13425, evidence 20261217T232700Z-b266c458). Node nearer anywhere on that
  stretch. Same OSM object → **YES CORRECT** (also the same under any institution-level reading).
- Node 12384038202 exists since 2024-11-29 (v5 2026-06-10), amenity=hospital (evidence 20261217T233058Z-c4b957ae).
- Gambler's Feet cast 08:05Z from the spot (cost roll 3, odd → effect), until 13:05Z. BLUE's position unchanged.

## Q9 truth check (Radar ¼ mi, asked 08:06Z, answered 08:08Z) — task 15 — CORRECT
- RED at ≈38.71645, -9.13451 (standing since 08:03Z); BLUE at the final spot 38.71066, -9.12969. tools/geo.py circle:
  OUTSIDE, 0.77 km vs 0.40 km → **NO CORRECT** (large margin). Passenger Princess cast 08:08Z from the spot; position
  unchanged.

## Q10 truth check (Photo: Tallest Structure in Your Current Sightline, asked 08:11Z, photo ≈08:15Z, sent 08:17Z) — task 16 — CORRECTED
- BLUE at the final spot (end node of Beco do Forno da Galé, 38.71066, -9.12969), live photo (endgame). Geometry (local m,
  spot = 0,0; CML Edificado evidence 20261217T234344Z-8cb4968f; OSM 20261217T234342Z-7f2e2b06): the alley runs NNE → SSW;
  at the spot it is ≈2.4 m wide (W wall of "Beco do Forno da Galé 8-10" at x≈-0.9, E wall of "no. 5" at x≈+1.5). The
  physical alley continues ≈5.5 m beyond the mapped end node and is closed by a facade ≈2.6 m wide, (-3.1,-5.3)→(-0.6,-5.9),
  ≈5–6 m from the spot (bearing ≈195–200°). CML puts that facade in the same lot as the W side wall (8-10). OSM building
  290242539 there has building:levels=4 → "four-storey" supported.
- Apparent heights: end facade top (4 storeys ≈12.5 m) ≈62–66° up. The facades across Rua da Galé, looking back NNE
  (3 storeys, 13–15 m), are ≈30–35°. No distant structure shows through the narrow sky above. The side walls stand right
  beside the camera (≈1 m), so they cannot be framed whole and are not candidates (P2-SIGHTLINE). **Subject correct.**
- Framing (BLUE: upright 0.5x ≈81°×104°, tilt ≈35° → frame −17…+87°): the roof edge at ≈66° is in the top third (it starts at
  ≈58°), and the facade's foot (≈−17°) is at the bottom edge → OK. Width: the ≈2.6 m facade at 5–6 m spans ≈26–29° of 81°
  → **≈ middle third**, not "side to side"; the side walls fill the outer parts → corrected.
- Light/weather 08:15–08:17Z: sun ≈4° up behind low overcast. LPPT 0800Z 06004KT 1800 BR FEW001 BKN003 10/10; 0830Z 1600 BR
  FEW001 BKN003 10/10; 0900Z −RADZ (evidence 20261217T234453Z-ad4bcf1b). Open-Meteo 08Z: cloud 100 %, RH 97 %, precip 0.2 mm
  (20261217T234454Z-28f94e73). Satellite SW 0 (07–08Z mean), 30 W/m² (08–09Z) (20261217T234455Z-00bff7a8). → grey uniform
  sky, dull flat light, no shadows, damp setts: CORRECT. Facade details and no people: unverifiable but plausible (no
  imagery of the alley's interior: Mapillary 2018/2024 sequences only pass along Rua da Galé, evidence
  20261217T234548Z-9723d5c9, 20261217T234526Z-30ae2a38, 20261217T234527Z-52dd4a25, 20261217T234528Z-9b205909).
- Reward chain and Fog cast from the spot; BLUE's position unchanged.

## Q11 truth check (Matching: Museum, asked 08:40Z, answered 08:42Z) — task 17 — CORRECT
- BLUE at the final spot (38.71066, -9.12969). tools/geo.py poi [tourism=museum]: **Museu de Artes Decorativas Portuguesas
  (node 14272312070, created 2026-10-11) 170.1 m**; Museu do Fado (way 1101604733) 176.9 m to the Overpass centre
  (38.7110374, -9.1277093) / 180.7 m to the polygon centroid (way geometry evidence: OSM API way/1101604733/full fetched this
  task). Margin ≈7 m (SECRET). The nearest-vertex distance (152 m) is not the game's measure (§5: icon/centroid). Within
  BLUE's 3 m position tolerance the margin changes ≤4.6 m → robust.
- RED at the R. Remédios stop (38.71206, -9.12711): Museu do Fado 125 m; next Museu do Lactário ≈190 m → nearest = Fado.
- Different objects → **NO CORRECT**. BLUE's position unchanged.

## Q12 truth check (Matching: Library, asked 08:45Z, answered 08:47Z) — task 18 — CORRECT
- BLUE at the final spot: Biblioteca do Exército (node 13142694597) 428.7 m; Arquivo Histórico Militar 472.7 m (margin
  ≈44 m, robust). RED at the stop: Exército 192.3 m, AHM 200.9 m. Same node → **YES CORRECT**. BLUE unchanged.

## Q13 truth check (Photo: A Selfie In Front, asked 08:50Z, photo ≈08:53Z, sent 08:55Z) — task 19 — CORRECTED
- BLUE at the final spot, facing NE (towards the alley mouth); the front camera looks SSW → background = the facade closing
  the alley (the same one photographed in Q10, there in front of BLUE facing SSW), ≈5.5 m behind BLUE, ≈6 m from the phone.
  Consistent with Q10 (the background of a selfie is behind the hider). Frame top ≈+33° → ≈5.4 m up the facade at 6 m: the
  doorway and the lower edge of a first-floor window; the facade is ≈12.5 m tall and the side walls are beside the camera
  → no sky: CORRECT. Side walls converge on both sides: CORRECT.
- People at ≈0.65 m with a ≈55–60° horizontal FOV: the frame is ≈0.7 m wide there, and two people's shoulders (≈0.9 m)
  reach both lower corners → the bottom edge is their chests and no setts are visible → corrected. "winter" removed
  (season word, §6). Door: CML lot "Beco do Forno da Galé 8-10" faces the alley; a door on the end facade is plausible
  (unverifiable, accepted); its lower part is behind the people.
- Light/weather 08:53Z: overcast BKN003, BR/PRFG, drizzle starting (LPPT 0900Z −RADZ); satellite 30 W/m² mean 08–09Z →
  dim, grey, even, no shadows, damp: CORRECT. Position unchanged.

## FOUND — task 20
- RED walked the declared route from 09:17Z (no Fog). At the mouth of Beco do Forno da Galé (≈09:34:30Z) the driver had a
  clear line of sight ≈14 m down the alley to BLUE at the dead end → spotted; closed to 3 m → **FOUND 2026-12-16T09:35Z**.
- Score 2,741.5 min (raw 1,955 + 200 + 586.5).
