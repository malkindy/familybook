"""
Family Book Web Application

Home Routes
"""

from flask import Blueprint
from flask import render_template


home = Blueprint(
    "home",
    __name__,
)


@home.get("/")
def index():
    """
    Home page.
    """

    return render_template(
        "index.html",
    )