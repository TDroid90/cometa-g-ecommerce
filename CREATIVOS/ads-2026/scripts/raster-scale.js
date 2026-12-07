const { Resvg } = require("@resvg/resvg-js");
const fs = require("fs");
const path = require("path");
const ROOT = path.resolve(__dirname, "..");
const [svgRel, outRel, scaleArg] = process.argv.slice(2);
const scale = Number(scaleArg || 1);
const FONTS = ["Inter-Regular.ttf","Inter-Medium.ttf","Inter-SemiBold.ttf","Inter-Bold.ttf","Inter-ExtraBold.ttf","Inter-Black.ttf"]
  .map((f) => path.join(ROOT, "assets", "fonts", "static", f));
let svg = fs.readFileSync(path.join(ROOT, svgRel), "utf8");
const m = svg.match(/<svg[^>]*width="(\d+)"[^>]*height="(\d+)"/);
if (!m) throw new Error("no width/height");
const w = Number(m[1]), h = Number(m[2]);
svg = svg.replace(`width="${w}"`, `width="${Math.round(w*scale)}"`).replace(`height="${h}"`, `height="${Math.round(h*scale)}"`);
const resvg = new Resvg(svg, { font: { fontFiles: FONTS, loadSystemFonts: false, defaultFontFamily: "Inter" } });
fs.writeFileSync(path.join(ROOT, outRel), resvg.render().asPng());
console.log(outRel, resvg.width + "x" + resvg.height);
