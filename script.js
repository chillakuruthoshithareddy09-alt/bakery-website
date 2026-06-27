function addToCart(name, price) {
    let cart = JSON.parse(localStorage.getItem("cart")) || [];

    let found = false;

    for (let i = 0; i < cart.length; i++) {
        if (cart[i].name === name) {
            cart[i].qty += 1;
            found = true;
            break;
        }
    }

    if (!found) {
        cart.push({ name: name, price: price, qty: 1 });
    }

    localStorage.setItem("cart", JSON.stringify(cart));
}


// 👇 THIS IS IMPORTANT (for checkout page)
function loadCart() {
    let cart = JSON.parse(localStorage.getItem("cart")) || [];
    let total = 0;

    let body = document.getElementById("cart-body");
    if (!body) return;   // prevents error

    body.innerHTML = "";

    for (let i = 0; i < cart.length; i++) {
        let item = cart[i];
        let itemTotal = item.price * item.qty;
        total += itemTotal;

        body.innerHTML += `
            <tr>
                <td>${item.name}</td>
                <td>${item.price}</td>
                <td>${item.qty}</td>
                <td>${itemTotal}</td>
                <td><button onclick="removeItem(${i})">❌</button></td>
            </tr>
        `;
    }

    let totalText = document.getElementById("total-price");
    if (totalText) {
        totalText.innerText = "Total: ₹" + total;
    }
}


// 👇 AUTO RUN
window.onload = function () {
    loadCart();
};
function removeItem(index) {
    let cart = JSON.parse(localStorage.getItem("cart")) || [];

    cart.splice(index, 1);

    localStorage.setItem("cart", JSON.stringify(cart));

    loadCart(); // refresh table
}
function showPayment(type) {

    // hide all
    document.getElementById("upiField").style.display = "none";
    document.getElementById("cardField").style.display = "none";

    // remove required first
    document.getElementById("upiInput").required = false;
    document.getElementById("cardNumber").required = false;
    document.getElementById("cvv").required = false;

    if (type === "upi") {
        document.getElementById("upiField").style.display = "block";
        document.getElementById("upiInput").required = true;
    }

    if (type === "card") {
        document.getElementById("cardField").style.display = "block";
        document.getElementById("cardNumber").required = true;
        document.getElementById("cvv").required = true;
    }
}
function filterItems(category) {

    let productSections = document.querySelectorAll(".products");

    productSections.forEach(section => {

        let cards = section.querySelectorAll(".card");
        let visible = false;

        cards.forEach(card => {

            if (
                category === "all" ||
                card.dataset.category === category
            ) {
                card.style.display = "block";
                visible = true;
            } else {
                card.style.display = "none";
            }

        });

        // hide/show heading
        let heading = section.previousElementSibling;

        if (visible) {
            section.style.display = "flex";
            if (heading.tagName === "H2") {
                heading.style.display = "block";
            }
        } else {
            section.style.display = "none";
            if (heading.tagName === "H2") {
                heading.style.display = "none";
            }
        }

    });

}