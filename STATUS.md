# Status

Project: TractEconHealth
Process: ~/.claude/d4tp-process/PROCESS.md

## Current

Post: spotlight-puerto-rico (slug provisional; last rural spotlight, Puerto Rico). Step 1 since 2026-12-10: rural screen of Puerto Rico tracts (RUCA 7-10, micropolitan 4-6 flagged) on the same economic measures from the Puerto Rico Community Survey against national cutoffs; health from municipio-level sources because PLACES, CHR and USALEEP do not cover Puerto Rico.
Paused: spotlight-martinsville-henry at 2g (2f done; Eric to decide whether to skip 2g).
Post: spotlight-martinsville-henry (T05, Martinsville and Henry County, Virginia; 8 tracts, cluster 768). Step 1 done again 2026-12-10 (clothing prices chart added; tie-outs 223/223 and independent 17/17). Step 2a done 2026-12-10. Step 2b done 2026-12-10. Step 2c done 2026-12-10. Step 2d done 2026-12-10 (hero switched in 2f to Uptown Martinsville photo, Wikimedia Commons, CC BY-SA 3.0, credited in How we built this). Step 2e done 2026-12-10. Step 2f done 2026-12-10: draft axr0TxEAACsAbe6H in the Migration Release. Next: 2g (Mailchimp teaser). Warsh Dec. 9 quote matches the transcript verbatim (still PRELIMINARY on 2026-12-10); recheck once the final posts. Publish date 2026-12-10 2:00 pm ET (Eric). Claude's tie-out 216/216; all independent tie-outs pass.
Previous: spotlight-pine-ridge complete 2026-12-09.
Earlier: Post: spotlight-helena-elaine (R030, Helena-West Helena and Elaine, Arkansas Delta; 4 Phillips County tracts)
Step: 3 done 2026-12-08 (SOCIAL.md). Step 4 deferred to another day (Eric). 2f done (draft axfqoxEAAC4AO3K6, Migration Release); 2g skipped, the end-of-week summary email covers it. Publish 2026-12-08 06:45 ET. Next: pick the next rural post (Clarksdale, Clarksville, Pine Ridge or Martinsville).
Also in Step 1 (2026-12-07): spotlight-martinsville-henry (textile/furniture town, note T05), built on a separate branch by a background agent; Eric's angle: the unemployment rate fell because people left the labor force. Not yet placed in the series (own slot or a swap is Eric's call).
Since: 2026-12-07

Deferred to mid-December (Eric's call 2026-11-25): step 4 for spotlight-west-dayton, spotlight-west-baltimore, spotlight-north-birmingham and spotlight-el-segundo-barrio (step 3 done 2026-12-04); steps 3 and 4 for each city post published before then. Through Dec. 4, only take posts through publishing. West Baltimore 2f done (draft awWE2hEAACcAiv_U, Migration Release); 2g skipped (Friday summary email).


Queued (Eric, 2026-11-26): after El Segundo Barrio, run the story-first method (~/.claude/d4tp-process/STORY_FIRST.md) on each remaining spotlight before its 2b: North Flint, Clarksdale, Clarksville (Texas), McDowell County, Owsley County (dropped 2026-12-07, replaced by Helena-West Helena and Elaine), Pine Ridge. Each gets a locator map and a health-coverage check.

Also paused: income-health-viz at 4a (Eric resumes next week).

Also open: community spotlight series (10 posts, `posts/spotlight-*`). Step 1 confirmed 2026-11-19; all 10 drafted. 2026-11-23: Eric is focusing on spotlight-west-dayton to publish today; 2b confirmed 2026-11-23; now 2c. Other 9 wait.

## Steps

| Step | What | Confirmed | Notes |
|---|---|---|---|
| 1  | Exploration and analysis | 2026-11-19 | |
| 2a | Draft with brackets resolved | 2026-11-19 | |
| 2b | Eric's edit, Claude's look-over | 2026-11-19 | |
| 2c | Slice markup | 2026-11-19 | |
| 2d | Hero 1680x1080 + alt text | 2026-11-19 | |
| 2e | SEO | 2026-11-19 | |
| 2f | Pushed to Prismic (draft) | 2026-11-19 | |
| 2g | Mailchimp teaser | 2026-11-20 | sent |
| 3  | Social posts | 2026-11-20 | |
| 4a | Outreach list | | |
| 4b | Outreach drafts in Gmail | | |

## Stale


None.

## Log

- 2026-11-14 Step 1 opened.
- 2026-11-14 Topic: census-tract economic health vs. physical/mental health. ACS 2020-2024 5-year for economic measures; CDC PLACES for tract health measures; CDC WONDER overdose and suicide deaths for a county-level check. Aggregate index on each side (equal-weight average of percentile ranks), big scatter, then an interactive viz with measure pickers and a state filter. Eric's theory: health tracks economics at the low end up to a point, then scatters.
- 2026-11-14 Decisions accepted: labor force change via 2010-to-2020 tract crosswalk; overdose and suicide stay county-level (not in tract index); PLACES used with its modeling disclosed plus a county check; drop tracts under 500 people or mostly group quarters; food insecurity on the health side, SNAP on the economic side.
- 2026-11-14 Data pulled: ACS 2020-2024 and 2015-2019 tracts, PLACES 2025, tract relationship file, County Health Rankings March 2026 supplement (replaces CDC WONDER, whose API does not return counties). Kentucky and Pennsylvania lack PLACES 2025 health measures and drop out. First-pass findings in analysis/findings.md; draft viz in dist/index.html.
- 2026-11-15 Session moved from the desktop app to the IDE. Eric accepted all three open decisions: Kentucky and Pennsylvania left out (no 2024 fill); weak economic measures stay in the index; framing is "steepest at the bottom, still rising at the top." Viz dots made easier to see (opacity floor 5% to 10%, dark mode 1.8x). Next: source coverage check, tie-out, independent tie-out.
- 2026-11-15 Source coverage check done (DATASETS.md). Literature notes in analysis/literature.md. Eric chose median household income as the headline economic measure and asked for a tract/county switch; county view built from ACS county tables, PLACES 2025 county release and County Health Rankings counted deaths. Findings rewritten around income. Next: Claude's tie-out, then independent tie-out.
- 2026-11-15 Claude's tie-out done (TIEOUT.md, scripts/50_tieout.py): all built data and numbers match after fixes to one spread figure, the income margin of error (annotation codes had been counted) and nine wording items. ACS release date filled in (January 29, 2026). Next: independent tie-out.
- 2026-11-15 Independent tie-out done: all data values, counts and statistics match. Fixed its display and wording findings (county name encoding, Census caps on income and rent share, median line, eight wording items, method lines clarified). Next: Eric confirms Step 1.
- 2026-11-19 Step 1 confirmed by Eric. Step 2a opened: slug income-health-viz, standard visualization post (layout of disease-vaccination-viz and substance-use-treatment-viz). Eric drafts Purpose; Claude drafted the other sections.
- 2026-11-19 Step 2a confirmed by Eric (Purpose drafted by Claude at Eric's request; index section, life expectancy chart, Read this first box with checks and outside research; Dwyer-Lindgren 60% confirmed). Step 2b opened: Eric edits POST.md.
- 2026-11-19 Steps 2b-2e confirmed by Eric (look-over edits 1-9; embed 940px; hero from the chart at hero scale; SEO fields, three FAQ answers, fentanyl link). Step 2f opened.
- 2026-11-19 Pushed to Prismic as a draft in the Migration Release (document av8gzxEAACgAvhgm, 66 slices, 2 images). Tags and author empty. Awaiting Eric's check of 2f.
- 2026-11-19 During 2g: life expectancy chart line recolored to the dashboard's orange, pointer sentence and direct link to the county life expectancy view added under it, email chart linked to that view. Prismic draft updated in place (same document).

- 2026-11-19 During 2g: the 541 tracts at the Census income cap ($250,001) are no longer drawn in the hero or the interactive chart when income is on the axis; both say so; they stay in the correlation and the median line. Prismic draft updated.
- 2026-11-19 2f confirmed. 2g drafted (EMAIL.md), not yet confirmed.
- 2026-11-19 Eric paused income-health-viz at 2g (2g, 3, 4 resume tomorrow morning) and opened Step 1 for a follow-on series: 10 community spotlights, low income and poor health, 5 urban (week 1) and 5 rural (week 2). Screen at least 100 candidates, research each with subagents, look for compounding causes with a distinct story each; West Dayton is a must. Drop places whose tracts changed too much to compare over time. Present a top 10 with backups.
- 2026-11-19 Spotlight Phase A (screen) done: 11,207 qualifying tracts, 4,053 neighborhoods, 131 candidates (67 urban, 48 rural, 16 micropolitan; 101 pass the 1990 boundary test). Sources added to DATASETS.md: PLACES 2024 for KY/PA, RUCA 2020, 2020 tract boundaries, NHGIS 1970-2020 tract series and 1990-2010 crosswalk. Rural tract history starts in 1990; rural history before that will come from county data.
- 2026-11-19 Spotlight Phase B (triage) done: 13 agents researched all 131 candidates (analysis/spotlight/research/, triage.jsonl). Phase C started: 20 finalists (analysis/spotlight/finalists.csv), 10 deep-research agents, two each, with head-to-head calls for the Delta, coal and tribal slots.
- 2026-11-19 Spotlight Phase C: deep research back for 20 finalists (analysis/spotlight/deep/, deep.jsonl). Tract sets cleaned (prisons, jails, single housing complexes, other neighborhoods dropped; Watts rebuilt; Owsley both tracts) in final_sets.csv; history rerun to history_final.csv. Nubian Square (Boston) check still running.
- 2026-11-19 Spotlight Phase D: SPOTLIGHTS.md written (top 10, backups A-H, dropped finalists) for Eric's approve/reject by number.
- 2026-11-19 Eric: prioritize picks with high-quality sources, since every line of each story will link to its source. Graded all 21 timelines (source_quality.csv); SPOTLIGHTS.md re-ranked: El Paso, Flint, Clarksville in; Englewood, New Orleans, Rocky Ford to backups. West Dayton kept, needs a sourcing pass.
- 2026-11-19 Sourcing pass started on all 10 picks (brief: analysis/spotlight/sourced/BRIEF.md; output sourced/<id>.md). Eric pulling Dayton Daily News items into analysis/spotlight/sources/dayton/.
- 2026-11-19 Eric: OK to drop West Dayton if a redlining story with more credible sources is found. Deep research + sourcing launched on three redlining-centered candidates: North St. Louis/The Ville (U027, Shelley v. Kraemer), Woodlawn Chicago (U063, Hansberry v. Lee), West Baltimore (U039, 1910 ordinance). West Dayton sourcing pass still running.
- 2026-11-19 Sourcing pass back for 8 of 10 (all with zero Wikipedia-only lines). Redlining research back: West Baltimore (14A/2B) replaces Milwaukee at #3; Woodlawn and North St. Louis become backups A and B; Milwaukee backup C. Clarksdale/McDowell sourcing still running.
- 2026-11-19 Sourcing pass complete for all 10 (results in analysis/spotlight/sourced/). Combined pull list: analysis/spotlight/PULL_LIST.md.
- 2026-11-19 Eric approved all 10 picks. Key measures table built (78_key_measures.py); own tie-out 88/89 pass, one difference explained (79_spotlight_tieout.py, TIEOUT.md). Independent tie-out agent next, then first post draft (West Dayton) for Eric's comments.
- 2026-11-19 Independent tie-out back: 270 of 273 values match; 3 Owsley PLACES values differ by about 0.1 (weights). DATASETS.md fit wording fixed to overlap over union. West Dayton draft posted for Eric's comments.
- 2026-11-19 Spotlight series: Eric confirmed Step 1 and called the West Dayton draft excellent. Drafting the other 9 in the same structure. HHS Good Sam finding: Eric to give the DDN date; US-35 date and count dropped from the post.
- 2026-11-19 Spotlight: all 10 drafts written (posts/spotlight-*/POST.md) with key measures as a PNG panel, charts rebuilt for all 10. Waiting on Eric's read; chart edits expected (Step 1 reopen).
- 2026-11-20 After publish: embed tightened. Chart height capped at 460px in the one-column layout and floor lowered to 280px on phones; iframe 940px to 860px (content measures 796-869px from 360px to 1280px wide). Prismic draft updated in place to 860px (Migration Release); Eric to republish.
- 2026-11-20 Step 2g confirmed (email sent). Step 3 opened: SOCIAL.md and a GIF of the live chart.
- 2026-11-20 Step 3 drafted: SOCIAL.md (X, Bluesky, LinkedIn) and a GIF. Eric: tool screenshots too small for social; GIF rebuilt as four 1080x1080 headline charts (social/income-health.gif, scripts/90_social_gif.py). Awaiting Eric.
- 2026-11-20 Step 3 confirmed. Step 4a opened and paused at Eric's request; outreach list not started. Eric picks it up next week.
- 2026-11-23 Eric moved to spotlight-west-dayton for publication today; income-health-viz stays paused at 4a. Open brackets in West Dayton: US-35 finish date and home count (left out), HHS finding on the Good Samaritan complaint.
- 2026-11-23 spotlight-west-dayton: Eric confirmed 2b (detailed review done; he will read once more after publishing and may send small tweaks). Step 2c opened. Series blurb moved above the comparison table in all 10 posts, per Eric's "top of every post."
- 2026-11-23 spotlight-west-dayton: Eric moved on to 2d (2c slice breakdown accepted). Hero: Wikimedia Commons photo of West Third Street Historic District (Wright-Dunbar) by Wdzinc, CC BY-SA 3.0, fitted to 1680x1080; credit in How we built this.
- 2026-11-23 spotlight-west-dayton: Eric confirmed 2d (Commons hero). Step 2e opened: meta title, description, keywords drafted; Article schema with series isPartOf.
- 2026-11-23 spotlight-west-dayton: Eric confirmed 2e (accepted SNAP map link, Ohio income-health link, Common questions). 2f: pushed to Prismic as draft awRDuBEAACcAiOhQ in the Migration Release (68 slices, 9 images, Article + FAQPage schema; tags and author empty).
- 2026-11-23 spotlight-west-dayton: Eric confirmed 2f (draft awRDuBEAACcAiOhQ; title "Redlined in 1937: West Dayton's Long Fall"; subtitle option 3; publish 2026-11-23 9:30 a.m. ET). 2g skipped for this post by Eric: no single-post email. One email on Friday 2026-11-27 will summarize the five city spotlights (West Dayton, North Birmingham, West Baltimore, El Segundo Barrio, North and East Flint).
- 2026-11-23 spotlight-west-dayton: Step 3 drafted: SOCIAL.md (X, Bluesky, LinkedIn + first comment) and social/poverty-since-1970.gif (scripts/95_social_gif_westdayton.py). Awaiting Eric.
- 2026-11-23 spotlight-west-baltimore: set to publish 2026-11-24 9:30 a.m. ET (day 2). Source audit by three agents plus spot checks; fixes applied (map-quote attribution, page cites, Thompson link to CourtListener, 1966 source, rebuilding cites, 2010 prison year, Freddie Gray wording, lead wording, health profile links, $2M date, $85.5M award, Red Line 2026, consent decree 2026). Loan explanation added. Chart 03 with poverty line from 1970. Proposed for Eric: food section with chart 05a. Hero candidate: Famartin 2019 US 40 trench from Fulton Ave (CC BY-SA 4.0). Eric reads line by line 2026-11-24 morning.
- 2026-11-24 spotlight-west-baltimore: Eric found the draft disjointed; rewritten around one spine (segregation law, loan map, public housing, highway, jobs leave, the $130M Sandtown effort and why it fell short, today, what comes next), with West Dayton comparisons. 1968 folded into the population passage; court finding into public housing; overdose chart dropped (citywide only). New: chart 02b unemployment, LODES jobs, Richmond Fed manufacturing loss, Abell/UAR/Brown-Butler-Hamilton/City Limits on the effort. Washington Post 2015 not quoted (only seen via reprint).
- 2026-11-24 spotlight-west-baltimore: population chart back to 1940 (peak 85,527 in 1950; 1910 and 1930 fits too low). New labor chart 02c (labor force and share with a job, 1940-2024, with city comparison) and prime-age shares (2000 on). Eric's hunch confirmed: share with a job fell from 55% (1950) to 34% (1980).
- 2026-11-24 spotlight-west-baltimore: 2b confirmed by Eric (line-by-line read done: cautionary-tale blurb, consent decree clarified, unemployment chart dropped for work chart 02c). Now 2c; importer convert-only run.
- 2026-11-24 spotlight-west-baltimore: 2c confirmed (overdose chart restored first; Baltimore city is its own county). Now 2d; hero check passes.
- 2026-11-24 spotlight-west-baltimore: 2d confirmed. 2e applied (Eric accepted all 7): new title and subtitle, meta title, description, keywords, Common questions (4 FAQ entries in schema).
- 2026-11-24 spotlight-west-baltimore: 2e confirmed. 2f: pushed to Prismic as draft awWE2hEAACcAiv_U in the Migration Release (78 slices, 9 images), tags and author empty.
- 2026-11-25 spotlight-west-baltimore: 2f confirmed; title changed to "West Baltimore Wasn't Forgotten. It Was Fenced In, Redlined and Bulldozed." Steps 3 and 4 for West Dayton and West Baltimore deferred to a later week.
- 2026-11-25 spotlight-north-birmingham: 2b-2e confirmed; publish moved to 8:00 a.m. CST; 2f pushed as draft awbmPhEAACgA_8Jo (Migration Release); title "North Birmingham Got the Coke Plants' Pollution, but Few of Their Jobs". 2g skipped (Friday summary email); steps 3-4 deferred.
- 2026-11-25 spotlight-north-birmingham: published 8:00 a.m. CST. Steps 3-4 for all published spotlights deferred to mid-December; through Dec. 4, posts go only through publishing. Next city post 2026-11-26.
- 2026-11-26 Moved to spotlight-el-segundo-barrio, 2b. Quotes checked verbatim against the National Register nomination and Dallas Fed 2002 (all match). Labor, industry, home value and LODES pulls run for U028. CDC PLACES has no food insecurity measure for Texas.
- 2026-11-26 El Segundo: Eric accepted story-first edits 1-7 (river map, people/homes chart, crowding and plumbing, new section Stuck not passing through, manufacturing share in Garment jobs, diabetes and age, 2006 plan outcome). Text drafted into POST.md; 02-population.png retired for this post.
- 2026-11-26 El Segundo: Eric added a locator map and a closing section on health insurance (58% of adults 19-64 uninsured; Texas non-expansion; 2026-27 federal changes). Recognition moved up after the 2006 plan so the post ends on insurance.
- 2026-11-26 Story-first method written up in ~/.claude/d4tp-process/STORY_FIRST.md (linked from PROCESS.md). Eric: apply it to the other six spotlights after El Segundo.
- 2026-11-26 El Segundo back in Step 1: independent tie-out agent launched on the new analyses. Rule added to PROCESS.md: new or changed analysis after Step 1 reopens Step 1.
- 2026-11-26 El Segundo: independent tie-out findings fixed (36f10e5) and re-checked by a fresh agent, all values match; wording edits 1-2 applied; new title and subtitle. Waiting on Eric to close Step 1.
- 2026-11-26 spotlight-el-segundo-barrio: Eric closed Step 1 (independent tie-out done, findings fixed, re-check clean). Back to 2b.
- 2026-11-26 spotlight-el-segundo-barrio: Eric confirmed 2b. 2c started.
- 2026-11-26 spotlight-el-segundo-barrio: Eric confirmed 2c. 2d started.
- 2026-11-26 spotlight-el-segundo-barrio: Eric confirmed 2d (hero: Danny Lyon, DOCUMERICA, June 1972, NARA 545350). Five in-post photos added with plain-text captions and linked credits in methods. Importer now also blocks visible words over 30 characters.
- 2026-11-26 spotlight-el-segundo-barrio: Eric confirmed 2e (meta, keywords, Common questions, links to the three earlier spotlights).
- 2026-11-26 spotlight-el-segundo-barrio: independent photo words check done; all credits, dates, licenses and places supported; alt-text and credit fixes applied.
- 2026-11-26 spotlight-el-segundo-barrio: 2f pushed as draft awhAohEAAC4ANVK7 in the Migration Release (103 slices, 17 uploads); publish 2026-11-26 9:00 a.m. CST. Waiting on Eric to confirm 2f.
- 2026-11-26 spotlight-el-segundo-barrio: Eric confirmed 2f. Published 9 a.m. CST. 2g skipped (Friday five-post email).
- 2026-11-26 spotlight-north-flint: story-first rework in Step 1. New analyses: people, children, race and homes by decade (rest of Flint and county for comparison), residents' work, Medicaid and insurance, ward overlay with Hanna-Attisha lead table, demolition permits 2015-2019, tract life expectancy range, locator map. Post rewritten: Highsmith 32% to 15% now cited to the 2009 JUH article (the book's 50% wording unchecked), Buick City sale and new building, closing section on Medicaid and the 2027 work rules. Hero: Flint water plant tower (EPA, public domain); three photos. Claude's tie-out 45/45. Independent tie-out and words check running. Flint stays in Step 1 until Eric closes it.
- 2026-11-26 Drafted posts/spotlight-cities-week/EMAIL.md for Friday's 2g email covering all five city posts.
- 2026-11-26 spotlight-north-flint: words check (15 findings) and independent tie-out (all computed numbers match; map address, parcel count and HOLC alt text fixed) done and recorded in TIEOUT.md. Ready for Eric's review; Step 1 closes when Eric confirms.
- 2026-11-26: spotlight-north-flint: overdose chart replaced with tract food measures (PLACES food insecurity, food stamps, transportation; USDA Atlas; SNAP store records) and two water paragraphs (Edwards on chloride and lead pipes; GM engine plant off city water fall 2014). Claude's tie-out 65/65, independent tie-out and words check done, fixes applied. Step 1 for Flint closes when Eric confirms; Eric confirmed the Richfield Rd Kroger and Royal Fresh are open.
- 2026-11-26: spotlight-north-flint: added GM share of Genesee County jobs in 1997 (about 19%, QCEW) and tie to the Lexington post (27%), at Eric's suggestion. Claude's tie-out 66/66, independent tie-out and words check done, fixes applied. Ready for Eric's review; Step 1 closes when Eric confirms.
- 2026-11-27: spotlight-north-flint: title set to Eric's choice. Added the Medicaid expansion comparison across the five city neighborhoods (chart 07b) and a section, What could happen after March 1 (who decides eligibility in Michigan, staffing and budget, timeliness vs Ohio, Arkansas 2018, Michigan 2020, the 2023-24 renewals, projections, the court ruling and CMS option). Claude's tie-out 81/81, independent tie-out and words check done, fixes applied. Subtitle: Eric accepted dropping "one cut at a time" (2026-11-27). Ready for Eric's review; Step 1 closes when Eric confirms.
- 2026-11-27 spotlight-north-flint: Eric closed Step 1 (all tie-outs and words checks done) and opened 2b, editing section by section.
- 2026-11-27 spotlight-north-flint 2b: Eric's read-through edits applied: heading "Another city gets redlined"; 1934 survey quote dropped (paraphrased, source kept); satellite image removed; vacant-homes sentence clarified with occupied-home counts (6,289 to 4,826); chart 03 rebuilt without the vacancy line (03-low-income.png). Tie-out 93/93.
- 2026-11-27 spotlight-north-flint: 2b done (Eric). Look-over edits 1-5 accepted. Eric raised a water-led title; open.
- 2026-11-27 spotlight-north-flint: title changed to "Flint's Water Was Too Corrosive for GM's Engines. Residents Kept Getting It for Another Year." (Eric). 2c done (Eric). 2d started; hero check passes.
- 2026-11-27 spotlight-north-flint: 2d done (Eric). 2e started: meta title, description and keywords drafted.
- 2026-11-27 spotlight-north-flint: 2e done (Eric); series links added in the expansion paragraph; publish set for 2026-11-27 7:30 a.m. CST. 2f started.
- 2026-11-27 spotlight-north-flint: 2f pushed: Prismic draft awl9PxEAACkAZv2F in the Migration Release (69 slices, 13 images). Awaiting Eric's confirmation and scheduling for 7:30 a.m. CST.
- 2026-11-27 spotlight-north-flint: 2f done (Eric). 2g: five-post email updated (expansion thread and chart 07b, Flint blurb, week-off note with rural posts the week of Dec. 7), email hero JPG 233KB.
- 2026-12-04 spotlight-west-dayton: Step 3 confirmed by Eric (social posts published). Step 4 stays deferred to mid-December.
- 2026-12-04 spotlight-west-baltimore: Step 3 confirmed by Eric (SOCIAL.md and social/work-since-1940.gif, scripts/96_social_gif_westbaltimore.py). Step 4 deferred to mid-December. Step 3 drafts for North Birmingham, El Segundo Barrio and North and East Flint await Eric.
- 2026-12-04 spotlight-north-birmingham: Step 3 confirmed by Eric (SOCIAL.md and social/home-values-since-1980.gif, scripts/97_social_gif_northbirmingham.py). Step 4 deferred to mid-December. El Segundo Barrio and North and East Flint Step 3 drafts await Eric.
- 2026-12-04 spotlight-el-segundo-barrio: Step 3 confirmed by Eric (SOCIAL.md and social/people-homes-since-1960.gif, scripts/98_social_gif_elsegundo.py). Step 4 deferred to mid-December. North and East Flint Step 3 draft awaits Eric.
- 2026-12-06 Rural spotlights: story-first reads (STORY_FIRST.md steps 1-6) written for Clarksdale, Clarksville, McDowell County, Owsley County and Pine Ridge in analysis/spotlight/story_first/. Proposed order Mon-Fri in that sequence. Waiting on Eric to pick analyses; nothing built, no POST.md edits. Early BEA/Census pulls in the reads are not tied out.
- 2026-12-06 spotlight-clarksdale (Step 1 reopened for story-first): analyses built (land vs jobs, farms and croppers 1900-1950, population by race 1900-2020, jobs by industry, QCEW health care by owner, locator map). Claude's tie-out 65/65; independent tie-out: all values match from fresh downloads, 9 method/label findings fixed (c2dfe88). 11 proposed edits in analysis/spotlight/story_first/clarksdale_edits.md. Waiting on Eric to close Step 1 and accept edits by number. Target publish Mon. Dec. 7.
- 2026-12-06 Key measures note on unemployment (ACS 2020-2024 five-year average incl. COVID years, runs higher than BLS monthly) added under the table in all 10 spotlights (Eric). Five city posts re-pushed to their Prismic drafts in the Migration Release with updated 2026-12-07 08:00 EST; no correction notice (Eric).
- 2026-12-06 spotlight-clarksdale: Eric accepted edits 1-11 (and 12); all applied to POST.md (locator map, 1930 tenure from the farm census, sharecropper chart, Lemann bracket removed, population by race, land vs jobs, jobs by industry, hospital sentence, method bullets; old map and county population chart retired). Step 1 still open (Eric).
- 2026-12-06 Eric: Clarksdale reads as assembled pieces; build all five rural posts story-first and show him the most connected one for Monday. Done: analyses, locator maps and one-spine rewrites in posts/<slug>/POST_v2.md for all five (Claude's tie-outs: Clarksdale 65/65, Clarksville 61/61, McDowell 50/50, Owsley 58/58 with NASS tobacco, Pine Ridge 40/40). Blind reader ranked Owsley first (readiness 8/10), then Pine Ridge, Clarksdale, McDowell, Clarksville. Owsley reader fixes applied; independent tie-out on Owsley running. All five stay in Step 1.
- 2026-12-06 Eric picked McDowell County for Monday (POST_v2). Accepted title/subtitle edits 1-2, flood passages cut, closing work-rules section (Eric's ask), and McDowell edits 1-9 (Pocahontas coal and steel; why U.S. Steel needed less of it: steel and coke decline, imports, minimills, best Gary coal mined out; jobs outside mining fell; method notes). Independent tie-out #1 all values match, text fixes applied; tie-out #2 on the steel material running. Step 1 still open.
- 2026-12-06 NEJM Sommers 2019 verified from Eric's PDF (kept local, git-excluded). Flint edit 1 accepted: 95% wording matched to the article; Flint re-pushed to its Prismic draft (Migration Release, updated 2026-12-07 08:00 EST). Same sentence added to Owsley and McDowell. Owsley independent tie-out fixes applied (ad60526).
- 2026-12-06 spotlight-mcdowell-county: Eric accepted tie-out wording edits 10-14 and closed Step 1 ("much better shape now"). POST_v2 became POST.md. Step 2a opened.
- 2026-12-06 spotlight-mcdowell-county: edit 15 accepted (life expectancy lowest 1% of counties, lowest in WV). Eric asked for a vacancy-over-time chart: new analysis, Step 1 reopened until its independent tie-out.
- 2026-12-07: Eric accepted McDowell edits 16-17 (vacancy over time chart and method bullet); applied, tie-out 97/97; Step 1 closed.
- 2026-12-07: Eric accepted photo edits 18-23 (not yet applied; he is mid-edit in POST.md). 2a confirmed by moving to 2b.
- 2026-12-07: Eric accepted 24-33 (look-over, 65+, SNAP stores, work-rules paragraph restored); applied; tie-out 97/97.
- 2026-12-07: Eric accepted 34-35 (mostly underground; Gary No. 2 sealed 1999); applied.
- 2026-12-07: Eric accepted 36-37 (1950 jobs, pre-1970 job loss); applied.
- 2026-12-07: Eric confirmed on the SSA 2026 Trustees highlights page: OASI depleted Q4 2032, 78% of scheduled benefits payable (pasted passage).
- 2026-12-07: Eric accepted 38-42 and closed Step 1. 2b complete (Eric's pass + Claude look-over 24-42). Next 2c.
- 2026-12-07 spotlight-mcdowell-county: 2c opened. Importer convert-only: 106 blocks; blocked by linked photo captions and 595-char locator alt. Edits 43-48 proposed.
- 2026-12-07 spotlight-mcdowell-county: Eric accepted 2c edits 43-48; 2c confirmed (Eric moved to 2d). 2d opened; hero check passes.
- 2026-12-07 spotlight-mcdowell-county: 2d confirmed (Eric moved to 2e). 2e opened; SEO edits 49-51 proposed.
- 2026-12-07 spotlight-mcdowell-county: 2e confirmed (edits 49-51). 2f: date/time set to 2026-12-07 07:30 CST; dry run clean (78 slices, 15 images); created draft axan6hEAACsAfGlh in the Migration Release, tags and author empty.
- 2026-12-07 spotlight-mcdowell-county: Eric accepted edit 52 (new title: "McDowell County: A Case Study in What Happens to a Purpose-Built County When American Industry No Longer Needs It"). Title-only change; re-pushed to draft axan6hEAACsAfGlh, stayed at 2f (no 2b reopen).
- 2026-12-07 spotlight-mcdowell-county: 2f confirmed. 2g skipped (Eric: one email on all five rural posts Friday). Step 3 opened; SOCIAL.md drafted. Eric: no more social GIFs (low click rate); text and link only from now on.
- 2026-12-07 spotlight-mcdowell-county: Step 3 confirmed by Eric (SOCIAL.md, text and link only; optional LinkedIn first comment). Step 4 deferred to mid-December.
- 2026-12-07 spotlight-mcdowell-county: Eric chose to do Step 4 now (not deferred), 6-10 contacts. 4a list of 7 in OUTREACH.md.
- 2026-12-07 spotlight-mcdowell-county: 4a confirmed (1-4: Young, Culvyhouse, Allen, Kersey). 4b: 4 Gmail drafts saved, not sent; Kersey draft has no recipient.
- 2026-12-07 spotlight-mcdowell-county: Step 4 confirmed by Eric (4 outreach emails). Post complete.
- 2026-12-07 spotlight-mcdowell-county: LOC rights lines closed; Eric is fine with the photo credits as published.
- 2026-12-07 Eric dropped Owsley County from the series (too small, always small) and swapped in backup H, Helena-West Helena and Elaine (R030). Step 1 opened for spotlight-helena-elaine. Eric asked whether any rural manufacturing towns are on the list.
- 2026-12-07 spotlight-helena-elaine: 4-tract set (480201, Lee and Coahoma tracts dropped); analyses 1-8 built; metro/micro rank corrected to census counts (2nd in 2000-2010, 1st in 2010-2020). Textile check: notes T01-T05; Claude recommends Martinsville (T05).
- 2026-12-07 Eric (leaving): work up Martinsville and write and validate Helena, which should go 2026-12-08 if in good shape. Helena POST.md drafted, tie-out 98/98, Owsley removed from DATASETS/TIEOUT/SPOTLIGHTS; independent tie-out started. Martinsville Step 1 running on a branch.
- 2026-12-07 spotlight-helena-elaine: independent tie-out done (140/151 first pass; 4 fixes and 5 wording changes applied; 2 series-wide items flagged for Eric). Claude's tie-out 99/99. Ready for Eric's review to close Step 1.
- 2026-12-07 spotlight-helena-elaine: schools and police section added (bridge photo cut); census terms removed; Moore defendants named; EJI line on no white prosecutions added; history edits independently tied out. Eric confirmed the title and the 2026-12-08 07:30 Central slot.
- 2026-12-07 spotlight-helena-elaine: step 1 done. Eric kept the U.S. tract life expectancy (78.7) and chart 04's "10.6 years" as they are, approved the schools and police section, removed the opinion section, and moved to 2b; he edits early 2026-12-08.
- 2026-12-08 spotlight-helena-elaine: Eric's 2b edits in; Claude's look-over (13 edits) accepted. New analysis (scripts 99gn SNAP, 99go access) reopens Step 1; Claude's tie-out 145/145; independent tie-out running.
- 2026-12-08 spotlight-helena-elaine: independent tie-out of the new numbers, 9/9 pass; SNAP 2022 drop sentence added; Claude's tie-out 146/146. Step 1 and 2b done; 2c started.
- 2026-12-08 spotlight-helena-elaine: 2c slice breakdown done (112 blocks, all checks clean); Eric moved back to 2b for one more read-through. 2c to be re-run after his edits.
- 2026-12-08 spotlight-helena-elaine: Lake View distance and War Department edits independently tied out; 2b and 2c done (Eric). 2d started: hero from LOC 2017781875.
- 2026-12-08 spotlight-helena-elaine: 2d done (hero LOC 2017781875); 2e done (meta title, description, keywords, Clarksdale link); time set to 06:45 ET. 2f: pushed to Prismic as draft axfqoxEAAC4AO3K6, Migration Release.
- 2026-12-08 spotlight-helena-elaine: 2f done; 2g skipped for the end-of-week email (Eric). Step 3: SOCIAL.md written (X, Bluesky, LinkedIn).
- 2026-12-08 spotlight-helena-elaine: step 3 done (Eric). Step 4 deferred to another day. Eric moved to the next post.
- 2026-12-08 Eric picked spotlight-pine-ridge as the next post. Claude's tie-out 40/40; independent tie-out started; Black Hills award sources saved (pineridge_verify.md).
- 2026-12-08 spotlight-pine-ridge: edits 1-7 (award not taken, causal line cut, SNAP, Vachon 1940 hero and boardwalk photos, sentence move) and independent tie-out edits 8-17 (gunnery range gap explained, citations, quote endings, poverty 55%, 1990 dip, Martin tract) accepted and applied. Tie-out 48/48.
- 2026-12-08 spotlight-pine-ridge: edits 18-20 accepted and applied (farm section, population by race, Star Comes Out quote); tie-out 51/51. H1-H4 built (99fg: IHME liver deaths and drinking, CHR 2026 overdoses and alcohol driving deaths; emergencies and 2023 policing ruling sourced). CDC county overdose model dropped (fixed ratio to U.S.). Edits 21-22 proposed. Independent tie-out of race and health work still to run.
- 2026-12-08 spotlight-pine-ridge: edits 21-28 accepted and applied (growth and poverty; liver, overdoses, treaty and policing; methods bullets; independent tie-out wording fixes). Independent tie-out of race and health 37/37 pass. Claude tie-out 71/71. Step 1 ready to close.
- 2026-12-07 spotlight-martinsville-henry: drafted on branch worktree-agent-a68a7006d8815aaa8 (not merged), Claude's tie-out 156/156; independent tie-out running. Open for Eric: photo (no usable LOC photo except a Dutch Inn motel shot), life expectancy in the table (tract 73.0 vs. county figures), date placeholder 2026-12-14, own slot or swap.
- 2026-12-07 spotlight-martinsville-henry: independent tie-out 156/157 (only miss: series-wide U.S. tract life expectancy 78.7 vs. 78.6); 6 wording/source fixes applied on the branch; Claude's tie-out 157/157. Branch has a 107 MB commit of raw downloads in its history (untracked in the next commit); squash-merge it to keep main clean.
- 2026-12-07 Idea on hold (Eric): Arkansas vs. Mississippi Delta Medicaid contrast. Quick, not tied out, ACS 5-yr B27010 uninsured 19-64, 2009-13 to 2020-24: Phillips 28.6 to 12.6, Lee 33.0 to 10.3, Coahoma 29.7 to 20.2, Tunica 33.4 to 22.6, Bolivar 27.4 to 15.9; AR 24.9 to 12.8, MS 24.9 to 16.4. MS has not expanded (bills died in the 2026 session). Descriptive only, no causal claim. Would need a script, tie-out rows and an independent check.
- 2026-12-09 spotlight-pine-ridge: step 1 done (Eric). POST_v2.md promoted to POST.md; tie-out 71/71 against it. 2b opened: Eric reads through and writes his opinion section.
- 2026-12-09 spotlight-pine-ridge: terms aligned at Eric's request (Native American in place of American Indian outside source categories; charts 01d and 05 redrawn); tie-out 71/71.
- 2026-12-09 spotlight-pine-ridge: "Sioux nations" now "Lakota, Dakota and Nakota nations" (Eric), sourced to the 2020 proposed Sioux Nation Black Hills Act; tie-out 71/71.
- 2026-12-09 spotlight-pine-ridge: 1851 Senate change dated (May 24, 1852, eight months later; UNL Treaties Portal citing the Senate Journal). Tie-out 71/71.
- 2026-12-09 spotlight-pine-ridge: back to Step 1 (Eric): rebuild all charts in the new design (CHARTS.md, d4tp_chart_style). Step 1 and 2b stale.
- 2026-12-09 spotlight-pine-ridge: all 10 charts rebuilt in the new design (scripts/99fh_charts_v2_pineridge.py) into images/v2/ with CSV and meta.json each; old charts kept; waiting on Eric's review.
- 2026-12-09 spotlight-pine-ridge: Eric approved the new charts and accepted edits 1-2 (alt-text colors; titles under 60 characters). New charts moved into images/ with CSV and meta.json; bold title line above each chart in POST.md until the site has a chart-title field; old scripts now draw to images/old-style (ignored). Tie-out 71/71. Independent tie-out of the rebuilt charts next.
- 2026-12-09 spotlight-pine-ridge: chart titles switched from bold lines to #### headings (heading4 in Prismic), Eric's call. Check the look in the 2f preview.
- 2026-12-09 spotlight-pine-ridge: independent tie-out of the rebuilt charts: 179/179 values match. Look and label fixes applied (06 axis back to 0-70%, 01c labels, overlaps, captions, CSV dates, 01c alt). Three wording edits to Eric (02b title, 05 title, 00b alt).
- 2026-12-09 spotlight-pine-ridge: chart tie-out wording edits 1-3 accepted and applied (02b and 05 titles; 00b alt). Step 1 ready to close.
- 2026-12-09 spotlight-pine-ridge: step 1 done (Eric), cleared from Stale. 2b opened: Eric's read-through.
- 2026-12-09 spotlight-pine-ridge: 2b edit 4 accepted and applied (Senate 'unilaterally'; tribes asked to accept, all but the Crow did; Dictionary of American History added).
- 2026-12-09: spotlight-pine-ridge: Eric's 2b edits and opinion section in; his look-over edits 1-16 accepted and applied (farm jobs intro, chart 05 cut to three rows, per-acre gap explained, hired-labor line cut, charts 01d and 02b cut, poverty chart 08 added, life expectancy comparability note, police funding follow-up, opinion blanks filled). Claude's tie-out 69/69. Independent tie-out of the new work started; post stays in Step 1 until it is done.
- 2026-12-09 spotlight-pine-ridge: tie-out wording edits 17-18 accepted and applied ($105 million; simple-interest source link). Claude's tie-out 69/69.
- 2026-12-09 spotlight-pine-ridge: edit 19 applied (heading 'The land is taken'). Step 1 done (Eric), cleared from Stale; back to 2b.
- 2026-12-09 spotlight-pine-ridge: edit 20 applied (1851 amendment: goods held until chiefs signed; Crow line dropped, Crows signed 1854). Tie-out 71/71.
- 2026-12-09 spotlight-pine-ridge: context edits 21-27 accepted and applied (1876 rations law and 1877 taking; 1889 act and ration cut; Wounded Knee lead-up and 1990 resolution; allotment; gunnery range notice and pay; Whiteclay; physician promise). Source texts saved in analysis/spotlight/sourced/pineridge_context/. Tie-out 87/87.
- 2026-12-09 spotlight-pine-ridge: edits 28-32 accepted and applied (Babbitt in place of $12.30; Bennett County 1910 wording; 'Sioux' as a plain noun replaced; opinion section readability pass). Tie-out 87/87.
- 2026-12-09 spotlight-pine-ridge: Eric's line 'and continue to suffer' added to the opinion close.
- 2026-12-09 spotlight-pine-ridge: edit 33 applied (why the agent asked for troops: Ghost Dance not a war dance). Tie-out 90/90.
- 2026-12-09 spotlight-pine-ridge: step 2b done (Eric). 2c opened: slice markup; Eric asked for a careful check of the new chart layout.
- 2026-12-09 spotlight-pine-ridge: 2c check: 108 blocks; all 9 chart titles and alt texts match their meta files; chart 08 CSV now stores two decimals (independent tie-out note). PNG unchanged.
- 2026-12-09 spotlight-pine-ridge: step 2c done (Eric). 2d opened.
- 2026-12-09 spotlight-pine-ridge: step 2d done (Eric; hero kept as the 1940 Vachon photo). 2e opened.
- 2026-12-09 spotlight-pine-ridge: 2e SEO accepted and written (meta title with Eric's comma, description, 8 keywords, Article schema, link to West Baltimore post).
- 2026-12-09 spotlight-pine-ridge: step 2e done (Eric). 2f opened.
- 2026-12-09 spotlight-pine-ridge: 2f: pushed to Prismic as draft axlnDBIAAC0AqNBc in the Migration Release (91 slices, 11 images incl. hero; tags and author empty). --verify needs a read token not in .env.
- 2026-12-09 spotlight-pine-ridge: date set to 2026-12-09, time 09:45 ET (Eric); draft axlnDBIAAC0AqNBc updated.
- 2026-12-09 spotlight-pine-ridge: edit 34, new title 'Pine Ridge: Broken Promises, Deep Poverty and Some of the Shortest Lives in America'; draft updated.
- 2026-12-09 spotlight-pine-ridge: boardwalk photo cropped to 1100x825 (top of the frame), Eric; re-uploaded, draft updated.
- 2026-12-09 spotlight-pine-ridge: step 2f done (Eric). 2g skipped (Eric). Step 3 opened: social posts drawn from Eric's opinion section.
- 2026-12-09 spotlight-pine-ridge: step 3 done (Eric). 4a opened.
- 2026-12-09 spotlight-pine-ridge: 4a done (Eric confirmed 1-7, 10-14). 4b: 12 Gmail drafts saved; 10-14 carry Eric's corrections line.
- 2026-12-09 spotlight-pine-ridge: step 4b done (Eric). Post complete.
- 2026-12-09 spotlight-martinsville-henry: Eric picked it as the next post. Branch squash-merged onto main (conflicts in .gitignore, DATASETS.md, TIEOUT.md resolved); tie-outs after merge: Martinsville 157/157, Pine Ridge 90/90, Helena 149/149. Step 1 continues.
- 2026-12-09 spotlight-martinsville-henry: Eric approved the new chart designs; 11 charts swapped in, titles as #### headings, locator alt colors updated; old scripts draw into images/old-style. Tie-out 157/157. Why-check research running (data agent done: labor force drop mostly population loss and aging; 2020 crossing of payments over wages depends on pandemic relief; earlier unemployment peak 10.5% in 2002).
- 2026-12-09 spotlight-martinsville-henry: Eric accepted why-check edits 1-16 and the combined age chart; applied. Tie-out 186/186; independent tie-out all pass, one fix (CMS city/county split starts January 2023). Eric accepted: replaces Clarksville as pick 10 (Clarksville to backups as L), keep tract life expectancy 73.0, no body photo, publish 2026-12-14.
- 2026-12-09 spotlight-martinsville-henry: Eric accepted edits 17-19 (care jobs, aide charts 10-aides and 10b-aide-pay, nursing homes) and the edit 17 wording change ("Jobs in services for..." instead of "businesses"). Tie-out 211/211; independent tie-out of the care numbers running.
- 2026-12-10 spotlight-martinsville-henry: OEWS link fixed with the URL Eric supplied (data.bls.gov/oes/#/area/5100001/2025); area list confirmed by Eric. Step 1 done (Eric). Next: 2a.
- 2026-12-10 spotlight-martinsville-henry: step 2a opened. POST.md already in the series layout from Step 1; waiting on Eric's opinion section draft.
- 2026-12-10 spotlight-martinsville-henry: Eric cut the "Not everyone could get these jobs" paragraph (1920 mill workers, Gov. Stanley, school integration) from the sweatshirt section; it broke the flow. Its four sources removed from DATASETS.md. Tie-out 211/211.
- 2026-12-10 spotlight-martinsville-henry: Eric: first section is the heyday only. DuPont paragraph split (start and 1970s peak of 4,600 workers stay; 1996-1998 decline moved to "The factory jobs left"); county population chart and paragraph moved to the end of "The factory jobs left".
- 2026-12-10 spotlight-martinsville-henry: Eric accepted edit 1 (population growth 1900-1980 sentence added to the heyday section).
- 2026-12-10 spotlight-martinsville-henry: Eric accepted edits 2 and 3 and asked for the heyday section as a bulleted list of employers (point: a factory hub with many employers, not a one-company town). Section rebuilt: intro, 8 employer bullets, sweatshirt-capital quote and population growth. Tie-out 217/217.
- 2026-12-10 spotlight-martinsville-henry: Eric: keep the original Pannill/Bassett-Walker paragraph, bullets for the other employers. Done (6 bullets: American, Fieldcrest, Tultex, DuPont, Bassett Furniture, Hooker and Stanley). Tie-out 217/217.
- 2026-12-10 spotlight-martinsville-henry: back to Step 1 (Eric): pull a clothing price series. CPI-U apparel (CUUR0000SAA) goes back to 1913; chart 06b-prices, 1990 = 100: clothing +6%, all items +146% to 2025. Not in the post until Eric accepts the edit. Nothing stale (2a was not confirmed).
- 2026-12-10 spotlight-martinsville-henry: independent tie-out of 06b-prices: 17/17 pass, no number differences; two wording fixes applied (alt label, quality caveat).
- 2026-12-10 spotlight-martinsville-henry: Eric asked for the factory jobs peak on the population chart; dotted line at 1987 (from jobs_martinsville.csv) added to 01b-county-population, caption and alt updated. Tie-out 217/217.
- 2026-12-10 spotlight-martinsville-henry: Eric accepted edit 4 (clothing prices paragraph and chart 06b-prices after the U.S. jobs chart). Tie-out checks added.
- 2026-12-10 spotlight-martinsville-henry: Step 1 done again (Eric). Next: 2a.
- 2026-12-10 spotlight-martinsville-henry: step 2a opened (again). POST.md already in the series layout; waiting on Eric's opinion section draft.
- 2026-12-10 spotlight-martinsville-henry: opinion heading set to "People are not Percentages" (Eric); Warsh page 10 quote placed at the top of the section, verbatim against the transcript. Rest of the section waits on Eric's text.
- 2026-12-10 spotlight-martinsville-henry: Eric accepted edit 5: Warsh Dec. 9, 2026 quote (page 2, "a testament to economic strength") replaces the Sept. 16 quote. Transcript is PRELIMINARY; recheck against the final before 2f.
- 2026-12-10 spotlight-martinsville-henry: step 2a done (Eric). Step 2b opened.
- 2026-12-10 spotlight-martinsville-henry: 2b look-over edits 6-25 accepted by Eric and applied (Dec. 9 quote in intro with link; furniture duties shortened into the Stanley paragraph, "That year" fixed to 2010; B23001 folded into one clause; care-jobs geography stated; Medicaid work-rule history (CRS) and 34% upper bound; tax sentence moved to opinion with IRS source; opinion typos). SSA pages returned 403; IRS Topic 751 used instead. Tie-out 223/223. 
- 2026-12-10 spotlight-martinsville-henry: Eric's three D4TP report links added in the opinion section; no brackets left.
- 2026-12-10 spotlight-martinsville-henry: Eric accepted closing readability edits 26-32 (includes fix of "that were have not been").
- 2026-12-10 spotlight-martinsville-henry: closing links to the McDowell and Helena-Elaine posts (Clarksdale not yet published).
- 2026-12-10 spotlight-martinsville-henry: Eric accepted edit 33, new section header "Care jobs grew, but they pay less" before the care jobs paragraph.
- 2026-12-10 spotlight-martinsville-henry: Eric accepted edit 34 (local QCEW pay chart 10a-care-pay after the first care paragraph, replacing regional OEWS chart 10b-aide-pay) and edits 35-37 (text explaining QCEW counts by business type, OEWS by occupation, regional medians vs. local averages). Tie-out 222/222.
- 2026-12-10 spotlight-martinsville-henry: Eric accepted edit 38 (income paragraph: "But the gap had been closing for decades..."). Tie-out 222/222.
- 2026-12-10 spotlight-martinsville-henry: Eric removed the nursing home paragraph (CMS beds and occupancy); its 6 checks, the How we built this note and the DATASETS CMS nursing home source removed. Tie-out 216/216.
- 2026-12-10 spotlight-martinsville-henry: step 2b done (Eric confirmed). Next: 2c.
- 2026-12-10 spotlight-martinsville-henry: step 2c opened; added the missing 5px spacer under "Care jobs grew, but they pay less". Importer: 151 blocks, 15 images, no alt-text errors; hero pending 2d.
- 2026-12-10 spotlight-martinsville-henry: step 2c done (Eric confirmed). Next: 2d.
- 2026-12-10 spotlight-martinsville-henry: step 2d opened. loc.gov returned a bot check, so no fetch; Wikimedia Commons searched, no strong public-domain fit (DuPont postcard 1500px and CC BY; Novelty factory photo is a renovated building). Asked Eric to download a Highsmith photo from LOC.
- 2026-12-10 spotlight-martinsville-henry: 2d hero. Eric's LOC photo (LCCN 2015632127) is New Martinsville, WV, not Martinsville, VA; deleted at his request. Hero is chart 07-jobs via hero pad (1680x1080, 8% padding); source kept as images/spotlight-martinsville-henry-hero-source.png; hero_alt 316 characters; hero check ok.
- 2026-12-10 spotlight-martinsville-henry: step 2d done (Eric confirmed). Next: 2e.
- 2026-12-10 spotlight-martinsville-henry: 2e opened. Description numbers checked against the post; keywords 8; schema Article. Eric accepted edit 39 (meta title "Martinsville, VA: Sweatshirts, Lost Jobs and Unemployment", 57 characters).
- 2026-12-10 spotlight-martinsville-henry: step 2e done (Eric). 2f: Warsh quote matches the Dec. 9 transcript verbatim (still PRELIMINARY). Dry run clean (151 blocks, 117 slices, 16 images); created draft axr0TxEAACsAbe6H in the Migration Release, tags and author empty, date 2026-12-14.
- 2026-12-10 spotlight-martinsville-henry: 2f. Eric asked for a downtown hero and a 2026-12-10 2:00 pm ET date. Hero now "Uptown Martinsville VA.jpg" (Wikimedia Commons, David Reynolds, 2010, CC BY-SA 3.0), hero fit center crop; source kept as images/spotlight-martinsville-henry-hero-source.jpg; credit bullet added to How we built this; new hero_alt (396 characters). Updated draft axr0TxEAACsAbe6H in the Migration Release (152 blocks, 117 slices); tags and author empty; datePublished 2026-12-10T14:00:00-05:00.
- 2026-12-10 spotlight-martinsville-henry: step 2f done (Eric confirmed). Next: 2g.
- 2026-12-10 Step 1 opened: Puerto Rico rural spotlight (Eric). Economic side from the Puerto Rico Community Survey (ACS tables, tract level); rural by RUCA 2020 (981 Puerto Rico tracts in the file); health is the gap (no PLACES, CHR or USALEEP coverage), to be filled at municipio level and stated plainly in the post.
- 2026-12-10 spotlight-puerto-rico: plan approved. 99pra fetched ACS 2020-2024 tract tables for Puerto Rico (981 tracts; 2015-2019 B23025, 945). 99prb income screen: 914 tracts pass population/group-quarters filters; 860 (94%) are bottom 20% nationally on median household income; all 74 rural and 42 micropolitan tracts qualify. 20 rural and 10 micropolitan neighborhoods of 1,500+ people, nearly all below the 1st national percentile on income, so health (municipio level, 99prc) will decide the shortlist. Municipio population 2000-2020 is in county_pop_2000_2020.csv; 1900-1990 needs a Puerto Rico source (NBER cencounts has none).
