# Accuracy audit log

Order: care_data2.py entries first (bulk written), top to bottom, then care_data.py. Sources: general hobby references (Seriously Fish / FishBase style ranges), kept conservative.

## 2026-10-08 (8 entries; care_data2.py entries 1-8)
- african-dwarf-frog: checked, OK.
- fire-belly-newt: checked, OK.
- paddletail-newt: checked, OK (trade fish are often mixed Pachytriton species; keep wording general).
- spanish-ribbed-newt: size corrected 9 in -> 8-10 in.
- shovelnose-catfish: CORRECTED. Size 24-40 in -> 24-48+ in, minimum tank 300 -> 500 gal, family Sorubim/Pseudoplatystoma now Pimelodidae text updated. Removed wrong merged aliases: redtail catfish (separate species, new guide redtail-catfish), sun catfish (Horabagrus, much smaller), gulper catfish / merodontotus tigrinus.
- serpae-tetra, bleeding-heart-tetra, buenos-aires-tetra: checked, OK.

Other fixes found during QA:
- neon-tetra aliases: removed green neon tetra, black neon tetra (separate species, now own guides) and candy cane tetra (unclear identity).
- fancy-goldfish aliases: removed bare "koi" (koi is a separate guide; a pond fish).
- neocaridina-shrimp: removed bare alias "shrimp" (hijacked ghost shrimp and any shrimp).
- echinodorus-varieties: removed Sagittaria aliases (different genus); dwarf sagittaria now own guide.
- rainbowfish: removed "dwarf neon rainbowfish" (own guide). STILL TO REVIEW: this guide lumps many species (4 in, 30 gal) incl. threadfin, celebes, madagascar, featherfin; split later.

Next up: care_data2.py from flame-tetra onward.

## 2026-10-09 (8 entries; care_data2.py entries 9-16)
- flame-tetra, penguin-tetra, black-phantom-tetra, red-phantom-tetra, bloodfin-tetra, glofish-tetra, emperor-tetra: checked, OK.
- diamond-tetra: minimum tank 20 -> 30 gal (active 2.5 in schooling fish, group of 6+).
- synodontis-catfish: removed alias "upside down catfish" (that is S. nigriventris, now its own guide).
Next up: care_data2.py after emperor-tetra.

## 2026-10-10 (8 entries; care_data2.py entries 17-24)
- blue-tetra: removed aliases "columbian tetra"/"colombian tetra" (separate species, own guide).
- bucktooth-tetra: minimum tank 40 -> 55 gal (group of 6+, 4-5 in); size 4 -> 4-5 in.
- silver-tip-tetra: temperature 68-82 -> 70-80 F (conservative).
- hatchetfish: size 2 in -> 1-2.5 in (pygmy to silver hatchets are lumped).
- strawberry-rasbora, pygmy-rasbora: minimum tank 5 -> 10 gal for the 8+ group.
- clown-rasbora, espei-rasbora: checked, OK.
Next up: care_data2.py from giant-danio onward.

## 2026-10-11 (8 entries; care_data2.py entries 25-32)
- giant-danio: size 4 in -> 4-6 in, minimum tank 30 -> 40 gal, temperature 65-80 -> 68-78 F (active 6-in schooling fish).
- rosy-barb: size 3 -> 3-4 in, minimum tank 20 -> 30 gal (active group of 6+).
- denison-barb: size 4.5 -> 4-6 in (wild fish reach about 6 in).
- tinfoil-barb: size 12 -> 10-14 in, minimum tank 125 -> 200 gal (group of 4+ of 12-in fish), temperature 72-77 -> 72-79 F.
- leopard-danio, odessa-barb, ruby-barb, gold-barb: checked, OK.
- licorice-gourami: removed wrong aliases (thicklip sunset gourami, pygmy gourami, samurai gourami, croaking gourami); lotus-tiger: removed Nymphoides aliases (banana plant is a different plant, now its own guide).
Next up: care_data2.py from bala-shark onward.

## 2026-10-12 (8 entries; care_data2.py entries 33-40)
- bala-shark: size 12 -> 12-14 in, minimum tank 150 -> 180 gal (group of 3+ of 12-in fish).
- rainbow-shark, red-tail-black-shark, flying-fox, chinese-algae-eater, medaka, limia, julii-cory: checked, OK.
Next up: care_data2.py after julii-cory.

## 2026-10-13 (8 entries; care_data2.py entries 41-48)
- sterbai-cory, pygmy-cory, skunk-cory, albino-cory, corydoras-assorted, common-pleco, clown-pleco: checked against SeriouslyFish/Wikipedia/Tankarium/AquariumSource, all OK (common-pleco's 15 in captive-size and 125 gal tank sit correctly between sources' 75-80 gal minimum and 150 gal ideal; clown-pleco's 4 in/73-82F matches Tankarium's 3-4 in/73-82F).
- golden-nugget-pleco: sources disagree sharply (SeriouslyFish: max 180mm/~7in SL, needs 81-90F; AquariumSource: up to 10 in, 73-79F) — likely the same lumped-trade-name problem seen elsewhere in this audit (L018/L081 "gold nugget" covers more than one similar Baryancistrus/Scobinancistrus species). This entry's existing 7 in/78-86F/55 gal already sits as a defensible middle ground between the conflicting sources; left as-is rather than picking one source as ground truth.
Next up: care_data2.py from whiptail-catfish onward. (done on 2026-10-13b below)

## 2026-10-13 second pass (8 entries; care_data2.py entries 49-56)
- synodontis-catfish: pH 7.0-8.5 -> 6.5-8.5 (several common species, e.g. the upside-down type, do fine near neutral).
- yoyo-loach: minimum tank 40 -> 55 gal, group "3+" -> "5+" (active social loach; small groups cause bullying).
- whiptail-catfish, hoplo-catfish, pictus-catfish, raphael-catfish, banjo-catfish, dojo-loach: checked against general hobby references, OK.
Next up: care_data2.py from zebra-loach onward.

## 2026-10-14 (8 entries; care_data2.py entries 57-64)
- horseface-loach: minimum tank 40 -> 55 gal (8-in burrower that needs floor space).
- flame-gourami: same species as dwarf-gourami (Trichogaster lalius), so difficulty Beginner -> Intermediate and temperature 72-82 -> 74-82 F to match; added quarantine/disease tip.
- zebra-loach, hillstream-loach, botia-loach, dwarf-chain-loach, giant-gourami, opaline-gourami: checked against general hobby references, OK.
Next up: care_data2.py after flame-gourami (licorice-gourami was audited earlier; continue with the entries following it in file order that are not yet logged).

## 2026-10-15 (8 entries; care_data2.py: x-ray-tetra .. severum)
- emerald-dwarf-rasbora: scientific name corrected Danionella erythromicron -> Danio erythromicron (Danionella is a different genus); size 0.8 -> 0.8-1 in.
- severum: size 8 -> 8-10 in.
- x-ray-tetra, melon-barb, zebra-pleco, royal-pleco, paradise-fish, plakat-betta: checked against general hobby references, OK.
- Alias bug: "lagenandra meeboldii"/"lagenandra bleeding heart" were hidden inside bucephalandra-varieties (different genus); moved to the new lagenandra guide.
Next up: care_data2.py from geophagus onward (see list of unlogged slugs: python check vs this file).

## 2026-10-17 (8 entries; care_data2.py: fahaka-puffer .. red-belly-pacu)
- fahaka-puffer: lifespan 10+ -> 15-20 years (multiple sources agree captive fahakas commonly live well past 10 years with proper care).
- bichir (genus-level): minimum tank 75 -> 90 gal (AquariumSource recommends ~90 gal for one fish of the larger species in this lumped entry, e.g. P. endlicheri).
- knifefish (lumped Chitala/Notopterus/related): minimum tank 75 -> 250 gal. The entry's own size range already goes to 36 in (adult clown knifefish), and a 75 gal tank badly undersold that; added a tip calling out the adult clown knifefish by name so buyers of the small juvenile understand the real commitment.
- elephant-nose-fish: minimum tank 55 -> 75 gal (Aquariadise/ThatPetPlace both recommend 75-120 gal for a solitary territorial fish this size; split the difference conservatively rather than jump straight to the higher figure).
- silver-dollar: minimum tank 55 -> 75 gal (Tankflare's species profile gives 75 gal as the cycled minimum for a schooling group of 5+).
- red-belly-pacu: size 24 in -> 24-35 in, minimum tank 400 -> 700 gal. SeriouslyFish lists wild fish to 35 in and a ~2,550-liter (~674 US gal) footprint as the real minimum for an adult; the old 24 in/400 gal figures were a significant undersell for a fish this site already (correctly) calls "not suitable for most homes."
- mbu-puffer: checked against AquariumSource (22-30+ in, 500 gal minimum/1,000 preferred, 75-79°F, pH 7.0-8.0 ideal 7.5, ~10 yr lifespan) — site's existing 26 in/500 gal/75-82°F/7.0-8.0/10+ yr figures all sit within or match that range, no change needed.
Next up: care_data2.py from datnoid onward.

## 2026-10-16 (8 entries; care_data2.py: peacock-bass .. green-spotted-puffer)
- green-spotted-puffer: minimum tank 30 -> 55 gal, size 6 -> 6-7 in, tip now says adults need brackish to near-marine water (messy, long-lived).
- peacock-bass: size 20 in -> 12-28 in by species, tip that the biggest species need far more than 300 gal.
- tropheus: minimum tank 75 -> 100 gal, group "large" -> 8-12+ (small groups bully the weakest fish).
- firemouth-cichlid: size 6 -> 5-6 in. multies-shell-dweller: size 2 -> 1-2 in (shells are the colony unit).
- blood-parrot-cichlid, uaru, german-gold-ram, apistogramma (genus-level), electric-blue-jack-dempsey: checked against general hobby references, OK.
Next up: care_data2.py after electric-blue-jack-dempsey (67 entries unlogged by slug; see check script in README).

## 2026-10-17b (8 entries; care_data2.py: datnoid .. ramshorn-snail)
- datnoid: size 18 -> 16-20 in; added note that it passes a foot quickly and needs a 6-ft tank.
- gar: noted that "hujeta gar"/"freshwater barracuda" aliases are pike characins (smaller than true gar) and that alligator gar reach 6 ft+ (pond-only; CA status to confirm).
- pencilfish: size 2 -> 1.5-2.5 in (species vary), minimum tank 10 -> 15 gal for a group of 6+ (SeriouslyFish-type bases are ~14 gal).
- assassin-snail: added that it sometimes eats nerites and breeds slowly.
- ramshorn-snail: size 0.5 -> 0.5-1 in (red/giant forms).
- dwarf-puffer-specialty: note now warns that fugu-type puffers may need brackish water as adults and Congo/Amazon puffers reach 5-6 in.
- arowana-other, killifish: checked against general hobby references, OK.
Next up: care_data2.py from trapdoor-snail onward (python check vs this file).

## 2026-10-18 (8 entries; care_data2.py: rabbit-snail .. clam-freshwater)
NOTE: WebFetch was blocked today (permission prompts unanswered) and WebSearch returns only titles/links, so these checks are from general hobby knowledge, not re-verified against a fetched page.
- rabbit-snail: size 3 -> 3-4 in, minimum tank 10 -> 15 gal (large snails, heavy bioload for a colony).
- inca-snail, bamboo-shrimp, neocaridina-color-shrimp: checked against general hobby ranges, OK.
- crayfish: FLAG for Roger. Live crayfish are heavily restricted in California; the guide should probably be removed unless Pet Zone has confirmed legal stock. Not changed.
- freshwater-crab: FLAG. Lumps small Geosesarma with large Cardisoma land crabs (4+ in); CA status unclear. Not changed.
- hermit-crab-freshwater: marine species (Clibanarius) kept as an honest "not freshwater" warning guide; OK.
- clam-freshwater: FLAG. Corbicula is a widely regulated invasive clam in many US states; confirm California status. Not changed.
Next up: care_data2.py from bacopa-caroliniana onward.

## 2026-10-19 (8 entries; care_data2.py: ludwigia-red .. hornwort)
NOTE: no fetched sources today (WebSearch returns titles only); checks are from general hobby/plant references.
- pogostemon-helferi: removed "pogostemon stellata octopus"/"pogostemon octopus" aliases (Octopus is a stellatus form); moved to pogostemon-stellatus.
- hygrophila: removed nomaphila stricta/siamensis/variegatus aliases; moved to the nomaphila guide.
- ludwigia-red, alternanthera-reineckii, staurogyne-repens, dwarf-baby-tears, micro-sword, hornwort: ranges, family and size checked, OK. (dwarf-baby-tears CO2 "Required" is the conservative call.)
Next up: care_data2.py from water-lettuce onward (CA noxious-weed flags for water-lettuce, parrots-feather, anacharis-egeria remain open for Roger).

## 2026-10-20 (8 entries; care_data2.py: water-lettuce .. cryptocoryne-parva)
NOTE: WebFetch blocked again (permission prompt unanswered); checks from general hobby/plant knowledge, not re-verified against fetched pages.
- water-lettuce: values OK; FLAG for Roger again: Pistia stratiotes is regulated as a noxious weed in California, so confirm Pet Zone may sell it before keeping the guide.
- salvinia: removed misfit aliases "water mimosa" / "sensitive plant floater" (a different plant, Neptunia). Dwarf-vs-giant salvinia note kept.
- red-root-floater: checked, OK.
- christmas-moss: origin "Southeast Asia" -> "Tropical regions (often sold as an Asian moss)"; the species is not strictly Asian.
- marimo-moss-ball, java-fern-varieties, bolbitis: checked, OK (bolbitis can pass 14 in in good conditions).
- cryptocoryne-parva: BUG FIXED. It lumped about 30 crypt names, including large species (usteriana, spiralis, retrospiralis, undulata) and wendtii forms, under a 2-4 in foreground crypt. Now only parva/pygmaea/lucens; wendtii forms moved to cryptocoryne-wendtii; other species moved to the new cryptocoryne-varieties guide (4-24 in, by species). Also removed "cryptocoryne undulata" from the lutea guide (different species).
Next up: care_data2.py from anubias-varieties onward.

## 2026-10-21 (8 entries; care_data2.py: anubias-varieties .. ammannia)
NOTE: WebSearch returns titles only and WebFetch is not usable unattended, so checks are from general hobby/plant knowledge.
- echinodorus-varieties: removed helanthium/tenellus/pygmy chain sword aliases (3-4 in foreground plant, has its own guide).
- rotala-varieties: moved "rotala bonsai" alias to ammannia (Ammannia sp. Bonsai).
- aponogeton: description and tips now warn that Madagascar lace is advanced (soft, clean, cooler water) while crispus/ulvaceus are easy.
- anubias-varieties, vallisneria-varieties, marsilea, hydrocotyle, ammannia: ranges checked, OK. Note: floating marsh pennywort (H. ranunculoides) is a CA-regulated weed and is not aliased.
Next up: care_data2.py from eleocharis onward.

## 2026-10-22 (8 entries; care_data2.py: eleocharis .. amazon-frogbit-floaters region, first 8 = eleocharis .. bucephalandra-varieties)
NOTE: no fetched sources (WebFetch blocked, search titles only); checks from general hobby/plant knowledge.
- bucephalandra-varieties: BUG FIXED, removed "barclaya"/"barclaya longifolia" aliases (they hijacked the Barclaya guide, a different plant). Test added.
- whiptail-catfish: removed "royal farlowella catfish" alias (Sturisoma is larger, now its own guide).
- parrots-feather: removed "foxtail" and "watermilfoil" aliases (ambiguous with hornwort / invasive spicatum). CA weed status of Myriophyllum aquaticum still open for Roger.
- eleocharis: removed "eleocharis vivipara" alias (grows much taller than the 2-8 in range).
- lotus-tiger: removed "dwarf lily" alias (own dwarf water lily guide); height 8-20 in -> 10-24 in.
- najas-guppy-grass, limnophila, mayaca, pothos-emersed: ranges checked, OK.
Next up: care_data2.py from anacharis-egeria onward.

## 2026-10-23 (8 entries; care_data2.py: anacharis-egeria .. tissue-culture-plant, then care_data3.py first 5)
NOTE: no fetched care sources (WebFetch only reached the Pet Zone sitemap); checks from general hobby knowledge. care_data2.py is now fully audited once.
- amazon-frogbit-floaters: BUG FIXED, removed aliases "ranalisma rostratum" (new own guide), "rorippa aquatica" (lake cress guide) and "penthorum sedoides" (not a floater).
- anacharis-egeria: ranges OK. FLAG for Roger: Egeria densa is a California-regulated noxious weed (like water lettuce); same decision as before applies.
- tissue-culture-plant: OK.
- green-neon-tetra: removed claim of a red area on the body (Paracheirodon simulans has none); text now says no red.
- black-neon-tetra, redtail-catfish, ghost-shrimp, emerald-catfish: checked, OK.
- gar: removed "spotted pike characin false gar" alias (a Boulengerella, now pike-characin).
Next up: care_data3.py from dwarf-neon-rainbowfish onward.

## 2026-10-24 (8 entries; care_data3.py: dwarf-neon-rainbowfish .. columbian-tetra)
NOTE: no fetched care sources (WebFetch only reached Pet Zone sitemap page 1); checks from general hobby knowledge.
- sparkling-gourami: BUG FIXED, removed "croaking gourami" alias (it hijacked the separate Trichopsis vittata guide, croaking-gourami).
- dwarf-neon-rainbowfish: minimum tank 20 -> 30 gal (active 3 in schooling rainbowfish need length).
- pearl-danio: size 2.5 in -> 2.5-3 in.
- blue-acara, keyhole-cichlid, red-eye-tetra, checker-barb, columbian-tetra: ranges checked, OK.
Next up: care_data3.py from rosy-tetra onward.

## 2026-10-25 (8 entries; care_data3.py: rosy-tetra .. bumblebee-catfish)
NOTE: no fetched care sources (WebFetch blocked/unanswered); checks from general hobby knowledge.
- rosy-tetra: BUG FIXED, scientific name was H. bentosi (that is the Ornate tetra, own guide); now H. rosaceus, bentosi alias removed.
- glowlight-danio: temp 72-79 -> 68-78, pH 6.5-7.5 -> 6.0-7.5 (cooler-water danio).
- glass-catfish: removed "kryptopterus bicirrhis" alias (a larger, different species).
- upside-down-catfish: temp upper 79 -> 82.
- bumblebee-catfish: lifespan 8-12 -> 8-10 years.
- ruby-tetra, gold-tetra, five-banded-barb: ranges checked, OK.
Next up: care_data3.py from sailfin-pleco onward.

## 2026-10-26 (8 entries; care_data3.py: sailfin-pleco .. midas-cichlid)
NOTE: no fetched care sources (WebFetch to petzonesd/other sites needs approval in this run); checks from general hobby knowledge.
- sailfin-pleco: minimum tank 125 -> 150 gal (16-20 in adult).
- kissing-gourami: minimum tank 55 -> 75 gal (adults reach 8-12 in).
- midas-cichlid: minimum tank 125 -> 150 gal, tip text updated.
- rubber-lip-pleco, chocolate-gourami, peppered-cory, iridescent-shark, jewel-cichlid: ranges checked, OK.
Next up: care_data3.py from frontosa-cichlid onward (data.json is 395 KB, close to the 400 KB limit: slim fields before adding many more).

## 2026-10-27 (8 entries; care_data3.py: peacock-cichlid .. exclamation-point-rasbora)
NOTE: no fetched care sources (WebSearch returns titles only); checks from general hobby knowledge.
- moonlight-gourami: temp 77-84 -> 75-82 (84 F is too warm for a long-term range).
- julidochromis: size 3-4 -> 3-6 in and a tip that J. regani/marlieri get bigger and want 55+ gal.
- frontosa-cichlid: tip now says 125 gal for one or two fish, 180+ for a group.
- peacock-cichlid, daffodil-cichlid, malaysian-trumpet-snail, rope-fish, exclamation-point-rasbora: ranges checked, OK.
- Stale aliases removed from care_data2: "golden wonder killifish" (clown-killifish), "american flag fish" (hijacked florida-flagfish), "madagascar rainbowfish" (turquoise-rainbowfish); the first and last now have their own guides.
Next up: care_data3.py from thick-lipped-gourami onward (then the tail batch).

## 2026-10-28 (8 entries; care_data3.py: thick-lipped-gourami .. threadfin-acara)
NOTE: no fetched care sources (WebFetch needs approval, WebSearch returns titles only); checks from general hobby knowledge.
- red-terror: scientific name Amphilophus festae -> Mesoheros festae (current genus); old name stays as an alias.
- thick-lipped-gourami, frogmouth-catfish, six-barred-distichodus, pike-cichlid (genus-level, ranges are broad on purpose), panda-garra, snowball-pleco, threadfin-acara: ranges checked, OK.
- Bug caught while adding: tire track eel is Mastacembelus favus (fire eel is M. erythrotaenia); new guide uses favus.
Next up: care_data3.py from the entry after threadfin-acara (the tail batches).

## 2026-10-29 (8 entries; care_data3.py: green-phantom-pleco .. cryptocoryne-balansae)
NOTE: no fetched care sources (WebFetch needs approval, WebSearch returns titles only); checks from general hobby knowledge.
- green-phantom-pleco: origin "Brazil, Amazon basin" was doubtful (L200 comes from the Orinoco region) -> "Northern South America (sold under trade code L200)"; size 5-7 -> 6-8 in.
- head-and-tail-light-tetra, glowlight-rasbora, salt-and-pepper-cory, vampire-shrimp, dwarf-sagittaria, water-sprite, cryptocoryne-balansae: ranges checked, OK.
Next up: care_data3.py from rotala-wallichii onward.

## 2026-10-30 (8 entries; care_data3.py: rotala-wallichii .. banana-plant)
NOTE: no fetched care sources (WebSearch returns titles only); checks from general hobby knowledge.
- rotala-wallichii, ludwigia-arcuata, bacopa-monnieri, subwassertang, duckweed, crinum, cryptocoryne-lutea, banana-plant: ranges, origin and scientific names checked, OK; no changes.
Next up: care_data3.py from the entry after banana-plant (glossostigma onward).

## 2026-10-31 (8 entries; care_data3.py: glossostigma .. salvini-cichlid)
NOTE: no fetched care sources (WebSearch/WebFetch need approval); checks from general hobby knowledge.
- hemigraphis-exotica (purple waffle): tips now say it is often best with tops above the waterline; fully submerged plants decline over time.
- salvini-cichlid: size 6-7 -> 6-8 in (males reach about 8 in).
- glossostigma, lobelia-cardinalis, proserpinaca-palustris, cardamine-lyrata, lake-cress, clasping-leaf-pondweed, blyxa-japonica: ranges, origin and scientific names checked, OK.
Next up: care_data3.py from peacock-eel onward.

## 2026-11-01 (8 entries; care_data3.py: peacock-eel .. tonina-fluviatilis)
NOTE: no fetched care sources (WebFetch/WebSearch need approval); checks from general hobby knowledge.
- cyperus-helferi: height 8-16 -> 8-20 in (upper end matters for tank-height planning).
- peacock-eel, half-banded-spiny-eel, normans-lampeye, taiwan-moss, flame-moss, fissidens-moss, tonina-fluviatilis: ranges, origin and scientific names checked, OK.
- Match fix: removed "gardneri killifish" from the generic killifish guide now that Gardner's killifish has its own guide.
Next up: care_data3.py from the entry after tonina-fluviatilis (utricularia onward).

## 2026-11-02 (8 entries; care_data3.py: nomaphila .. mosquito-rasbora)
NOTE: no fetched care sources (WebFetch needs approval; search returns titles only); checks from general hobby knowledge.
- nomaphila, golden-creeping-jenny, utricularia-graminifolia, pogostemon-erectus, weeping-moss, hygrophila-pinnatifida, glowlight-tetra, mosquito-rasbora: ranges, origin and scientific names checked, OK; no changes.
- Match fix: "riccia"/"riccia fluitans" removed from the Christmas moss aliases (different plant); Riccia now has its own guide.
Next up: care_data3.py from scissortail-rasbora onward.

## 2026-11-03 (8 entries; care_data3.py: scissortail-rasbora .. threadfin-rainbowfish)
NOTE: no fetched care sources (WebFetch needs approval; search returns titles only); checks from general hobby knowledge.
- scissortail-rasbora: min tank 30 -> 40 gal (6 in, very active schooler wants a long tank).
- kenyi-cichlid: min tank 55 -> 75 gal (aggressive harem needs more room to spread aggression).
- weather-loach: size 8-10 -> 8-12 in. Note for Roger: Misgurnus anguillicaudatus is restricted in some US states; Roger confirmed (2026-11-03) it is fine in California.
- red-zebra-cichlid, demasoni-cichlid, twig-catfish, croaking-gourami, threadfin-rainbowfish: ranges, origin and scientific names checked, OK.
Next up: care_data3.py from the entry after threadfin-rainbowfish (red-rainbowfish onward).

## 2026-11-04 (8 entries; care_data3.py: red-rainbowfish .. black-ghost-knifefish)
NOTE: no fetched care sources (WebSearch returns titles only); checks from general hobby knowledge.
- red-rainbowfish: min tank 40 -> 55 gal (6 in, very active schooler wants a 4 ft tank).
- black-ghost-knifefish: min tank 100 -> 125 gal (adult approaches 20 in).
- sulawesi-cardinal-shrimp, mini-pellia, ranunculus-inundatus, red-eye-puffer, clown-killifish, african-banded-barb: ranges, origin and scientific names checked, OK.
Next up: care_data3.py from auratus-cichlid onward.

## 2026-11-06 (8 entries; care_data3.py: auratus-cichlid .. bandit-cory)
NOTE: no fetched care sources (WebSearch returns titles only); checks from general hobby knowledge.
- bandit-cory: size 2.25 -> 2.25-2.5 in (adults of C. metae reach about 2.5 in).
- lagenandra: height 8-16 -> 8-20 in (emersed plants run taller; matters for tank-height planning).
- auratus-cichlid, johanni-cichlid, acei-cichlid, electric-blue-hap, snakeskin-gourami, dwarf-water-lily: ranges, origin and scientific names checked, OK.
Next up: care_data3.py from the entry after bandit-cory onward.

## 2026-11-06 (second pass; 8 entries; care_data3.py: black-ruby-barb .. stargrass)
NOTE: no fetched care sources (WebFetch needs approval; search returns titles only); checks from general hobby knowledge.
- black-ruby-barb, cobalt-blue-zebra, lemon-cichlid, brichardi-cichlid, celebes-rainbowfish, turquoise-rainbowfish, giraffe-cichlid, stargrass: ranges, origin and scientific names checked, OK; no changes.
- Duplicate-species scan (same scientific name, two guides): ruby-barb/black-ruby-barb (both Pethia nigrofasciata), chili-rasbora/mosquito-rasbora (Boraras brigittae), pearl-weed/giant-baby-tears (M. umbrosum), anacharis/anacharis-egeria, java-fern/java-fern-varieties, micro-sword/lilaeopsis-brasiliensis. Not merged unattended (URLs already indexed); consider merging with redirects.
- Process: my first draft added "poropanchax-normani" but normans-lampeye already existed; removed before commit. Check names AND "lampeye"-style common words before adding.
Next up: care_data3.py from the entry after stargrass.

## 2026-11-07 (8 entries; care_data3.py: pogostemon-stellatus .. rainbow-krib)
NOTE: no fetched care sources (WebFetch needs approval; search returns titles only); checks from general hobby knowledge.
- wrestling-halfbeak: size 2.2 -> 2.5-3 in (females reach about 3 in); min tank 10 -> 15 gal (surface group).
- glass-knifefish: size 7 -> 8-12 in (Eigenmannia virescens passes a foot); min tank 55 -> 75 gal; temp 75-86 -> 73-82 F; pH 6.7-7.4 widened to 6.0-7.5 (narrow range was too tight to print on a label).
- blehers-rainbowfish: size 4.5 -> 5 in (males run bigger than listed).
- rainbow-krib: size 3 -> 3-4 in (males approach 4 in).
- pogostemon-stellatus, kerri-danio, variatus-platy, african-butterfly-cichlid: ranges, origin and scientific names checked, OK.
- Cleanup: removed stale care/poropanchax-normani page (duplicate of normans-lampeye, never in sitemap).
- Dropped a draft "Madagascar lace plant" guide: the existing aponogeton guide already carries "madagascar lace"/"lace plant" aliases.
Next up: care_data3.py from the entry after rainbow-krib.

## 2026-11-08 (8 entries; care_data3.py: spotted-danio .. scarlet-badis)
NOTE: no fetched care sources (WebFetch needs approval; search returns titles only); checks from general hobby knowledge.
- spotted-danio, ornate-tetra, black-shark, powder-blue-socolofi, sunshine-pleco, kitty-tetra, spotback-loach, scarlet-badis: ranges, origin and scientific names checked, OK; no changes.
- Alias fix: "kubotai rasbora" / "green kubotai rasbora" removed from harlequin-rasbora (Microdevario kubotai is a different species, now its own guide).
Next up: care_data3.py from the entry after scarlet-badis.

## 2026-11-09 (8 entries; care_data3.py: african-butterflyfish .. dawn-tetra)
NOTE: no fetched care sources (WebFetch needs approval unattended; search returns titles only); checks from general hobby knowledge.
- banded-archerfish: size 6-10 -> 8-12 in (adults of T. jaculatrix approach a foot); min tank 100 -> 125 gal.
- african-butterflyfish, skunk-loach, mexican-tetra, blue-dolphin-cichlid, bumblebee-goby, orange-chromide, dawn-tetra: ranges, origin and scientific names checked, OK; brackish notes already present.
Next up: care_data3.py from the entry after dawn-tetra.

## 2026-11-10 (8 entries; care_data3.py: brilliant-rasbora .. golden-dwarf-cichlid)
NOTE: no fetched care sources (WebFetch needs approval unattended); checks from general hobby knowledge.
- peacock-gudgeon: temp 68-79 -> 72-79 F (68 F is below the range hobby sources use for this tropical New Guinea fish).
- brilliant-rasbora, forktail-blue-eye, cyprichromis, pearl-weed, persicaria, sheepshead-acara, golden-dwarf-cichlid: ranges, origin and scientific names checked, OK; no changes.
- silver-dollar: removed the alias "red hook silver dollar fish" -- the redhook silver dollar is Myloplus rubripinnis, which reaches 10-14 in and needs 150+ gal, so it now has its own guide (redhook-myleus) instead of being labelled with the 6 in Metynnis guide.
Next up: care_data3.py from the entry after golden-dwarf-cichlid.

## 2026-11-11 (8 entries; care_data3.py: black-belt-cichlid .. cryptocoryne-varieties)
NOTE: no fetched care sources (WebFetch needs approval unattended); checks from general hobby knowledge.
- black-belt-cichlid: size 10-14 -> 12-16 in (adults reach about 16 in); min tank 125 -> 180 gal.
- calvus-cichlid, cuckoo-catfish, florida-flagfish, lilaeopsis-brasiliensis, cryptocoryne-pontederiifolia, water-hedge, cryptocoryne-varieties: ranges, origin and scientific names checked, OK.
- glofish-tetra: text said "selectively bred"; GloFish are genetically modified (fluorescent-protein gene). Corrected wording and added a California check note (see log for Roger).
- Alias moves: "congo puffer"/"tetraodon miurus" out of specialty puffers into the new congo-puffer guide; "tiger botia" out of botia-loach (adults 8+ in) into new tiger-botia guide.
Next up: care_data3.py from the entry after cryptocoryne-varieties (continue in file order).


## 2026-11-12 (8 entries; care_data3.py: mexican-oak-leaf .. hedyotis-salzmannii)
NOTE: no fetched care sources (WebFetch needs approval unattended); checks from general hobby knowledge.
- mexican-oak-leaf, willow-moss, orchid-plant-barclaya, selaginella-wallichii, ranalisma-rostratum, littorella-uniflora, myriophyllum-mattogrossense, hedyotis-salzmannii: heights, temperature and pH ranges, scientific names checked, OK; no changes.
Next up: care_data3.py from the entry after hedyotis-salzmannii (continue in file order).

## 2026-11-13 (8 entries; care_data3.py: eriocaulon-cinereum .. cobalt-afra-cichlid)
NOTE: no fetched care sources (WebFetch needs approval unattended); checks from general hobby knowledge.
- lionhead-cichlid: "lacks a normal swim bladder" -> "has a reduced swim bladder" (more accurate).
- eriocaulon-cinereum, bladder-snail, fathead-minnow, sailfin-tetra, splash-tetra, goby-cichlid, cobalt-afra-cichlid: ranges, origin and scientific names checked, OK; no changes.
Next up: care_data3.py from the entry after cobalt-afra-cichlid (continue in file order).

## 2026-11-14 (8 entries; care_data3.py: kadango-red-fin .. red-empress-cichlid)
NOTE: no fetched care sources (WebFetch needs approval unattended); checks from general hobby knowledge.
- african-lungfish: size 12-30 -> 18-36 in (P. annectens reaches about 3 ft); min tank 125 -> 180 gal.
- kadango-red-fin: min tank 55 -> 75 gal (a group with one male needs room; males squabble).
- emerald-cichlid, vesuvius-sword, jaguar-cichlid, african-tigerfish, indian-glassfish, red-empress-cichlid: ranges, origin and scientific names checked, OK; no changes.
Next up: care_data3.py from the entry after red-empress-cichlid (continue in file order).

## 2026-11-15 (8 entries; care_data3.py: ocellatus-shell-dweller .. african-brown-knifefish)
NOTE: no fetched care sources (WebFetch needs approval unattended); checks from general hobby knowledge.
- african-brown-knifefish: size 8-9 -> 10-12 in (adults reach about a foot); min tank 55 -> 75 gal.
- ocellatus-shell-dweller: size 2-2.5 -> 2-3 in (males reach about 3 in).
- egyptian-mouthbrooder, iodotropheus-rusty, scrapermouth-mbuna, ticto-barb, banded-gourami, red-line-rasbora: ranges, origin and scientific names checked, OK; no changes.
Next up: care_data3.py from the entry after african-brown-knifefish (continue in file order).

## 2026-11-16 (8 entries; care_data3.py: chinese-high-fin-banded-shark .. arulius-barb)
NOTE: no fetched care sources (WebFetch needs approval unattended); checks from general hobby knowledge.
- chinese-high-fin-banded-shark: min tank 125 -> 250 gal (a 2-3 ft fish).
- blue-gularis: size 4-5 -> 5-6 in (males reach about 6 in); min tank 20 -> 30 gal.
- cape-lopez-lyretail, nicaragua-cichlid, leopard-bush-fish, amazon-leaf-fish, adolfos-cory, arulius-barb: ranges, origin and scientific names checked, OK; no changes.
Next up: care_data3.py from the entry after arulius-barb (continue in file order).

## 2026-11-17 (8 entries; care_data3.py: peaceful-betta .. orange-fin-loach)
NOTE: no fetched care sources (WebFetch needs approval unattended); checks from general hobby knowledge.
- striped-headstander: size 6 -> 6-7 in (adults reach about 7 in).
- peaceful-betta, golden-wonder-killifish, malawi-eye-biter, least-killifish, madagascar-rainbowfish, elongatus-mbuna, orange-fin-loach: ranges, origin and scientific names checked, OK; no changes.
Next up: care_data3.py from the entry after orange-fin-loach (continue in file order: giant-baby-tears ...).

## 2026-11-18 (8 entries; care_data3.py: giant-baby-tears .. mayan-cichlid)
NOTE: no fetched care sources (WebFetch needs approval unattended); checks from general hobby knowledge.
- tire-track-eel: size 20-30 -> 24-36 in (large adults exceed 30 in); min tank 150 -> 180 gal.
- mayan-cichlid: size 10-12 -> 10-14 in; min tank 75 -> 125 gal (big, aggressive adult).
- giant-baby-tears, spotted-blue-eye, spanner-barb, cumings-barb, jellybean-tetra, emerald-betta: ranges, origin and scientific names checked, OK; no changes.
Next up: care_data3.py from the entry after mayan-cichlid (continue in file order).

## 2026-11-19 (8 entries; care_data3.py: banded-rainbowfish .. electra-hap)
NOTE: no fetched care sources (WebFetch blocked unattended); checks from general hobby knowledge.
- banded-rainbowfish: size 4-5 -> 5-6 in; min tank 55 -> 75 gal (active, grows to about 6 in).
- blue-badis: size 2 -> 2-2.5 in. amazon-puffer: size 3-3.5 -> 3.5-4 in. wolf-cichlid: size 24-28 -> 24-30 in. flier-cichlid: 5-6 -> 5-7 in. electra-hap: 6-7 -> 6-8 in.
- t-bar-cichlid, tropheops-red-cheek: ranges, scientific names checked, OK.
- FLAG: existing guide brilliant-rasbora is filed under Rasbora borapetensis (2-2.5 in). In the hobby "brilliant rasbora" most often means R. einthovenii (about 4 in) while borapetensis is the blackline/red-tail rasbora. Left as is (Roger/staff to confirm which fish Pet Zone sells).
Next up: care_data3.py from the entry after electra-hap.

## 2026-11-20 (8 entries; care_data3.py: featherfin-cichlid .. telmatochromis)
NOTE: no fetched care sources (WebFetch blocked unattended); checks from general hobby knowledge.
- featherfin-cichlid, checkerboard-cichlid, nothobranchius-killifish, sagittaria-platyphylla, queen-arabesque-pleco, blue-neon-cichlid, xenotilapia, telmatochromis: ranges, origin and scientific names checked, OK; no changes.
Next up: care_data3.py from the entry after telmatochromis.

## 2026-11-21 (8 entries; care_data3.py: banded-jewel-cichlid .. four-eyed-fish)
NOTE: no fetched care sources (WebFetch blocked unattended); checks from general hobby knowledge.
- banded-jewel-cichlid: min tank 75 -> 100 gal (10-12 in, aggressive pair). trimac-cichlid: 100 -> 125 gal. green-chromide: 75 -> 100 gal (brackish, ~12 in). four-eyed-fish: 100 -> 125 gal (up to ~12 in, needs wide surface area).
- flag-tetra, cryptocoryne-nevillii, malayan-combtail, porthole-catfish: ranges, scientific names checked, OK; no changes.
Next up: care_data3.py from the entry after four-eyed-fish (violet-goby).

## 2026-11-22 (8 entries; care_data3.py: violet-goby .. anubias-gracilis)
NOTE: no fetched care sources (WebFetch blocked unattended); checks from general hobby knowledge.
- violet-goby: size 12-20 -> 12-24 in (wild adults reach about 2 ft). parotocinclus-jumbo: size 2 -> 2-2.5 in; min tank 10 -> 20 gal (group of 4+).
- burtons-mouthbrooder, kyathit-danio, cryptocoryne-affinis, cryptocoryne-beckettii, nitella: ranges, origin and scientific names checked, OK.
- anubias-gracilis: OK; leaf height range (8-12 in) could run higher in some tanks, left as is.
Next up: care_data3.py from the entry after anubias-gracilis (emerald-eye-rasbora).

## 2026-11-23 (8 entries; care_data3.py: emerald-eye-rasbora .. gardners-killifish)
NOTE: no fetched care sources (WebFetch blocked unattended); checks from general hobby knowledge.
- brown-ghost-knifefish: size 10-14 -> 12-16 in; min tank 75 -> 100 gal (long, nocturnal, adults often exceed 14 in). five-bar-cichlid: size 5-6 -> 5-6.5 in; min tank 55 -> 75 gal (aggressive, territorial pair).
- emerald-eye-rasbora, dwarf-cory, elegant-cory, blue-panchax, red-nose-shrimp, gardners-killifish: ranges, scientific names checked, OK; no changes.
- raphael-catfish: removed "spotted raphael" alias (spotted raphael is Agamyxis pectinifrons, now its own guide).
Next up: care_data3.py from the entry after gardners-killifish (glass-bloodfin-tetra).

## 2026-11-24 (8 entries; care_data3.py: glass-bloodfin-tetra .. purple-spotted-gudgeon)
NOTE: no fetched care sources (WebFetch blocked unattended); checks from general hobby knowledge.
- hognose-brochis: size 3.5-4 -> 3.5-4.5 in; min tank 30 -> 40 gal (group of 5+). bengal-danio: 30 -> 40 gal. knife-livebearer: 20 -> 30 gal. flying-barb: 20 -> 30 gal (very active school).
- glass-bloodfin-tetra, coral-red-pencilfish, spotted-headstander, purple-spotted-gudgeon: ranges, scientific names checked, OK.
- FLAG: flying-barb adult size (3.5-4 in) unverified; some sources say about 3 in. Left as is.
Next up: care_data3.py from the entry after purple-spotted-gudgeon (ornate-rainbowfish).

## 2026-11-25 (8 entries; care_data3.py: ornate-rainbowfish .. barbatus-cory)
NOTE: no fetched care sources (WebFetch blocked unattended); checks from general hobby knowledge.
- chameleon-cichlid: min tank 55 -> 75 gal (digging, territorial pair). paraguay-eartheater: size 6-8 -> 7-9 in; min tank 55 -> 75 gal. cupid-cichlid: size 5-6 -> 4-5 in. barbatus-cory: size 3.5-4 -> 3.5-4.5 in; min tank 20 -> 30 gal (group of 6+, cool and oxygenated).
- ornate-rainbowfish, red-eyed-characin, one-striped-african-characin, makobe-island-cichlid: ranges, origin and scientific names checked, OK.
Next up: care_data3.py from the entry after barbatus-cory (marble-goby).

## 2026-11-26 (8 entries; care_data3.py: marble-goby .. playfairs-panchax)
NOTE: no fetched care sources (WebFetch blocked unattended); checks from general hobby knowledge.
- spined-loach: size 3-4 -> 3-5 in. metallic-livebearer: size 2.5-3 -> 2-3.5 in (females larger). blackfin-goodea: size 4-5 -> 4-6 in; min tank 40 -> 55 gal. celebes-halfbeak: size 3-4 -> 3-4.5 in; min tank 20 -> 30 gal (long tank).
- marble-goby, one-spot-livebearer, golden-skiffia, playfairs-panchax: ranges, scientific names checked, OK.
Next up: care_data3.py from the entry after playfairs-panchax (knight-goby).

## 2026-11-27 (8 entries; care_data3.py: knight-goby .. bowfin)
NOTE: no fetched care sources (WebFetch blocked unattended); checks from general hobby knowledge.
- slender-lamprologus: size 5-6 -> 5-7 in; min tank 55 -> 75 gal. rostratus-cichlid: size 10-12 -> 10-14 in; min tank 125 -> 180 gal (very large sand-sifter). trewavasae-petrochromis: size 7-9 -> 8-10 in; min tank 125 -> 180 gal; removed bare genus alias "petrochromis" (would hijack other Petrochromis species). pike-livebearer: min tank 55 -> 75 gal (females reach 8 in).
- knight-goby, spotfin-goby-cichlid, mosquitofish, bowfin: ranges and scientific names checked, OK.
- FLAG for Roger: California legality of bowfin (Amia calva) and pike livebearer (Belonesox belizanus) is unverified; check CDFW restricted list (Title 14 CCR 671) and remove if listed.
Next up: care_data3.py from tambaqui.

## 2026-11-28 (8 entries; care_data3.py: tambaqui .. jaguar-catfish)
NOTE: no fetched care sources (WebSearch returns links only, WebFetch blocked unattended); checks from general hobby knowledge.
- green-sunfish: min tank 55 -> 75 gal (aggressive, big mouth). bluegill: min tank 75 -> 100 gal (grows to 8-10+ in, group). climbing-perch: min tank 55 -> 75 gal (6-9 in, escape artist). bronze-featherback: size 12-20 -> 12-24 in; min tank 150 -> 180 gal.
- tambaqui, electric-catfish, river-stingray, jaguar-catfish: ranges and scientific names checked, OK.
- FLAG for Roger (CA legality unverified, check CDFW Title 14 CCR 671 restricted list): bluegill and green sunfish (sportfish rules on live possession), electric catfish, climbing perch, bowfin, pike livebearer. Not removed automatically.
Next up: care_data3.py from blue-phantom-pleco.

## 2026-11-29 (8 entries; care_data3.py: blue-phantom-pleco .. blunthead-cichlid)
NOTE: no fetched care sources (WebFetch blocked unattended); checks from general hobby knowledge.
- cairns-rainbowfish: size 4-4.5 -> 4-5 in; min tank 40 -> 55 gal (active school wants a long tank).
- blue-phantom-pleco, false-rummynose-tetra, bluefin-killifish, schomburgks-leaffish, rachows-pyrrhulina, rhamphochromis, blunthead-cichlid: ranges and scientific names checked, OK.
Next up: care_data3.py from the entry after blunthead-cichlid (debauwi-catfish).

## 2026-11-30 (8 entries; care_data3.py: debauwi-catfish .. silver-hemiodus)
NOTE: no fetched care sources (WebFetch blocked unattended); checks from general hobby knowledge.
- debauwi-catfish: min tank 30 -> 40 gal (active school). porthole-rasbora: size 4-5 -> 4-6 in; min tank 30 -> 55 gal (long tank, group of 8+); text now says four feet long. guntea-loach: temp 68-79 -> 72-79 F. galaxy-pleco: size 5-6 -> 6-8 in; min tank 55 -> 75 gal (territorial, big for an L-number). silver-hemiodus: size 6-7 -> 6-8 in.
- vietnamese-cardinal-minnow, blue-axelrodi-rasbora, rhinogobius: ranges and scientific names checked, OK.
Next up: care_data3.py from borneo-sucker-loach.

## 2026-12-01 (8 entries; care_data3.py: borneo-sucker-loach .. banded-knifefish)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- aspidoras: min tank 15 -> 20 gal (group of 6+). callochromis: size 4-6 -> 4-7 in; min tank 55 -> 75 gal. bigmouth-cichlid: min tank 150 -> 180 gal (14 in, rock-heavy). simochromis: size 6 -> 6-8 in. banded-knifefish: min tank 125 -> 180 gal (up to 24 in).
- borneo-sucker-loach, thai-micro-crab, chalinochromis: ranges and scientific names checked, OK.
Next up: care_data3.py from the entry after banded-knifefish.

## 2026-12-02 (8 entries; care_data3.py: merry-widow-livebearer .. marbled-headstander)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- armored-catfish: size 6-7 -> 6-8 in. malayan-leaf-fish: size 7-8 -> 7-9 in; min tank 75 -> 90 gal. african-long-finned-tetra: min tank 55 -> 75 gal (active school wants length).
- merry-widow-livebearer, kubotai-rasbora, ansorges-neolebias, asian-redtail-catfish, marbled-headstander: ranges and scientific names checked, OK.
- FLAG for Roger (CA legality unverified): South American lungfish (new today); Zamora catfish and sun catfish are likely fine.
Next up: care_data3.py from the entry after marbled-headstander.

## 2026-12-03 (8 entries; care_data3.py: african-leaf-fish .. redhook-myleus)
NOTE: no fetched care sources (WebSearch returns links only; WebFetch blocked unattended); checks from general hobby knowledge.
- cyathopharynx: size 8-10 -> 8-12 in; min tank 125 -> 180 gal (long tank for a group). lethrinops: min tank 75 -> 90 gal (larger species). pfeffers-cichlid: size 5-6 -> 5-7 in. pearly-rasbora: min tank 15 -> 20 gal (group of 8+). redhook-myleus: min tank 150 -> 180 gal (text updated too).
- african-leaf-fish, nanochromis, genyochromis-mento: ranges and scientific names checked, OK.
Next up: care_data3.py from the entry after redhook-myleus (pearly-rasbora/redhook batch continues).

## 2026-12-04 (8 entries; care_data3.py: red-spotted-copeina .. striped-panchax)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- red-spotted-copeina: size 3-4 -> 3-5 in; min tank 30 -> 40 gal (jumpy active group). mccullochs-rainbowfish: min tank 30 -> 40 gal (school wants length). black-line-tetra: min tank 15 -> 20 gal (group of 8+). tiger-botia: size 8-10 -> 8-12 in; min tank 75 -> 90 gal (text updated). striped-panchax: min tank 20 -> 30 gal (4-in jumper wants length).
- red-breasted-acara, bengal-loach, congo-puffer: ranges and scientific names checked, OK.
Next up: care_data3.py from the entry after striped-panchax (filament-barb).

## 2026-12-05 (8 entries; care_data3.py: filament-barb .. wine-red-betta)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- filament-barb: min tank 55 -> 75 gal (6-in active school). altum-angelfish: temp 79-86 -> 80-86 F; min tank 90 -> 125 gal (24-in height, group). zebra-lamprologus: size 2 -> 2-2.5 in; min tank 10 -> 15 gal (colony). eyespot-kribensis: size 3-3.5 -> 3-4 in.
- borellii-dwarf-cichlid, agassizi-dwarf-cichlid, panda-dwarf-cichlid, wine-red-betta: ranges and scientific names checked, OK.
Next up: the entry after wine-red-betta in the merged list.

## 2026-12-06 (8 entries; care_data3.py: spike-tailed-paradisefish .. popondetta-rainbowfish)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- dwarf-pencilfish: size 1.25 -> 1.25-1.5 in; min tank 10 -> 15 gal (group of 8+). orange-bushfish: size 2.5-3 -> 2-2.5 in. tequila-splitfin: min tank 20 -> 30 gal (group, more females).
- spike-tailed-paradisefish, water-pimpernel, three-lined-pencilfish, whitei-splitfin, popondetta-rainbowfish: ranges and scientific names checked, OK.
Next up: care_data3.py from the entry after popondetta-rainbowfish.

## 2026-12-07 (8 entries; care_data3.py: eyespot-rasbora .. candy-cichlid)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- eyespot-rasbora: min tank 15 -> 20 gal (group of 8+). zamora-woodcat: min tank 30 -> 40 gal (group). barred-splitfin: min tank 30 -> 40 gal (4-5 in group, males chase). empire-gudgeon: min tank 30 -> 40 gal (territorial, 4-6 in). bay-snook: size 14-20 -> 16-24 in; min tank 180 -> 240 gal.
- channoides-betta, ten-spotted-livebearer, candy-cichlid: ranges and scientific names checked, OK.
Next up: care_data3.py from atukorali-rasbora.

## 2026-12-08 (8 entries; care_data3.py: atukorali-rasbora .. rainbow-tetra)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- atukorali-rasbora: min tank 10 -> 15 gal (group of 8+). indian-carplet: size 2.5-3 -> 2.5-3.5 in; min tank 20 -> 30 gal (active school). tanganyika-killifish: min tank 55 -> 75 gal (fast school, long tank). golden-dwarf-barb: min tank 15 -> 20 gal (group of 8+).
- butterfly-pleco, mangrove-killifish, black-morpho-tetra, rainbow-tetra: ranges and scientific names checked, OK.
Next up: care_data3.py from tanganyika-dwarf-catfish.

## 2026-12-09 (8 entries; care_data3.py: tanganyika-dwarf-catfish .. coffee-bean-tetra)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- pygmy-swordtail: min tank 10 -> 15 gal (group, text updated). demon-eartheater: min tank 75 -> 90 gal (adult 8-10 in, group, footprint). twospot-rasbora: min tank 55 -> 75 gal (active 6-in school; tip text updated). coffee-bean-tetra: min tank 10 -> 15 gal (group of 8+).
- tanganyika-dwarf-catfish, freshwater-needlefish, yucatan-sailfin-molly, grass-tetra: ranges and scientific names checked, OK.
Next up: the entry after coffee-bean-tetra (sierra-leone-dwarf-tetra).

## 2026-12-10 (8 entries; care_data3.py: sierra-leone-dwarf-tetra .. cyathochromis-obliquidens)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- giraffe-catfish: size 12-20 -> 18-24 in; min tank 150 -> 300 gal (adults ~2 ft, long floor space; tip updated). krausii-cichlid: min tank 125 -> 180 gal (12-in pair). cyathochromis-obliquidens: min tank 55 -> 75 gal (male plus several 5-6 in females).
- sierra-leone-dwarf-tetra, golden-pencilfish, spotted-raphael, swordtail-characin, ripsaw-catfish: ranges and scientific names checked, OK.
Next up: care_data3.py from the entry after cyathochromis-obliquidens (zigzag-eel).

## 2026-12-11 (8 entries; care_data3.py: zigzag-eel .. south-american-lungfish)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- flagtail-prochilodus: min tank 180 -> 300 gal (school of 5+, 12-16 in adults, long tank). sun-catfish: size 10-14 -> 12-16 in; min tank 125 -> 150 gal (adults approach 16-18 in).
- zigzag-eel, porthole-livebearer, brown-pencilfish, zamora-catfish, garra-rufa, south-american-lungfish: ranges and scientific names checked, OK.
Next up: the entry after south-american-lungfish in care_data3.py.

## 2026-12-12 (8 entries; care_data3.py: banded-dwarf-cichlid .. humpbacked-limia)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- schwartzs-cory: size 2.5-3 -> 2-2.5 in (adults ~2.4 in). tailspot-cory: origin Upper Amazon -> Rio Guapore (Madeira basin), Brazil and Bolivia.
- banded-dwarf-cichlid, hongslos-dwarf-cichlid, water-starwort, rabauts-cory, burgess-cory, humpbacked-limia: ranges and scientific names checked, OK.
Next up: care_data3.py from negodagua-tetra.

## 2026-12-13 (8 entries; care_data3.py: negodagua-tetra .. copper-tetra)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- brown-hoplo: size 6-8 -> 8-9 in; min tank 55 -> 75 gal (adults reach ~9 in). penthorum-sedoides: origin trimmed to eastern North America (P. chinense is the Asian species). dwarf-danionella: removed alias "danionella translucida" (a separate species).
- negodagua-tetra, pikehead, javanese-loach, phoenix-rasbora, copper-tetra: ranges and scientific names checked, OK.
Next up: care_data3.py from harttia-catfish.

## 2026-12-14 (9 entries; care_data3.py: harttia-catfish .. dwarf-synodontis, end of the bulk files)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- red-hump-geophagus: min tank 75 -> 90 gal (8-10 in males, group, floor space).
- harttia-catfish, network-cory, sodalis-cory, melini-cory, narcissus-cory, red-claw-crab, baby-whale-fish, dwarf-synodontis: ranges and scientific names checked, OK.
All bulk entries (care_data2.py, care_data3.py) have now been checked once. Next up: re-audit with fetched sources when available, starting from care_data.py originals.

## 2026-12-15 (8 entries; care_data.py originals, pass 2 start: tiger-barb, zebra-danio, harlequin-rasbora, oscar, discus, clown-loach, congo-tetra, boesemani-rainbowfish)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- tiger-barb: min tank 20 -> 30 gal (group of 8+, active). zebra-danio: 10 -> 15 gal; wording "cycling-friendly" -> "beginner community tanks" (fish-in cycling is discouraged). harlequin-rasbora: 10 -> 15 gal (group of 6+). oscar: 75 -> 125 gal (12-14 in, heavy bioload, pair needs more). discus: 75 -> 90 gal (group of 5+ adults). congo-tetra: 29 -> 40 gal (3.5 in, active school, long tank). boesemani-rainbowfish: 40 -> 55 gal (4.5 in school).
- clown-loach: ranges, size and 125 gal checked, OK.
Next up: care_data.py from convict-cichlid onward (skip those already covered).

## 2026-12-16 (8 entries; care_data.py originals: convict-cichlid .. fancy-goldfish)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- electric-yellow-lab: min tank 30 -> 40 gal (group with a male and several females; mbuna need floor space and rockwork).
- convict-cichlid, kribensis, jack-dempsey, flowerhorn, pea-puffer, figure-8-puffer, fancy-goldfish: ranges and scientific names checked, OK.
Next up: care_data.py after fancy-goldfish.

## 2026-12-17 (8 entries; care_data.py originals: comet-goldfish .. fire-belly-newt)
NOTE: no fetched care sources for these (unattended); checks from general hobby knowledge. New guides starry-night-cichlid and orange-hatchet-danio were checked against Seriously Fish.
- comet-goldfish, silver-arowana, neocaridina-shrimp, amano-shrimp, nerite-snail, mystery-snail, african-dwarf-frog, fire-belly-newt: ranges, sizes and scientific names checked, OK. Flag for Roger: mystery snail (Pomacea) may be restricted in California; confirm with CDFW 14 CCR 671 before selling.
Next up: care_data.py entries after fire-belly-newt.

## 2026-12-18 (8 entries; care_data.py originals: cardinal-tetra .. cherry-barb)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- cardinal-tetra: min tank 15 -> 20 gal (group of 8+). ember-tetra: 5 -> 10 gal (group of 8+). black-skirt-tetra: size 2.5 -> 2.5-3 in, min tank 20 -> 30 gal (active school, fin-nipper). lemon-tetra: 15 -> 20 gal. white-cloud-mountain-minnow: 10 -> 15 gal (group of 8+).
- rummy-nose-tetra, celestial-pearl-danio, cherry-barb: ranges and scientific names checked, OK.
Next up: care_data.py originals after cherry-barb (skip any already in this log).

## 2026-12-19 (8 entries; care_data.py originals: guppy .. kuhli-loach)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- molly: min tank 20 -> 30 gal (group, active, sailfin types grow larger). panda-corydoras: min tank 15 -> 20 gal (group of 6+ needs floor space).
- guppy, endlers-livebearer, platy, swordtail, bronze-corydoras, kuhli-loach: ranges and scientific names checked, OK.
Next up: care_data.py originals after kuhli-loach (skip any already in this log).

## 2026-12-20 (8 entries; care_data.py originals: bristlenose-pleco .. oscar)
NOTE: no fetched care sources (unattended); checks from general hobby knowledge.
- blue-gourami: min tank 30 -> 40 gal (5-6 in, males squabble, active).
- bristlenose-pleco, otocinclus, siamese-algae-eater, betta, dwarf-gourami, honey-gourami, pearl-gourami, german-blue-ram, bolivian-ram, cockatoo-apistogramma, angelfish: ranges, sizes and scientific names checked, OK (oscar, discus already done 12-15).
Next up: care_data.py originals after angelfish/oscar (skip any already in this log).

## 2026-12-21 (8 entries: festivum-cichlid .. livingstonii-cichlid)
NOTE: checked from general hobby knowledge (unattended).
- green-terror: min tank 75 -> 90 gal (up to 12 in, aggressive, needs floor space). texas-cichlid: 75 -> 90 gal (males 12 in+).
- festivum-cichlid, pretty-tetra, royal-tetra, golden-dwarf-danio, rainbow-cichlid, livingstonii-cichlid: ranges, sizes, scientific names OK.
Next up: pagoda-snail, banded-leporinus, fire-eel and the rest of the unaudited list.

## 2026-12-22 (8 entries: pagoda-snail .. clown-barb)
NOTE: checked from general hobby knowledge (unattended).
- giant-freshwater-prawn: min tank 55 -> 75 gal (6-10 in, territorial males, needs room and hiding places). Flag for Roger: confirm CA legality of Macrobrachium rosenbergii before selling.
- pagoda-snail, banded-leporinus, fire-eel, pink-tail-chalceus, royal-farlowella, heterotis, clown-barb: ranges, sizes and scientific names checked, OK.
Next up: remaining unaudited entries (saulosi-cichlid, redtail-splitfin, butterfly-goodeid, rosy-bitterling, compressiceps-cichlid ...).

## 2026-12-23 (8 entries: saulosi-cichlid .. marisa-snail)
NOTE: checked from general hobby knowledge (unattended).
- butterfly-goodeid: size 3-4 -> 4-6 in, min tank 30 -> 40 gal (males can reach about 6 in, active and chase tankmates).
- saulosi-cichlid, redtail-splitfin, rosy-bitterling, compressiceps-cichlid, brevis-shell-dweller, bumblebee-cichlid, maingano-cichlid, marisa-snail: ranges, sizes and scientific names checked, OK.
- Flag for Roger: Marisa cornuarietis (giant ramshorn) is an invasive-species concern in several states; confirm California status before selling. Also confirm CA status of crayfish/"lobster" (Cherax) products.
- Shrimp aliases fixed: snowball, blue velvet and golden back yellow are Neocaridina morphs, moved out of the Caridina guide (wrong water advice); ultra blue and bloody mary left unmatched (used for both genera).
Next up: banded-sunfish, bluespotted-sunfish, pygmy-sunfish, hogchoker, gangetic-leaffish, mono-moony and the rest of the unaudited list.

## 2026-12-24 (8 entries: banded-sunfish .. graceful-mudskipper)
NOTE: checked from general hobby knowledge (unattended).
- gangetic-leaffish: size 5-6 -> 6-8 in, min tank 30 -> 40 gal (ambush predator, can reach about 8 in).
- banded-sunfish, bluespotted-sunfish, pygmy-sunfish, hogchoker, mono-moony, scat, graceful-mudskipper: ranges, sizes and scientific names checked, OK.
Next up: pike-characin, wood-catfish, garra-gotyla, giant-cactus-pleco, stiphodon-goby, bladder-snail and the rest of the unaudited list.

## 2026-12-25 (8 entries: pike-characin .. green-neon-tetra)
NOTE: checked from general hobby knowledge (unattended).
- pike-characin, wood-catfish, garra-gotyla, giant-cactus-pleco, stiphodon-goby, bladder-snail, black-neon-tetra, green-neon-tetra: ranges, sizes, scientific names OK; no changes.
Next up: redtail-catfish, blue-acara, keyhole-cichlid and the rest of care_data3 in order.

## 2026-12-26 (8 entries: redtail-catfish .. pearl-danio)
NOTE: checked from general hobby knowledge (unattended).
- redtail-catfish, ghost-shrimp, emerald-catfish, dwarf-neon-rainbowfish, blue-acara, keyhole-cichlid, sparkling-gourami, pearl-danio: ranges, sizes, scientific names checked, OK; no changes. (Emerald catfish is now often listed as Corydoras splendens; name kept, alias already present.)
Next up: red-eye-tetra, checker-barb, columbian-tetra, rosy-tetra, ruby-tetra, gold-tetra and the rest of care_data3 in order.
- New 2026-12-26: payara (Seriously Fish: 12 in SL in aquarium, 75-82F, pH 6-8, min ~312 gal; wild fish far larger) and golden mahseer (FishBase: 13-30C, pH 7.4-8, grows to 6 ft+, Endangered) checked against sources at creation.

## 2026-12-27 (8 entries: red-eye-tetra .. five-banded-barb)
NOTE: checked from general hobby knowledge (unattended).
- red-eye-tetra, checker-barb, columbian-tetra, rosy-tetra, ruby-tetra, gold-tetra, glowlight-danio, five-banded-barb: ranges, sizes, scientific names checked, OK; no changes.
Next up: glass-catfish, upside-down-catfish, bumblebee-catfish, sailfin-pleco and the rest of care_data3 in order.

## 2026-12-28 (8 entries: glass-catfish .. kissing-gourami)
NOTE: checked from general hobby knowledge (unattended).
- glass-catfish, upside-down-catfish, bumblebee-catfish, festivum-cichlid, green-terror, sailfin-pleco, rubber-lip-pleco, kissing-gourami: ranges, sizes, scientific names checked, OK; no changes.
Next up: continue care_data3 in order after kissing-gourami.

## 2026-12-29 (8 entries: chocolate-gourami .. julidochromis)
NOTE: checked from general hobby knowledge (unattended).
- julidochromis: min tank 30 -> 40 gal (guide covers J. marlieri/regani relatives that reach about 6 in; 30 gal only suits J. ornatus/transcriptus).
- chocolate-gourami, peppered-cory, iridescent-shark, jewel-cichlid, midas-cichlid, peacock-cichlid, frontosa-cichlid: ranges, sizes, scientific names checked, OK; no changes.
Next up: daffodil-cichlid, moonlight-gourami, malaysian-trumpet-snail and the rest of care_data3 in order.

## 2026-12-30 (8 entries: daffodil-cichlid .. golden-dwarf-danio)
NOTE: rope-fish checked against Seriously Fish (adult tank 150x60x60 cm, ~540 L; 23-30 C; pH 6.0-7.5); others from general hobby knowledge (unattended).
- rope-fish: min tank 75 -> 150 gal (Seriously Fish lists ~143 US gal for an adult; wild fish can reach about 35 in), tank-size tip added.
- daffodil-cichlid, moonlight-gourami, malaysian-trumpet-snail, exclamation-point-rasbora, pretty-tetra, royal-tetra, golden-dwarf-danio: ranges, sizes, scientific names checked, OK; no changes.
Next up: thick-lipped-gourami, frogmouth-catfish and the rest of care_data3 in order.

## 2026-12-31 (8 entries: thick-lipped-gourami .. threadfin-acara)
NOTE: six-barred-distichodus checked against Seriously Fish (max 75 cm SL, rarely over 40 cm in aquaria; bare-minimum tank 240x90x60 cm ~342 US gal; 22-26 C; pH 6.0-7.5; eats most plants); others from general hobby knowledge (unattended).
- six-barred-distichodus: size 12-16 in -> 16-24 in (wild to 30 in), min tank 150 -> 340 gal, temp 75-82 -> 72-80 F, tank-size tip updated.
- thick-lipped-gourami, frogmouth-catfish, pike-cichlid, panda-garra, snowball-pleco, red-terror, threadfin-acara: ranges, sizes, scientific names checked, OK; no changes.
Next up: green-phantom-pleco, head-and-tail-light-tetra and the rest of care_data3 in order.

## 2027-01-01 (8 entries: green-phantom-pleco .. african-banded-barb)
NOTE: checked from general hobby knowledge (unattended; no browser).
- green-phantom-pleco: size 6-8 -> 8-10 in (hobby sources commonly list L200 near 10 in), min tank 55 -> 75 gal, note updated.
- head-and-tail-light-tetra, glowlight-rasbora, salt-and-pepper-cory, vampire-shrimp, red-eye-puffer, clown-killifish, african-banded-barb: ranges, sizes, scientific names checked, OK; no changes.
Next up: continue care_data3 in order after african-banded-barb.
