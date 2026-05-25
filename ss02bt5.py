patient_name = input("Nhap ten: ").strip()
patient_age_input = input("Nhap tuoi: ")
spo2_input = input("Nhap SpO2(%): ")
heart_rate_input = input("Nhap nhip tim: ")
has_insurance = input("Ban co the BHYT khong? (Vui long chi go 'yes' hoac 'no'): ").strip().lower()

if not patient_name or not patient_age_input.isdigit() or not spo2_input.isdigit() or not heart_rate_input.isdigit():
    print("Du lieu phai la so nguyen")
    exit()

patient_age = int(patient_age_input)
spo2_level = int(spo2_input)
heart_rate = int(heart_rate_input)

if patient_age < 0 or spo2_level < 0 or heart_rate < 0:
    print("Du lieu phai la so nguyen")
    exit()

if spo2_level < 90 or heart_rate > 120:
    triage_result = "BAO DONG DO - Cap cuu khan"
elif 90 <= spo2_level <= 95 or 100 <= heart_rate <= 120:
    triage_result = "BAO DONG VANG - Theo doi sat"
else:
    triage_result = "XANH - Kham thuong"

base_fee = 500000
if patient_age < 6 or patient_age >= 80:
    fee = 0
elif has_insurance == "yes":
    fee = base_fee // 2
else:
    fee = base_fee

print("\n----PHIEU----")
print(f"Ho va ten: {patient_name}")
print(f"Tuoi: {patient_age}")
print(f"SpO2: {spo2_level}%")
print(f"Nhip tim: {heart_rate} nhip/phut")
print(f"Co BHYT: {has_insurance}")
print(f"Phan luong y khoa: {triage_result}")
print(f"Muc tam ung vien phi: {fee:,} VND")
