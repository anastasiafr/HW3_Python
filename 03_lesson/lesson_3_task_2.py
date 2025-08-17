from smartphone import Smartphone

catalog = [
    Smartphone("Apple", "iPhone 15 Pro Max", "+79123456789"),
    Smartphone("Samsung", "Galaxy S24 Ultra", "+79234567891"),
    Smartphone("Xiaomi", "14 Pro", "+79345678912"),
    Smartphone("Google", "Pixel 9 Pro", "+79456789123"),
    Smartphone("Huawei", "P60 Pro", "+79567891234")
]

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.phone_number}")
