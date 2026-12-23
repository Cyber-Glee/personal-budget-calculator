"""Local web demo using the Python standard library. Run: python app.py"""
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from string import Template
import argparse

from budget import CATEGORIES, calculate_budget, money, parse_amount

HTML = Template((Path(__file__).parent / "web" / "index.html").read_text(encoding="utf-8"))
FIELDS = ("income", *CATEGORIES)
SAMPLE = dict(zip(FIELDS, ("4000", "1200", "250", "400", "300", "150", "200", "300", "100")))

def render(values=None, selection="remaining", submitted=False):
    values = values or {}
    errors = {}
    result = None
    if submitted:
        for name in FIELDS:
            try:
                parse_amount(values.get(name, ""), "Monthly income" if name == "income" else name.title())
            except ValueError as exc:
                errors[name] = str(exc)
        if selection not in ("expenses", "remaining"):
            errors["selection"] = "Choose a result to display."
        if not errors:
            result = calculate_budget(values["income"], {n: values[n] for n in CATEGORIES})

    def field(name):
        label = "Monthly income" if name == "income" else name.title()
        value = escape(values.get(name, ""), quote=True)
        error = errors.get(name)
        hint = f'<small id="{name}-error" class="error">{escape(error)}</small>' if error else ""
        invalid = f' aria-invalid="true" aria-describedby="{name}-error"' if error else ""
        return (f'<label class="field" for="{name}"><span>{label}</span>'
                f'<span class="amount"><span aria-hidden="true">$</span><input id="{name}" name="{name}" '
                f'inputmode="decimal" placeholder="0.00" value="{value}" maxlength="12"{invalid}></span>{hint}</label>')

    status = "Enter your monthly figures to calculate a result."
    output = '<div class="empty"><span class="empty-icon" aria-hidden="true">=</span><p>Your result will appear here.</p></div>'
    if errors:
        status = "Please correct the highlighted entries."
        output = '<div class="empty"><p>No calculation was made. Check your inputs and try again.</p></div>'
    elif result:
        label, value = result.selected_result(selection)
        state = "Over budget" if result.remaining < 0 else "Balanced budget" if result.remaining == 0 else "Within budget"
        state_class = "negative" if result.remaining < 0 else "positive"
        output = f'<div class="result"><p class="result-label">{label}</p><strong class="value">{money(value)}</strong><span class="state {state_class}">{state}</span></div>'
        rows = []
        for name, amount in zip(CATEGORIES, result.expenses):
            pct = float(amount / result.total_expenses * 100) if result.total_expenses else 0
            rows.append(f'<div class="breakdown-row"><span>{name.title()}</span><strong>{money(amount)}</strong></div><div class="track"><span style="width:{pct:.2f}%"></span></div>')
        output += '<h3>Allocation breakdown</h3>' + "".join(rows)
        status = "Calculated using your eight monthly allocations."
    return HTML.substitute(
        income=field("income"),
        expense_fields="".join(field(n) for n in CATEGORIES),
        remaining_checked="checked" if selection == "remaining" else "",
        expenses_checked="checked" if selection == "expenses" else "",
        selection_error=escape(errors.get("selection", "")),
        status=escape(status), output=output,
    ).encode("utf-8")

class Handler(BaseHTTPRequestHandler):
    def send_html(self, body, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/":
            self.send_html(render())
        elif path == "/sample":
            self.send_html(render(SAMPLE, submitted=True))
        else:
            self.send_error(404)

    def do_POST(self):
        if urlsplit(self.path).path != "/calculate":
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 8192:
                self.send_error(400, "Invalid request size")
                return
            params = parse_qs(self.rfile.read(length).decode("utf-8"), keep_blank_values=True, max_num_fields=20)
            if any(len(v) != 1 for v in params.values()):
                raise ValueError("Duplicate form value")
            values = {key: items[0] for key, items in params.items()}
        except (ValueError, UnicodeError):
            self.send_error(400, "Invalid form submission")
            return
        self.send_html(render(values, values.get("selection", ""), submitted=True))

    def log_message(self, format, *args):
        # Do not log financial form values or query strings.
        pass

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
        print(f"Budget calculator: http://127.0.0.1:{server.server_port}")
        print("Press Ctrl+C to stop.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    main()
