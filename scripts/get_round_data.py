import asyncio
import json
import os
from datetime import datetime, timedelta
from fantasy import APIClient, Client
from meta_utils import build_meta, fetch_season_schedule

# Mapeo de normalización de códigos de equipo
TEAM_CODE_OVERRIDES = {
    "RBS": "VRB",
    "RBR": "RED",
}

# Días tras la fecha de carrera durante los cuales una ronda sigue pudiendo actualizarse
ROUND_GRACE_DAYS = 5


def safe_float(value, default=0.0):
    """Convierte un valor a float de forma segura si está vacío o es nulo."""
    if value is None or value == "":
        return default
    try:
        return float(value)
    except (ValueError, TypeError):
        return default


def safe_percentage(value, default=0.0):
    """
    Convierte un valor de porcentaje (0 a 100) a float relativo (0.0 a 1.0).
    Ejemplo: '36' -> 0.36, '1' -> 0.01, '0.5' -> 0.005.
    """
    if value is None or value == "":
        return default
    try:
        clean_val = str(value).replace("%", "").strip()
        val = float(clean_val)
        return round(val / 100.0, 4)
    except (ValueError, TypeError):
        return default


def is_active(item):
    """Comprueba si la entidad está activa en el gran premio actual."""
    return str(item.get("IsActive", "")).strip() == "1"


def parse_race_date(race_info):
    """
    Extrae la fecha de la carrera desde race_info.
    Ajusta las claves si meta_utils.py usa otro nombre para la fecha.
    """
    if not isinstance(race_info, dict):
        return None

    raw_date = (
        race_info.get("date")
        or race_info.get("race_date")
        or race_info.get("Date")
    )
    if not raw_date:
        return None

    try:
        return datetime.fromisoformat(str(raw_date)[:10]).date()
    except ValueError:
        return None


def is_round_started(race_info):
    """
    Devuelve True si la fecha de la carrera ya ha llegado
    (o si el calendario no incluye fecha para esa ronda).
    """
    race_date = parse_race_date(race_info)
    if race_date is None:
        return True
    # Cambia race_date por (race_date - timedelta(days=2)) si quieres registrar desde el viernes
    return datetime.now().date() >= race_date


def is_round_closed(season, race_id, race_info, grace_days=ROUND_GRACE_DAYS):
    """
    Devuelve True si el JSON de la ronda ya existe y han pasado suficientes días
    tras la carrera como para darla por consolidada.
    """
    filename = f"data/{season}/round_{race_id:02d}.json"
    if not os.path.exists(filename):
        return False

    race_date = parse_race_date(race_info)
    if race_date is None:
        return False

    return datetime.now().date() > (race_date + timedelta(days=grace_days))


def is_stale_previous_season(season, race_id, processed_drivers):
    """
    Solo para la Ronda 1: compara pilotos, puntos de ronda y precios con la Ronda 1
    de la temporada anterior para detectar si la API todavía no se ha reiniciado.
    """
    if race_id != 1 or not processed_drivers:
        return False

    prev_file = f"data/{season - 1}/round_01.json"
    if not os.path.exists(prev_file):
        return False

    try:
        with open(prev_file, "r", encoding="utf-8") as f:
            prev_data = json.load(f)
    except Exception:
        return False

    def snapshot(drivers):
        return {
            (d["Driver_Code"], d["Round_Fantasy_Points"], d["Value"])
            for d in drivers
        }

    return snapshot(processed_drivers) == snapshot(prev_data.get("Drivers", []))


def load_previous_round_totals(season, previous_race_id):
    """
    Lee el JSON de una ronda previa para mantener la continuidad
    de los puntos acumulados de la temporada.
    """
    filename = f"data/{season}/round_{previous_race_id:02d}.json"
    if not os.path.exists(filename):
        return {}, {}
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        d_totals = {d["Driver_Code"]: d["Season_Fantasy_Points"] for d in data.get("Drivers", [])}
        t_totals = {t["Team_Code"]: t["Season_Fantasy_Points"] for t in data.get("Teams", [])}
        return d_totals, t_totals
    except Exception:
        return {}, {}


def merge_driver_records(records):
    """
    Si existiese más de un registro activo para el mismo piloto,
    prioriza la ficha con actividad en pista y consolida la selección.
    """
    if len(records) == 1:
        return records[0]

    active_record = max(
        records,
        key=lambda r: (
            any([
                abs(r["Round_Fantasy_Points"]) > 0,
                abs(r["Qualifying_Points"]) > 0,
                abs(r["Sprint_Points"]) > 0,
                abs(r["Race_Points"]) > 0,
            ]),
            r["Value"],
        ),
    )

    total_selected = sum(r["Selected_Percentage"] for r in records)

    merged = dict(active_record)
    merged["Selected_Percentage"] = round(min(total_selected, 1.0), 4)

    return merged


def save_round_json(processed_drivers, processed_teams, race_id=1, season=None, race_info=None):
    """Guarda la información de la ronda en un archivo JSON independiente."""
    if season is None:
        season = datetime.now().year

    payload = {
        "Meta": build_meta(season=season, race_id=race_id, race_info=race_info),
        "Drivers": processed_drivers,
        "Teams": processed_teams,
    }

    output_dir = f"data/{season}"
    os.makedirs(output_dir, exist_ok=True)

    filename = f"{output_dir}/round_{race_id:02d}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=4, ensure_ascii=False)
        f.write("\n")

    print(f"📁 Guardado local: {filename}")


async def process_single_round(client, race_id, season, cumulative_drivers, cumulative_teams, race_info=None):
    """Descarga, procesa y guarda los datos activos de una ronda."""
    url = f"/feeds/drivers/{race_id}_en.json"

    try:
        data = await client.api.request("GET", url)
    except Exception as e:
        print(f"⚠️ Ronda {race_id}: No disponible o error de red ({e})")
        return False

    if not data or not isinstance(data, dict):
        return False

    items = data.get("Data", {}).get("Value", [])
    if not items:
        print(f"ℹ️ Ronda {race_id}: Sin registros devueltos (fin de rondas disponibles).")
        return False

    if race_id > 1 and not cumulative_drivers:
        prev_d, prev_t = load_previous_round_totals(season, race_id - 1)
        cumulative_drivers.update(prev_d)
        cumulative_teams.update(prev_t)

    # 1. PROCESAMIENTO DE EQUIPOS ACTIVOS (primero, para mapear Team_Code a los pilotos)
    raw_teams = [
        i for i in items
        if i.get("PositionName") == "CONSTRUCTOR" and is_active(i)
    ]
    processed_teams = []

    for t in raw_teams:
        raw_code = t.get("DriverTLA", "N/A")
        team_code = TEAM_CODE_OVERRIDES.get(raw_code, raw_code)

        processed_teams.append({
            "Team_Name": t.get("DisplayName", "N/A"),
            "Team_Code": team_code,
            "Round_Fantasy_Points": safe_float(t.get("GamedayPoints")),
            "Season_Fantasy_Points": 0.0,
            "Selected_Percentage": safe_percentage(t.get("SelectedPercentage")),
            "Value": safe_float(t.get("Value")),
            "Qualifying_Points": safe_float(t.get("QualifyingPoints")),
            "Sprint_Points": safe_float(t.get("SprintPoints")),
            "Race_Points": safe_float(t.get("RacePoints")),
        })

    team_code_by_name = {t["Team_Name"]: t["Team_Code"] for t in processed_teams}

    # 2. PROCESAMIENTO DE PILOTOS ACTIVOS
    raw_drivers = [
        i for i in items
        if i.get("PositionName") == "DRIVER" and is_active(i)
    ]
    drivers_by_code = {}

    for d in raw_drivers:
        driver_code = d.get("DriverTLA", "N/A")
        team_name = d.get("TeamName", "N/A")

        driver_payload = {
            "Driver_Name": d.get("DisplayName", "N/A"),
            "Driver_Code": driver_code,
            "Team_Name": team_name,
            "Team_Code": team_code_by_name.get(team_name, "N/A"),
            "Round_Fantasy_Points": safe_float(d.get("GamedayPoints")),
            "Season_Fantasy_Points": 0.0,
            "Selected_Percentage": safe_percentage(d.get("SelectedPercentage")),
            "Value": safe_float(d.get("Value")),
            "Qualifying_Points": safe_float(d.get("QualifyingPoints")),
            "Sprint_Points": safe_float(d.get("SprintPoints")),
            "Race_Points": safe_float(d.get("RacePoints")),
        }

        drivers_by_code.setdefault(driver_code, []).append(driver_payload)

    processed_drivers = [
        merge_driver_records(records)
        for records in drivers_by_code.values()
    ]

    # Comprobación anti-datos viejos antes de acumular o guardar
    if is_stale_previous_season(season, race_id, processed_drivers):
        print(
            f"⚠️ Ronda 1: Los datos coinciden con la temporada {season - 1}. "
            "La API probablemente aún no se ha reiniciado."
        )
        return False

    # Acumulación de puntos de equipos
    for t in processed_teams:
        code = t["Team_Code"]
        prev_points = cumulative_teams.get(code, 0.0)
        round_points = t["Round_Fantasy_Points"]
        total = round(prev_points + round_points, 1)

        cumulative_teams[code] = total
        t["Season_Fantasy_Points"] = total

    processed_teams.sort(
        key=lambda x: x["Season_Fantasy_Points"],
        reverse=True,
    )

    # Acumulación de puntos de pilotos
    for d in processed_drivers:
        code = d["Driver_Code"]
        prev_points = cumulative_drivers.get(code, 0.0)
        round_points = d["Round_Fantasy_Points"]
        total = round(prev_points + round_points, 1)

        cumulative_drivers[code] = total
        d["Season_Fantasy_Points"] = total

    processed_drivers.sort(
        key=lambda x: x["Season_Fantasy_Points"],
        reverse=True,
    )

    # 3. GUARDADO LOCAL EN JSON
    save_round_json(
        processed_drivers=processed_drivers,
        processed_teams=processed_teams,
        race_id=race_id,
        season=season,
        race_info=race_info,
    )

    return True


async def main():
    user_guid = os.getenv("F1_USER_GUID")
    token = os.getenv("F1_TOKEN")

    if not user_guid or not token:
        raise ValueError(
            "❌ Error: Las variables de entorno 'F1_USER_GUID' y/o 'F1_TOKEN' no están configuradas."
        )

    client = Client(APIClient(user_guid=user_guid, token=token))

    season = datetime.now().year
    schedule = fetch_season_schedule(season)
    max_rondas = max(schedule.keys(), default=24)

    cumulative_drivers = {}
    cumulative_teams = {}

    print(f"🚀 Descargando e historizando rondas de la temporada {season}...\n")

    for race_id in range(1, max_rondas + 1):
        race_info = schedule.get(race_id)

        if not is_round_started(race_info):
            print(f"⏭️ Ronda {race_id}: Aún no se ha disputado. Bucle finalizado.")
            break

        if is_round_closed(season, race_id, race_info):
            print(f"✅ Ronda {race_id}: Ya cerrada localmente, cargando acumulados.")
            prev_d, prev_t = load_previous_round_totals(season, race_id)
            cumulative_drivers.clear()
            cumulative_drivers.update(prev_d)
            cumulative_teams.clear()
            cumulative_teams.update(prev_t)
            continue

        print(f"Procesando Ronda {race_id}...")
        exito = await process_single_round(
            client,
            race_id,
            season,
            cumulative_drivers,
            cumulative_teams,
            race_info=race_info,
        )

        if not exito:
            print(f"\n⏹️ Bucle finalizado en Ronda {race_id}. Se han procesado todas las rondas jugadas.")
            break


if __name__ == "__main__":
    asyncio.run(main())
