document.addEventListener("DOMContentLoaded", async () => {
  const container = document.querySelector("#products");
  if (!container) return;
  const search = document.querySelector("#search");
  const category = document.querySelector("#category-filter");
  const stock = document.querySelector("#stock-filter");
  const sort = document.querySelector("#sort");
  let allProducts = [];
  try {
    const [products, categories] = await Promise.all([apiGet("/products/"), apiGet("/categories/")]);
    allProducts = products;
    categories.forEach(c => category.insertAdjacentHTML("beforeend", `<option value="${c.slug}">${c.name}</option>`));
    const params = new URLSearchParams(location.search);
    if (params.get("category")) category.value = params.get("category");
    render();
  } catch(e) { container.innerHTML = `<p class="empty">${e.message} Vérifie que le serveur Django fonctionne.</p>`; }
  function render() {
    let list = allProducts.filter(p =>
      (!search.value || `${p.name} ${p.short_description}`.toLowerCase().includes(search.value.toLowerCase())) &&
      (!category.value || p.category_slug === category.value) &&
      (!stock.value || p.stock_status === stock.value)
    );
    const [key, direction] = sort.value.startsWith("-") ? [sort.value.slice(1), -1] : [sort.value, 1];
    list.sort((a,b) => key === "price" ? (Number(a.price)-Number(b.price))*direction : String(a[key] || "").localeCompare(String(b[key] || ""))*direction);
    document.querySelector("#result-count").textContent = `${list.length} produit(s)`;
    container.innerHTML = list.length ? list.map(productCard).join("") : '<p class="empty">Aucun produit ne correspond à ces filtres.</p>';
  }
  [search, category, stock, sort].forEach(el => el.addEventListener("input", render));
});


