def build_badge(label, message, color, style, logo=""):
    url = f"https://img.shields.io/badge/{label}-{message}-{color}?style={style}"
    if logo:
        url += f"&logo={logo}"
    return url


print("=== Shield UI Generator CLI ===")

label = input("Label: ")
message = input("Message: ")
color = input("Color: ")
style = input("Style (flat / flat-square / for-the-badge): ")
logo = input("Logo (optional): ")

badge = build_badge(label, message, color, style, logo)

print("\n--- RESULT ---")
print("URL:", badge)
print("Markdown:", f"![{label}]({badge})")
print("HTML:", f'<img src="{badge}">')
