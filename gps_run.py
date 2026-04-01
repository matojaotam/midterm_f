from haversine_utils import haversine

def read_run_data(path):
    with open(path, "r") as file:
        lines = file.readlines()
        data = [i.strip().split(",") for i in lines[1:]]
    float_data = []
    for i in data:
        float_data.append(tuple((float(i[0]), float(i[1]), float(i[2]))))
    return float_data

def get_total_distance(data):
    total_distance = 0
    for i in range(len(data)-1):
        total_distance += haversine(float(data[i][1]), float(data[i][2]), float(data[i+1][1]), float(data[i+1][2]))
    return total_distance

def get_total_time(data):
    total_time = float(data[-1][0])
    return total_time

def get_average_speed(total_distance, total_time):
    return ((total_distance/1000)/(total_time/3600))

def get_max_speed(data):
    max_speed = 0
    for i in range(len(data)-1):
        if (haversine(float(data[i][1]), float(data[i][2]), float(data[i+1][1]), float(data[i+1][2])))/(float(data[i+1][0])-float(data[i][0])) > max_speed:
            max_speed = ((haversine(float(data[i][1]), float(data[i][2]), float(data[i+1][1]), float(data[i+1][2]))))/((float(data[i+1][0])-float(data[i][0])))
    return (max_speed*3.6)

def main(path):
    data = read_run_data(path)
    total_distance = get_total_distance(data)
    total_time = get_total_time(data)
    average_speed = get_average_speed(total_distance, total_time)
    max_speed = get_max_speed(data)
    print(f"GPS soubor: {path}")
    print(f"Celková vzdálenost: {round((total_distance/1000), 3)} km")
    print(f"Celkový čas: {int(total_time/60)}:{int(total_time%60)}")
    print(f"Průměrná rychlost: {round(average_speed, 3)} km/h")
    print(f"Maximální rychlost: {round(max_speed, 3)} km/h")
    return
# Ukázka dat z CSV souboru:
# data_example = [(0, 50.07380, 14.43780), (5, 50.07385, 14.43790), ...]
#
# Každá trojice je: (čas_v_sekundách, zeměpisná_šířka, zeměpisná_délka)
#
# Příklad výpočtu vzdálenosti:
# vzdalenost_m = haversine(50.07380, 14.43780, 50.07385, 14.43790)