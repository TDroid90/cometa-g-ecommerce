import type { MetadataRoute } from "next";

// Herramientas SEO y scrapers que no aportan ventas y gastan CPU renderizando el catalogo.
const BLOCKED_BOTS = [
  "AhrefsBot",
  "SemrushBot",
  "SerankingBot",
  "MJ12bot",
  "DotBot",
  "PetalBot",
  "Bytespider",
  "Amazonbot",
  "DataForSeoBot",
  "BLEXBot",
  "SeznamBot"
];

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      { userAgent: BLOCKED_BOTS, disallow: "/" },
      { userAgent: "*", allow: "/", disallow: ["/api/", "/admin/", "/carrito", "/perfil"] }
    ]
  };
}
