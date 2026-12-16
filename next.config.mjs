import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));

/** @type {import('next').NextConfig} */
const nextConfig = {
  outputFileTracingRoot: __dirname,
  // Las paginas publicas se sirven desde el CDN 15 min: sin esto cada bot re-renderiza el catalogo entero.
  async headers() {
    return [
      {
        source: "/((?!api|admin|_next|checkout).*)",
        missing: [{ type: "header", key: "rsc" }],
        headers: [{ key: "Vercel-CDN-Cache-Control", value: "max-age=900, stale-while-revalidate=900" }]
      }
    ];
  },
  images: {
    remotePatterns: [
      { protocol: "https", hostname: "**" }
    ]
  }
};

export default nextConfig;
