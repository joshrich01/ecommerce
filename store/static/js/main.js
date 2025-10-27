document.addEventListener('DOMContentLoaded', () => {
  const cartBtn = document.getElementById('cart-btn');
  const closeCartBtn = document.getElementById('close-cart');
  const cartSidebar = document.getElementById('cart-sidebar');
  const cartItemsContainer = document.getElementById('cart-items');
  const cartTotal = document.getElementById('cart-total');
  const cartCount = document.getElementById('cart-count');

  let cart = JSON.parse(localStorage.getItem('cart')) || [];

  const updateCartUI = () => {
    cartItemsContainer.innerHTML = '';
    let total = 0;
    cart.forEach(item => {
      const div = document.createElement('div');
      div.classList.add('cart-item');
      div.innerHTML = `
        <img src="${item.image}" alt="${item.name}">
        <div>
          <p>${item.name}</p>
          <p>$${item.price}</p>
        </div>
        <button data-id="${item.id}" class="remove-item">Remove</button>
      `;
      cartItemsContainer.appendChild(div);
      total += parseFloat(item.price);
    });
    cartTotal.textContent = total.toFixed(2);
    cartCount.textContent = cart.length;
    localStorage.setItem('cart', JSON.stringify(cart));
  };

  document.querySelectorAll('.add-to-cart').forEach(btn => {
    btn.addEventListener('click', () => {
      const product = {
        id: btn.dataset.id,
        name: btn.dataset.name,
        price: btn.dataset.price,
        image: btn.dataset.image
      };
      cart.push(product);
      updateCartUI();
    });
  });

  cartItemsContainer.addEventListener('click', e => {
    if (e.target.classList.contains('remove-item')) {
      const id = e.target.dataset.id;
      cart = cart.filter(item => item.id !== id);
      updateCartUI();
    }
  });

  cartBtn.addEventListener('click', () => cartSidebar.classList.add('open'));
  closeCartBtn.addEventListener('click', () => cartSidebar.classList.remove('open'));

  updateCartUI();
});

// ====== AUTH LOGIC (Signup & Login via AJAX) ======
const signupForm = document.getElementById('signup-form');
const loginForm = document.getElementById('login-form');

if (signupForm) {
  signupForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const username = document.getElementById('signup-username').value;
    const email = document.getElementById('signup-email').value;
    const password = document.getElementById('signup-password').value;

    const response = await fetch('/signup/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username, email, password }),
    });

    const data = await response.json();
    alert(data.message);
    if (data.success) document.getElementById('signup-modal').style.display = 'none';
  });
}

if (loginForm) {
  loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const username = document.getElementById('login-username').value;
    const password = document.getElementById('login-password').value;

    const response = await fetch('/login/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username, password }),
    });

    const data = await response.json();
    alert(data.message);
    if (data.success) {
      document.getElementById('login-modal').style.display = 'none';
      window.location.reload();
    }
  });
}
