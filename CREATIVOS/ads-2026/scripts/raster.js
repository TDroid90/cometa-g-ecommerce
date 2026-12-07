// Rasterise every SVG artboard in build/ to png/ at its exact pixel size.
const { Resvg } = require("@resvg/resvg-js");
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const BUILD = path.join(ROOT, "build");
const OUT = path.join(ROOT, "png");
const FONTS = [
  "Inter-Regular.ttf",
  "Inter-Medium.ttf",
  "Inter-SemiBold.ttf",
  "Inter-Bold.ttf",
  "Inter-ExtraBold.ttf",
  "Inter-Black.ttf",
].map((f) => path.join(ROOT, "assets", "fonts", "static", f));

fs.mkdirSync(OUT, { recursive: true });

for (const file of fs.readdirSync(BUILD).filter((f) => f.endsWith(".svg"))) {
  const svg = fs.readFileSync(path.join(BUILD, file), "utf8");
  const resvg = new Resvg(svg, {
    font: { fontFiles: FONTS, loadSystemFonts: false, defaultFontFamily: "Inter" },
    fitTo: { mode: "original" },
  });
  const png = resvg.render().asPng();
  const name = file.replace(/\.svg$/, ".png");
  fs.writeFileSync(path.join(OUT, name), png);
  console.log(name, resvg.width + "x" + resvg.height, png.length);
}
