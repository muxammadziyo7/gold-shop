import webview
import os
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

html_path = resource_path("market.html")

webview.create_window(
    "GoldShop",
    f"file:///{html_path}",
    width=1200,
    height=800
)

webview.start()
