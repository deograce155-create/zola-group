function updateCartCount() {
  const cart = JSON.parse(localStorage.getItem("zola_cart") || "[]");
  const count = cart.reduce((sum, item) => sum + item.quantity, 0);
  document.querySelectorAll("#cart-count").forEach(el => el.textContent = count);
}
function addToCart(product) {
  const cart = JSON.parse(localStorage.getItem("zola_cart") || "[]");
  const existing = cart.find(item => item.id === product.id);
  if (existing) existing.quantity += 1;
  else cart.push({id: product.id, name: product.name, price: product.price, image: product.image_url, quantity: 1});
  localStorage.setItem("zola_cart", JSON.stringify(cart));
  updateCartCount();
  alert("Produit ajouté au panier.");
}
function pagePrefix() { return location.pathname.includes("/pages/") ? "" : "pages/"; }
function categoryCard(category) {
  return `<a class="category-card" href="${pagePrefix()}catalogue.html?category=${encodeURIComponent(category.slug)}">
    <img src="${resolveAssetUrl(category.image_url)}" alt="${category.name}">
    <h3>${category.name}</h3><p>${category.description || "Découvrez nos équipements."}</p></a>`;
}
function productCard(product) {
  return `<article class="product-card">
    <a href="${pagePrefix()}produit.html?slug=${encodeURIComponent(product.slug)}"><img src="${resolveAssetUrl(product.image_url)}" alt="${product.name}"></a>
    <h3><a href="${pagePrefix()}produit.html?slug=${encodeURIComponent(product.slug)}">${product.name}</a></h3>
    <p>${product.short_description || product.category_name || ""}</p>
    <div class="price">${money(product.price)}</div><div class="stock">${product.stock_label || ""}</div>
    <button class="small-btn" data-add="${product.id}">Ajouter au panier</button></article>`;
}
async function loadHome() {
  const categoriesEl = document.querySelector("#categories");
  const productsEl = document.querySelector("#featured-products");
  if (categoriesEl) {
    try { const data = await apiGet("/categories/"); categoriesEl.innerHTML = data.length ? data.map(categoryCard).join("") : '<p class="empty">Aucune catégorie publiée pour le moment.</p>'; }
    catch(e) { categoriesEl.innerHTML = `<p class="empty">${e.message}</p>`; }
  }
  if (productsEl) {
    try { const data = await apiGet("/products/?is_featured=true"); productsEl.innerHTML = data.length ? data.map(productCard).join("") : '<p class="empty">Aucun produit vedette pour le moment. Sélectionnez-en dans Django Admin.</p>'; }
    catch(e) { productsEl.innerHTML = `<p class="empty">${e.message}</p>`; }
  }
}
document.addEventListener("click", async event => {
  const button = event.target.closest("[data-add]");
  if (!button) return;
  try {
    const products = await apiGet("/products/");
    const product = products.find(item => String(item.id) === button.dataset.add);
    if (product) addToCart(product);
  } catch(e) { alert(e.message); }
});
document.addEventListener("DOMContentLoaded", () => { updateCartCount(); loadHome(); });