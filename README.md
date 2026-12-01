# 🎀 E-Commerce Clothing Store 🎀

![Project](https://img.shields.io/badge/Project-Clothing%20Store-FF69B4)
![Django](https://img.shields.io/badge/Django-5.2.18-FF69B4)
![Tests](https://img.shields.io/badge/Tests-12%20Passed-FF69B4)

## 🩷 About My Project

For my CSC 413 Application Development I final project, I decided to create an online clothing store. I wanted to create a website where customers could easily shop for clothes, add items to their cart, and place an order. My store includes three different clothing categories: tops, bottoms, and dresses.

## 🛍️ Website Features

- Browse different clothing items.
- Shop by category.
- View product pictures, prices, and descriptions.
- Add and remove items from the shopping cart.
- Change the quantity of an item.
- View the total price of an order.
- Enter shipping information and place an order.
- Manage products and orders through the admin page.

## 🌸 Technologies Used

- Python
- Django
- HTML
- SQLite
- Pillow
- GitHub

## 💗 My Django Apps

My website is separated into three different applications:

- **Shop:** Displays the clothing items and their information.
- **Cart:** Keeps track of what customers add to their shopping cart and calculates their total.
- **Orders:** Allows customers to check out and saves their order information.

## 🎀 How to Run My Website

1. Clone this repository.
2. Create and activate a virtual environment.
3. Install the packages using `pip install -r requirements.txt`.
4. Run `python manage.py migrate`.
5. Create an admin account using `python manage.py createsuperuser`.
6. Run `python manage.py runserver`.
7. Open `http://127.0.0.1:8000/` in your browser.
8. Go to `/admin/` to add clothing categories, products, and pictures.

## 🩷 Testing

I tested my website manually and also created automated tests to make sure everything was working correctly.

To run the tests, use:

`python manage.py test`

All 12 automated tests passed successfully.

## 🌷 Project Limitations

This website is for educational purposes, so customers are not actually charged when they place an order. The checkout process is simulated. Product images and the local database are not included in the repository.

## 💕 What I Learned

Throughout this project, I learned more about how Django works and how the different parts of a website connect to each other. I also learned how to work with databases, create models, use templates, and fix errors. Although I ran into a few challenges throughout this project, I was able to work through them and create a functioning online clothing store.