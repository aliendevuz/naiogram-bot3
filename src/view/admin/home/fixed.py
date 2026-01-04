from naiogram.core import (
    Activity,
    Text,
    Page,
    Inline,
    InlineRow,
    InlineButton,
    Layout,
    Dots,
    Spacer,
    Message
)

_name = "Home"

_empty = "Kechirasiz, hozir maxsulotlar qolmagan :("

_products = "Barcha maxsulotlar ro'yxati:"
_product = "Maxsulot - {name}, narxi - {price} 💲"
_info = "*Qolgan maxsulotlarni ko'rish uchun keyingisi tugmasini bosing*"

_product_button = "💠 {name} 💠"
_back = "🔙 orqaga"
_prev = "⏮️ oldingi"
_next = "keyingi ⏭️"


class HomeActivity(Activity):

    @property
    def empty_page(self) -> Page:
        return Page(
            Text(_empty, key="admin.home.empty"),
            inline=Inline(
                [
                    InlineRow([
                        InlineButton(
                            _back,
                            on_click=self.back()
                        )
                    ])
                ]
            )
        )
    
    @property
    def main_page(self) -> Page:
        return Page(
            Layout([
                Text(_products, key="admin.home.products"),
                Spacer(),
                Dots(_product, elements=self.product),
                Spacer(),
                Text(_info, key="admin.home.info")
            ]),
            inline=Inline(
                [
                    List(InlineRow(_product_button), element=self.product),
                    InlineRow([
                        InlineButton(
                            _prev,
                            on_click=self.prev(),
                            visible_if = lambda s: s.get("offset", 0) > 0
                        ),
                        InlineButton(
                            _next,
                            on_click=self.next(),
                            visible_if = lambda s: s.get("offset", 0) + s.get("amount", 0) < len(s.get("products", []))
                        )
                    ]),
                    InlineRow([
                        InlineButton(
                            _back,
                            on_click=self.back()
                        )
                    ])
                ]
            )
        )
    
    def __init__(self):
        super().__init__(name=_name, layout=self.empty_page)

        self.state = {
            "offset": 0,
            "amount": 5,
            "products": [
                {
                    "name": "Xiaomi",
                    "price": 700
                },
                {
                    "name": "Nokia",
                    "price": 100
                },
                {
                    "name": "iPhone",
                    "price": 1500
                },
                {
                    "name": "iPhone",
                    "price": 1500
                },
                {
                    "name": "iPhone",
                    "price": 1500
                },
                {
                    "name": "iPhone",
                    "price": 1500
                },
                {
                    "name": "iPhone",
                    "price": 1500
                },
                {
                    "name": "iPhone",
                    "price": 1500
                },
                {
                    "name": "iPhone",
                    "price": 1500
                },
                {
                    "name": "iPhone",
                    "price": 1500
                },
                {
                    "name": "iPhone",
                    "price": 1500
                },
                {
                    "name": "iPhone",
                    "price": 1500
                }
            ]
        }

    def next(self):
        off = self.state["offset"]
        amt = self.state["amount"]
        if off + amt < len(self.state["products"]):
            self.set_state(offset=off+amt)

    def prev(self):
        off = self.state["offset"]
        amt = self.state["amount"]
        if off - amt >= 0:
            self.set_state(offset=off-amt)
    
    def render(self):
        # choose layout
        items = self.state["products"]
        if not items:
            self.layout = self.on_empty_page
        else:
            self.layout = self.main_page

        parts = []
        for el in self.layout["layout"]:
            if "text" in el:
                parts.append(el["text"])
            elif "dots" in el:
                tpl = el["dots"]["text"]
                off = self.state["offset"]
                amt = self.state["amount"]
                for it in items[off:off+amt]:
                    parts.append("• " + tpl % (it["name"], it["price"]))

        # build inline according to visible_if
        inline_buttons = []
        for row in self.layout.get("inline", []):
            r = []
            for b in row:
                vis = b.get("visible_if")
                if callable(vis) and not vis(self.state):
                    continue
                r.append({"text": b["text"], "on_click": b["on_click"]})
            if r:
                inline_buttons.append(r)

        
        inline_obj = Inline(inline_buttons) if inline_buttons else None
        return Message("".join(parts), inline=inline_obj, reply=None)
