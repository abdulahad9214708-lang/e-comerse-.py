# Python E-commerce Store

A beginner-friendly, command-line e-commerce store project written in Python. It demonstrates object-oriented programming with products, a shopping cart, customers, orders, and checkout.

## Features

- View the available products and their prices
- Add products to a shopping cart by name
- Calculate the cart’s total price
- Enter customer details at checkout
- Confirm an order using Cash on Delivery

## Requirements

- Python 3

## Run the project

1. Save the code in a file, for example `store.py`.
2. Open a terminal in the folder containing the file.
3. Run:

```bash
python store.py
```

On some systems, use `python3 store.py` instead.

## How to use

Choose an option from the menu:

1. **View products** — display the store’s products.
2. **Add to cart** — type a product name, such as `keyboard` or `SSD`. You can add more products before returning to the menu.
3. **Checkout** — enter your name and email to see the order total and confirm the order.
4. **Exit** — leave the store.

## Project structure

The program uses these Python classes:

- `Product` — stores a product’s name, price, and category.
- `Cart` — holds selected products and calculates their total.
- `Customer` — stores customer details.
- `Order` — connects a customer with a cart and tracks order status.
- `Checkout` — selects a payment method and confirms the order.

## Example product

```text
Product name: keyboard
Price: 500
Category: electronics
```

## Notes

- Prices are displayed as entered in the code; no currency is specified.
- The current checkout flow sets Cash on Delivery as the payment method.
- Product and customer information is stored only while the program is running.
- This is a learning project and does not process real payments.

## Future improvements

- Add input validation so unexpected menu input does not stop the program.
- Show the cart contents before checkout.
- Allow customers to choose a payment method.
- Add stock quantities and save orders between runs.

## Author

Abdul Ahad
