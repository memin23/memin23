document.addEventListener('DOMContentLoaded', () => {
    const customerNameInput = document.getElementById('customer-name');
    const beanTypeSelect = document.getElementById('bean-type');
    const bagSizeSelect = document.getElementById('bag-size');
    const quantityInput = document.getElementById('quantity');
    const totalPriceDisplay = document.getElementById('total-price');
    const addOrderBtn = document.getElementById('add-order-btn');
    const orderList = document.getElementById('order-list');

    // 1. Correct Product Prices (Lempiras)
    const prices = {
        blended: {
            '5lb': 90,
            '10lb': 170
        },
        whole: {
            '5lb': 110,
            '10lb': 220
        }
    };

    let currentOrders = [];

    // 4. Load orders from local storage
    const savedOrders = localStorage.getItem('beanOrders');
    if (savedOrders) {
        currentOrders = JSON.parse(savedOrders);
        displayOrders(); // Display loaded orders
    }

    function calculateAndUpdatePrice() {
        const beanType = beanTypeSelect.value;
        const bagSize = bagSizeSelect.value;
        const quantity = parseInt(quantityInput.value);

        if (prices[beanType] && prices[beanType][bagSize] && quantity > 0) {
            const unitPrice = prices[beanType][bagSize];
            const total = unitPrice * quantity;
            // 2. Update Currency Display (remove $)
            totalPriceDisplay.textContent = total.toFixed(2);
        } else {
            totalPriceDisplay.textContent = '0.00';
        }
    }

    function displayOrders() {
        orderList.innerHTML = ''; // Clear existing orders
        currentOrders.forEach((order, index) => {
            const listItem = document.createElement('li');
            // 3. Update Currency Display in order list (remove $)
            listItem.textContent = `Order ${index + 1}: ${order.customerName} - ${order.quantity} x ${order.beanType} (${order.bagSize}) - L ${order.total.toFixed(2)}`;
            orderList.appendChild(listItem);
        });
    }

    function addOrder() {
        const customerName = customerNameInput.value.trim();
        const beanType = beanTypeSelect.value;
        const bagSize = bagSizeSelect.value;
        const quantity = parseInt(quantityInput.value);
        const total = parseFloat(totalPriceDisplay.textContent);

        if (!customerName) {
            alert('Please enter customer name.');
            return;
        }
        if (total <= 0) {
            alert('Please select products and quantity.');
            return;
        }

        const newOrder = {
            customerName,
            beanType,
            bagSize,
            quantity,
            total
        };

        currentOrders.push(newOrder);
        // 4. Save currentOrders to local storage
        localStorage.setItem('beanOrders', JSON.stringify(currentOrders));
        displayOrders();

        // Reset input fields
        customerNameInput.value = '';
        beanTypeSelect.value = 'blended'; // Default value
        bagSizeSelect.value = '5lb';     // Default value
        quantityInput.value = '1';       // Default value
        // Recalculate price which should set it to the price of default selections or 0.00 if quantity is 0.
        calculateAndUpdatePrice();
    }

    beanTypeSelect.addEventListener('change', calculateAndUpdatePrice);
    bagSizeSelect.addEventListener('change', calculateAndUpdatePrice);
    quantityInput.addEventListener('input', calculateAndUpdatePrice);
    addOrderBtn.addEventListener('click', addOrder);

    // 5. Initial price calculation (verified it's called)
    calculateAndUpdatePrice();
});
