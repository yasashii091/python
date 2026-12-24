device_name="air conditioner"
device_id=20230001
power_usage=3.75
is_on=True
threshold_usage=5.0
print("===smart device status===")
print("device_name:",device_name)
print('device_id:',device_id)
print("current usage:",power_usage,"kwh")
print("device on? :",is_on)

if power_usage>threshold_usage:
    print("alert ")
else:
    print("in limit")