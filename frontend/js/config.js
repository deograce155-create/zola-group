const isLocalHost = ["127.0.0.1", "localhost"].includes(location.hostname);
window.ZOLA_API = isLocalHost ? "http://127.0.0.1:8000/api" : "./data";

const apiBase = window.ZOLA_API;
const money = value => new Intl.NumberFormat("fr-FR", { maximumFractionDigits: 2 }).format(Number(value)) + " $";
const placeholderImage = "https://placehold.co/600x400/f1f4f8/0b2b50?text=ZOLA+GROUP";

function resolveAssetUrl(url) {
  if (!url) return placeholderImage;
  if (url.startsWith("http://") || url.startsWith("https://")) return url;
  const prefix = location.pathname.includes("/pages/") ? "../" : "./";
  return prefix + url.replace(/^\/+/, "");
}

async function apiGet(path) {
  if (isLocalHost) {
    const response = await fetch(`${apiBase}${path}`);
    if (!response.ok) throw new Error("Impossible de charger les données du catalogue.");
    return response.json();
  }

  // Mode statique (GitHub Pages)
  const cleanPath = path.replace(/^\/+/, "").replace(/\/+$/, "");
  const [resource, query] = cleanPath.split("?");
  const baseDataPath = location.pathname.includes("/pages/") ? "../data" : "./data";
  const fileResource = resource.startsWith("products/") ? "products" : resource;

  const response = await fetch(`${baseDataPath}/${fileResource}.json`);
  if (!response.ok) throw new Error("Impossible de charger les données du catalogue.");
  let items = await response.json();

  if (query && Array.isArray(items)) {
    const params = new URLSearchParams(query);
    if (params.get("is_featured") === "true") items = items.filter(i => i.is_featured);
    if (params.get("category")) items = items.filter(i => i.category_slug === params.get("category"));
    if (params.get("subcategory")) items = items.filter(i => i.subcategory_slug === params.get("subcategory"));
  }

  if (resource.startsWith("products/") && Array.isArray(items)) {
    const slug = resource.split("/")[1];
    const found = items.find(i => i.slug === slug);
    if (!found) throw new Error("Produit introuvable.");
    return found;
  }

  return items;
}