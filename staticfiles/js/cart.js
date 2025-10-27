// Frontend script for products, cart, and API interaction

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

// Render products on page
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

// Add to cart (frontend + backend API)
async function addToCart(id) {
  const item = products.find(p => p.id === id);
  if (!item) return;

  // Add locally first
  cart.push(item);
  updateCart();

  // Send to Django backend API
  try {
    const response = await fetch('http://127.0.0.1:8000/api/orders/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        product: item.id,
        quantity: 1,
        price: item.price
      }),
    });

    if (response.ok) {
      const data = await response.json();
      console.log('✅ Order saved to backend:', data);
    } else {
      console.warn('⚠️ Backend rejected order:', await response.text());
    }
  } catch (error) {
    console.error('❌ Network error while posting order:', error);
  }
}

// Update cart sidebar
function updateCart() {
  cartItemsList.innerHTML = cart
    .map(i => `<li>${i.name} - $${i.price}</li>`)
    .join('');
  const total = cart.reduce((sum, i) => sum + parseFloat(i.price), 0);
  cartTotal.textContent = `Total: $${total.toFixed(2)}`;
  cartCount.textContent = cart.length;
}

// Cart sidebar toggle
cartButton.onclick = () => cartSidebar.classList.add("visible");
closeCart.onclick = () => cartSidebar.classList.remove("visible");

// Initial render
renderProducts();
