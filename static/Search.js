document.querySelector('form').addEventListener('submit', function(event) {
    event.preventDefault();
});

const searchInput = document.querySelector('input[name="search"]');

searchInput.addEventListener('input', function() {
    const searchTerm = this.value.trim().toLowerCase();
    const products = Array.from(document.querySelectorAll('.box h3'));
    const matchingProducts = products.filter(product =>
        product.textContent.toLowerCase().includes(searchTerm)
    );

    updateDropdown(matchingProducts);
});

function updateDropdown(matchingProducts) {
    let dropdown = document.getElementById('searchDropdown');
    
    if (!dropdown) {
        dropdown = document.createElement('ul');
        dropdown.id = 'searchDropdown';
        dropdown.className = 'dropdown-content';
    } else {
        dropdown.innerHTML = ''; 
    }

    if (matchingProducts.length > 0) {
        for (let product of matchingProducts) {
            const item = document.createElement('li');
            item.textContent = product.textContent;
            item.className = 'dropdown-item';
            item.addEventListener('click', function() {
                const productLink = product.parentElement.querySelector('a').getAttribute('href');
				window.location.href = productLink;
            });
            dropdown.appendChild(item);
        }

        const inputRect = searchInput.getBoundingClientRect();
        dropdown.style.top = inputRect.bottom + 'px';
        dropdown.style.left = inputRect.left + 'px';

        if (!document.body.contains(dropdown)) {
            document.body.appendChild(dropdown);
        }
    } else {
        dropdown.remove(); 
    }
}


document.addEventListener('click', function(event) {
    const dropdown = document.getElementById('searchDropdown');
    if (dropdown && event.target !== searchInput && !dropdown.contains(event.target)) {
        dropdown.remove();
    }
});

$('[data-label = "search"]').find('input').attr("autocomplete", "off");
void(0);