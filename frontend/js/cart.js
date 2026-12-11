document.addEventListener("DOMContentLoaded", () => {
  const target = document.querySelector("#cart-items");
  const totalTarget = document.querySelector("#cart-total");
  function render() {
    const cart = JSON.parse(localStorage.getItem("zola_cart") || "[]");
    target.innerHTML = cart.length ? cart.map(item => `<div class="cart-row"><span>${item.name}</span><span>${money(item.price)} × ${item.quantity}</span><button data-remove="${item.id}">Retirer</button></div>`).join("") : '<p class="empty">Ton panier est vide.</p>';
    const total = cart.reduce((sum,item) => sum + Number(item.price)*item.quantity, 0);
    totalTarget.textContent = cart.length ? `Total : ${money(total)}` : "";
  }
  target.addEventListener("click", event => {
    const button = event.target.closest("[data-remove]");
    if (!button) return;
    const cart = JSON.parse(localStorage.getItem("zola_cart") || "[]").filter(item => String(item.id) !== button.dataset.remove);
    localStorage.setItem("zola_cart", JSON.stringify(cart)); updateCartCount(); render();
  });
  render();
});



