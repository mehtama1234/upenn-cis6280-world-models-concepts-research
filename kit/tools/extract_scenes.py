#!/usr/bin/env python3
"""Copy the boards' large explanatory drawings into kit/scenes/board/ as inline-SVG partials, unchanged.

Usage: python3 extract_scenes.py a=<project dir> b=<dir> c=<dir> d=<dir> e=<dir>

Taken as they are: shapes, colours, stroke widths, text. The only edits: fixed width/height dropped,
class="kit-scene" and data-scene added, ids prefixed with the scene name (so two scenes can share a page),
and every <text> numbered with data-l so `scenes.board(name, labels={n: "new words"})` can relabel it.
Colours stay as the boards' hex values; course.css maps them to tokens for the dark theme.
"""
import json, re, sys, html
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "scenes"
# canvas board svg-index name group
TABLE = """
a Sc4Chip 2 chip-layout device
a Sc1Device 1 finger-parts device
a PrSlide03 0 finger-parts-slide device
a Ch1CameraChallenge 0 camera-on-cable device
a Ch5HearingChallenge 0 hearing-aid device
a Ch4ConverterChallenge 0 memory-grid-converters device
a Ch3DatacentreA 7 gpu-weights-travel device
a RvTplConcept 2 crossbar-tile device
a PrSlide07 1 four-grids device
a Sc4Chip 3 row-voltage chart
a PrSlide12 2 row-follows-input chart
a An2Power 1 power-waterfall chart
a An3Timing 1 timing-ledger chart
a An3Timing 2 two-tracks chart
a VcCompare 0 products-scatter chart
a VcCompare 1 products-sorted chart
a PrSlide02 0 seven-steps steps
a PrSlide05 0 two-tracks-slide steps
a PcBigPicture 1 seven-steps-paths-back steps
a WsHowItWorks 17 seven-steps-row steps
a VcBridge 0 six-stages steps
a VcLadder 0 evidence-ladder steps
a VcTrace 0 trace-six-levels steps
a PcRipple 4 ripple-chain steps
a Cp0Map 0 case-map map
a Cp1Bars 0 case-bars chart
a VdFrameChip 0 frame-chip-zoom storyboard
a VdStoryboard 1 frame-v02-product-first storyboard
a VdStoryboard 2 frame-v03-parts storyboard
a VdStoryboard 3 frame-v04-power-bar storyboard
a VdStoryboard 4 frame-v05-two-tracks storyboard
a VdStoryboard 5 frame-v06-model-drops-in storyboard
a VdStoryboard 6 frame-v07-zoom-chip storyboard
a VdStoryboard 7 frame-v08-layout-draws storyboard
a VdStoryboard 8 frame-v09-blanks-targets storyboard
a VdStoryboard 9 frame-v10-twin-money storyboard
a VdStoryboard 10 frame-v11-does-not-fit storyboard
a VdStoryboard 11 frame-v12-converter-curve storyboard
a VdStoryboard 12 frame-v13-status storyboard
b As0Map 1 record-trail steps
b As0Map 2 what-exists steps
b As20Domains 1 breadth-wheel map
b As20Domains 2 field-map map
b As20Domains 12 cases-squares chart
b As20Domains 13 checker-tiles chart
b As19Insights 1 summary-built steps
b As19Insights 2 dot-strip chart
b As31TestPlan 1 blind-test-steps steps
b As2Landing 3 nine-steps-drafted steps
b As3Example 2 two-lattices device
c L2BatchOfOneScene 0 workshop-section place
c L2HandoverDay 0 metro-station-section place
c Answer1 0 three-goals-ground place
c FmtBeforeAfter 2 before-fabrication beforeafter
c FmtBeforeAfter 3 after-fabrication beforeafter
c FmtBeforeAfter 4 before-cooling beforeafter
c FmtBeforeAfter 5 after-cooling beforeafter
c FmtBeforeAfter 6 before-report beforeafter
c FmtBeforeAfter 7 after-report beforeafter
c FmtDay2028 1 day-0900 storyboard
c FmtDay2028 2 day-1100 storyboard
c FmtDay2028 3 day-1400 storyboard
c FmtDay2028 4 day-1600 storyboard
c FmtDay2028 5 day-next storyboard
c FmtSitePlan 0 site-plan-ten-stops map
c KeepFloorPlan 0 floor-plan map
c KeepTimeLapse 0 time-lapse-three-dates place
c AnlMarginFishbone 0 fishbone chart
c AnlPowersOfTen 0 powers-of-ten place
c AnlReuseChord 0 chord chart
c TechRadar 3 radar map
c L2FactoryFlow 7 reference-flow-seven-stops steps
c MetaRChess 0 chess-three-phases metaphor
c MetaRSnakesLadders 0 snakes-and-ladders metaphor
c MetaRFlywheel 0 two-sites-flywheel metaphor
c MetaTLoom 0 loom metaphor
c MetaTPAndID 0 p-and-id metaphor
c MetaTSingleLine 0 single-line-diagram metaphor
c MetaTTunnelBoring 0 tunnel-boring-cutaway metaphor
c MetaAWhyNowBridge 0 bridge-last-span metaphor
c MetaARentCrane 0 crane-for-hire metaphor
c MetaAOutcomesTree 0 tree-roots-branches metaphor
c MetaPSCurve 0 s-curve-site metaphor
c MetaPBorehole 0 borehole-log metaphor
c MetaQForecastCone 0 forecast-cone metaphor
c MetaQLever 0 lever-and-fulcrum metaphor
c MetaQLayerCake 0 city-layer-cake metaphor
c MetaRStepwell 0 stepwell-section metaphor
c MetaTReservoir 0 reservoir-and-canals metaphor
c MetaTLoadPath 0 load-path-building metaphor
c MetaBCentreGauge 0 rail-gauge-trains metaphor
c MetaAMarginRelay 0 relay-handovers metaphor
c MetaPSieve 0 sieve-stack metaphor
c MetaTBaseCamps 0 base-camps-mountain metaphor
c MetaRDabbawala 0 coded-lid-route metaphor
c Spine01Picture 0 as-built-over-design metaphor
c Spine08Picture 0 permit-to-work metaphor
d BgForces 0 six-forces-around map
d BgPatterns 0 nine-patterns-signals chart
d BgKit 16 real-vs-sim-by-task chart
d Main 4 tasks-by-stage chart
e Main 32 findings-stacked chart
e MmDecide 14 decision-timeline steps
e MmUnderstand 14 slope-chart chart
"""
NAMES = {"a": "house boards A", "b": "house boards B", "c": "house boards C", "d": "house boards D", "e": "house boards E"}

def main(args):
    dirs = dict(a.split("=", 1) for a in args)
    index, cache = [], {}
    for line in TABLE.strip().splitlines():
        key, board, idx, name, group = line.split()
        if key not in dirs: continue
        f = Path(dirs[key]) / f"{board}.dc.html"
        if not f.exists(): print("missing", f.name); continue
        if f not in cache: cache[f] = re.findall(r"<svg.*?</svg>", f.read_text(), flags=re.S)
        svg = cache[f][int(idx)]
        head, rest = svg.split(">", 1)
        lab = re.search(r'aria-label="([^"]*)"', head)
        lab = html.unescape(lab.group(1)) if lab else name.replace("-", " ")
        vb = re.search(r'viewBox="([^"]*)"', head).group(1)
        head = re.sub(r'\s(width|height|class|style|xmlns)="[^"]*"', "", head)
        head = head.replace("<svg", f'<svg class="kit-scene" data-scene="{name}"', 1)
        if "role=" not in head: head += f' role="img" aria-label="{html.escape(lab, quote=True)}"'
        ids = set(re.findall(r'\sid="([^"]+)"', rest))
        for i in sorted(ids, key=len, reverse=True):
            rest = re.sub(rf'(\sid=")({re.escape(i)})(")', rf'\g<1>{name}-\2\3', rest)
            rest = rest.replace(f"url(#{i})", f"url(#{name}-{i})").replace(f'href="#{i}"', f'href="#{name}-{i}"')
        n = [0]; labels = []
        def tag(m):
            n[0] += 1; labels.append(html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip())
            return f'<text data-l="{n[0]}"{m.group(1)}>{m.group(2)}</text>'
        rest = re.sub(r"<text([^>]*)>(.*?)</text>", tag, rest, flags=re.S)
        sizes = [float(x) for x in re.findall(r'font-size[=:]"?\s*([\d.]+)', rest)]
        d = OUT / "board"; d.mkdir(parents=True, exist_ok=True)
        (d / f"{name}.svg").write_text(head + ">" + rest + "\n")
        index.append({"name": name, "group": group, "file": f"board/{name}.svg", "viewBox": vb, "label": lab,
                      "source": f"{NAMES[key]} · {board}", "labels": labels, "min_text": min(sizes) if sizes else None})
    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n")
    print(len(index), "scenes", sum((OUT / i["file"]).stat().st_size for i in index) // 1024, "KB")

if __name__ == "__main__":
    main(sys.argv[1:])
