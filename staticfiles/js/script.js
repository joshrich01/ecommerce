const products = Array.from({ length: 50 }, (_, i) => ({
    id: i + 1,
    name: `Product ${i + 1}`,
    price: (10 + i).toFixed(2),
    image: `https://picsum.photos/seed/${i + 1}/300/200`
}));

const productList = document.getElementById("product-list");
const cartButton = document.getElementById("cart-button");
const cartSidebar = document.getElementById("cart-sidebar");
const closeCart = document.getElementById("close-cart");
const cartItemsList = document.getElementById("cart-items");
const cartTotal = document.getElementById("cart-total");
const cartCount = document.getElementById("cart-count");

let cart = [];

function renderProducts() {
    productList.innerHTML = products.map(p => `
        <div class="product">
            <img src="${p.image}" alt="${p.name}">
            <h3>${p.name}</h3>
            <p>$${p.price}</p>
            <button onclick="addToCart(${p.id})">Add to Cart</button>
        </div>
    `).join('');
}

function addToCart(id) {
    const item = products.find(p => p.id === id);
    cart.push(item);
    updateCart();
}

function updateCart() {
    cartItemsList.innerHTML = cart.map(i => `<li>${i.name} - $${i.price}</li>`).join('');
    const total = cart.reduce((sum, i) => sum + parseFloat(i.price), 0);
    cartTotal.textContent = `Total: $${total.toFixed(2)}`;
    cartCount.textContent = cart.length;
}

cartButton.onclick = () => cartSidebar.classList.add("visible");
closeCart.onclick = () => cartSidebar.classList.remove("visible");

renderProducts();
