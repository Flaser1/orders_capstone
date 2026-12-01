




PRODUCT_CATALOG = {
    "BOOK": ("Python Handbook", "book"),
    "COURSE": ("Python Course", "course"),
    "TEMPLATE": ("ETL Template", "template"),
}

RAW_ORDERS = [
    {
        "order_id": " 1001 ",
        "status": " PAID ",
        "tags": " Promo, SQL, promo ",
        "customer": {"customer_id": "1", "name": " Anna Kowalska ", "country": " pl ", "email": " ANNA@EXAMPLE.COM "},
        "items": [
            {"sku": " book ", "quantity": "2", "unit_price": "19,90"},
            {"sku": "TEMPLATE", "quantity": 1, "unit_price": "10.00"},
        ],
    },
    {
        "order_id": 1002,
        "status": "paid",
        "tags": "python, promo",
        "customer": {"customer_id": 2, "name": "Ben Schmidt", "country": "de", "email": None},
        "items": [
            {"sku": "COURSE", "quantity": 1, "unit_price": "120.00"},
            {"sku": "BOOK", "quantity": "1", "unit_price": "20"},
            {"sku": " book ", "quantity": 2, "unit_price": "15.00"},
        ],
    },
    {
        "order_id": "1003",
        "status": " Pending ",
        "customer": {"customer_id": 1, "name": "Anna Kowalska", "country": "PL", "email": "anna@example.com"},
        "items": [
            {"sku": "COURSE", "quantity": "1", "unit_price": "120"},
        ],
    },
    {
        "order_id": 1004,
        "status": "paid",
        "tags": None,
        "customer": {"customer_id": 3, "name": " Ola Lis ", "email": ""},
        "items": [
            {"sku": "BOOK", "quantity": "1", "unit_price": "0"},
        ],
    },
    {
        "order_id": "1005",
        "status": "cancelled",
        "tags": "",
        "customer": {"customer_id": 4, "name": "Camille Martin", "country": "FR", "email": "camille@example.com"},
        "items": [
            {"sku": "TEMPLATE", "quantity": 2, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1006,
        "status": "paid",
        "tags": "python",
        "customer": {"customer_id": 4, "name": "Camille Martin", "country": "fr", "email": "camille@example.com"},
        "items": [
            {"sku": "COURSE", "quantity": "2", "unit_price": "100"},
        ],
    },
    {
        "order_id": "1007",
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 5, "name": "Carlos Ruiz", "country": " es ", "email": ""},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "25"},
        ],
    },
    {
        "order_id": 1008,
        "status": "paid",
        "tags": "promo, templates",
        "customer": {"customer_id": "6", "name": " Marta Klein ", "country": " DE "},
        "items": [
            {"sku": " template ", "quantity": "3", "unit_price": "12,50"},
        ],
    },
    {
        "order_id": "1009",
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 1, "name": "Anna Kowalska", "country": "PL", "email": "anna@example.com"},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "50"},
        ],
    },
    {
        "order_id": 1010,
        "status": "paid",
        "tags": " free, FREE ",
        "customer": {"customer_id": 7, "name": "Jacek Nowak", "country": "   ", "email": None},
        "items": [
            {"sku": "TEMPLATE", "quantity": 1, "unit_price": "0.00"},
        ],
    },
    {
        "order_id": 1011,
        "status": "refunded",
        "tags": "books",
        "customer": {"customer_id": 8, "name": "Ewa Mazur", "country": "PL", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1012,
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 0, "name": "Jan Nowak", "country": "PL", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1013,
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 9, "name": "Adam Lis", "country": "DE", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 0, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1014,
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 10, "name": "Iga Maj", "country": "PL", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": None},
        ],
    },
    {
        "order_id": 1015,
        "status": "paid",
        "tags": "promo",
        "customer": {"customer_id": 11, "name": "Piotr Kot", "country": "PL", "email": None},
        "items": [
            {"sku": "GHOST", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1016,
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 12, "name": "Ala Nowak", "country": "FR", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "1.001"},
        ],
    },
    {
        "order_id": "001001",
        "status": "paid",
        "tags": "duplicate",
        "customer": {"customer_id": 1, "name": "Anna Kowalska", "country": "PL", "email": "anna@example.com"},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": "1002",
        "status": "   ",
        "tags": "promo",
        "customer": {"customer_id": 2, "name": "Ben Schmidt", "country": "DE", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "bad"},
        ],
    },
    {
        "order_id": 1019,
        "status": "paid",
        "tags": ["promo"],
        "customer": {"customer_id": 13, "name": "Ula Maj", "country": "PL", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 14, "name": "Olek Lis", "country": "PL", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1021,
        "status": "paid",
        "tags": "promo",
        "customer": {"customer_id": 15, "name": "Kasia Nowak", "country": "DE", "email": None},
        "items": [
            {"sku": "TEMPLATE", "quantity": 1, "unit_price": "10"},
            {"sku": "BOOK", "quantity": True, "unit_price": "20"},
        ],
    },
    {
        "order_id": 1022,
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 16, "name": "Marek Maj", "country": "PL", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "NaN"},
        ],
    },
]