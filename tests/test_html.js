// Golden tests for the converter embedded in an index.html file.
// Usage: node test_html.js <path-to-index.html>
// The engine is the code between "const LIGHT_SKIP" and "const esc" in the page's script.
const fs = require("fs");
const path = require("path");

const htmlPath = process.argv[2] || path.join(__dirname, "..", "index.html");
const html = fs.readFileSync(htmlPath, "utf8");
const start = html.indexOf("const LIGHT_SKIP");
const end = html.indexOf("const esc");
if (start < 0 || end < 0) { console.error("engine markers not found in " + htmlPath); process.exit(2); }
const engine = html.slice(start, end) + "\nreturn convert;";
const convert = new Function(engine)();

const cases = JSON.parse(fs.readFileSync(path.join(__dirname, "..", "spec", "cases.json"), "utf8"));
let failed = 0;
for (const c of cases) {
  const got = convert(c.input, c.mode === "light");
  if (got === c.expected) console.log("ok   " + c.name);
  else {
    failed++;
    console.log("FAIL " + c.name + "\n  expected: " + JSON.stringify(c.expected) + "\n  got:      " + JSON.stringify(got));
  }
}
console.log((cases.length - failed) + "/" + cases.length + " passed");
process.exit(failed ? 1 : 0);
