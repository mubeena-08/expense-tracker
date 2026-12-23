
from flask import Flask, request, redirect
from markupsafe import escape

app = Flask(__name__)

expenses = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        amount = request.form.get("amount", "")
        category = request.form.get("category", "").strip()

        try:
            amount = float(amount)

            if name and category and amount > 0:
                expenses.append({
                    "name": name,
                    "amount": amount,
                    "category": category
                })

        except ValueError:
            pass

        return redirect("/")

    total = sum(item["amount"] for item in expenses)

    items = ""

    for i, item in enumerate(expenses):

        items += f"""
        <li>
            {escape(item['name'])} -
            Rs. {item['amount']:.2f}
            ({escape(item['category'])})
            <a href="/delete/{i}">Delete</a>
        </li>
        """

    return f"""
    <html>
    <head>
        <title>Expense Tracker</title>
    </head>

    <body style="font-family:Arial; margin:40px">
    <p>Welcome! Manage your daily expenses easily.</p>

        <h1>My Personal Expense Tracker - Version 2</h1>

        <h3>Add New Expense</h3>

        <form method="post">

            <input name="name"
            placeholder="Expense name" required>

            <input name="amount"
            type="number" step="0.01"
            placeholder="Amount" required>

            <input name="category"
            placeholder="Category" required>

            <button type="submit">
                Add Expense
            </button>

        </form>

        <h2>Expense List</h2>

        <ul>
            {items}
        </ul>

        <h2>Total Expense: Rs. {total:.2f}</h2>

    </body>
    </html>
    """

@app.route("/delete/<int:index>")
def delete(index):

    if 0 <= index < len(expenses):
        expenses.pop(index)

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
