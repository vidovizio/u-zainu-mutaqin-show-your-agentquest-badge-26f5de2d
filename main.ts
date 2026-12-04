#!/usr/bin/env node
/** main.ts — copy entry.png to MAKEFUN_OUTPUT_DIR or /output */

import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const srcPath = join(__dirname, "entry.png");
const destPath = join(outputDir, "entry.png");

if (!existsSync(srcPath)) {
  console.error(`Source not found: ${srcPath}`);
  process.exit(1);
}

mkdirSync(outputDir, { recursive: true });

const data = readFileSync(srcPath);

if (data.length > 1048576) {
  console.error(`File too large: ${data.length} bytes (max 1048576)`);
  process.exit(1);
}

writeFileSync(destPath, data);

const destData = readFileSync(destPath);
if (!destData.equals(data)) {
  console.error("Destination file does not match source");
  process.exit(1);
}

console.log(`Copied ${data.length} bytes to ${destPath}`);
