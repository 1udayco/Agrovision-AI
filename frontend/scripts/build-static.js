const fs = require("node:fs");
const path = require("node:path");

const root = path.resolve(__dirname, "..");
const output = path.join(root, "dist");
const apiUrl = (process.env.CROP_API_URL || "").replace(/\/+$/, "");

if (apiUrl) {
  const parsedUrl = new URL(apiUrl);
  if (parsedUrl.protocol !== "https:" && parsedUrl.hostname !== "localhost" &&
      parsedUrl.hostname !== "127.0.0.1") {
    throw new Error("CROP_API_URL must use HTTPS outside local development.");
  }
}

fs.rmSync(output, { recursive: true, force: true });
fs.mkdirSync(output, { recursive: true });
fs.copyFileSync(path.join(root, "index.html"), path.join(output, "index.html"));
fs.writeFileSync(
  path.join(output, "config.js"),
  `window.CROP_API_BASE_URL = ${JSON.stringify(apiUrl)};\n`,
);
