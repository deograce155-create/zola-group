document.addEventListener("DOMContentLoaded", async () => {
  const target = document.querySelector("#product-detail");
  const slug = new URLSearchParams(location.search).get("slug");
  if (!slug) { target.innerHTML = '<p class="empty">Aucun produit sélectionné. Retourne au catalogue.</p>'; return; }
  try {
    const product = await apiGet(`/products/${encodeURIComponent(slug)}/`);
    target.innerHTML = `<div class="detail-layout"><img class="detail-image" src="${product.image_url || placeholderImage}" alt="${product.name}"><div><span class="kicker">${product.category_name}</span><h1>${product.name}</h1><p>${product.short_description || ""}</p><div class="detail-price">${money(product.price)}</div><p>${product.stock_label}</p><p>${product.description || ""}</p><button class="btn" data-add="${product.id}">Ajouter au panier</button> <a class="btn" href="https://wa.me/243971234567?text=${encodeURIComponent("Bonjour, je souhaite des informations sur " + product.name)}">Commander sur WhatsApp</a></div></div>`;
  } catch(e) { target.innerHTML = `<p class="empty">${e.message}</p>`; }
});
