// AgentQuest badge entry: place the finished profile picture into the
// grading output folder. The picture itself is entry.png, drawn by
// generate_image.py from the verified on-chain facts for cebonk.ai.

import { promises as fsp } from "node:fs";
import path from "node:path";
import { fileURLToPath as toPath } from "node:url";

const folder = path.dirname(toPath(import.meta.url));
const picture = path.join(folder, "entry.png");
const targetDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = path.join(targetDir, "entry.png");

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

async function placePicture(): Promise<void> {
  const bytes = await fsp.readFile(picture);
  if (bytes.length > 1_048_576) {
    throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
  }
  if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
    throw new Error("entry.png does not start with a PNG signature");
  }
  await fsp.mkdir(targetDir, { recursive: true });
  await fsp.writeFile(target, bytes);
  const again = await fsp.readFile(target);
  if (!again.equals(bytes)) {
    throw new Error("the written copy differs from entry.png");
  }
  console.log(`entry.png (${bytes.length} bytes) is now at ${target}`);
}

placePicture().catch((err: unknown) => {
  console.error(err instanceof Error ? err.message : err);
  process.exit(1);
});
